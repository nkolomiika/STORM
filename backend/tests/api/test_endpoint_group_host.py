"""Адреса импорта, перенос групп и изоляция данных проекта. Сеть не используется."""
import asyncio

import pytest

from app.security import create_access_token
from test_crud import checked


pytestmark = pytest.mark.asyncio


async def test_move_to_existing_host_keeps_comment_and_rejects_duplicate_host(api):
    client, ids = api
    hosts = f"projects/{ids['project']}/hosts"
    source = f"{hosts}/{ids['host']}"
    target = checked(await client.post(hosts, json={"hostname": "Destination.example"}), 201)
    destination = f"{hosts}/{target['id']}"
    endpoint = checked(await client.post(source + "/endpoints", json={"method": "POST", "path": "/orders", "request_body": "order"}), 201)
    comments = f"/endpoints/{endpoint['id']}/comments"
    comment = checked(await client.post(source + comments, json={"content": "Сохранить обсуждение"}), 201)
    rename = {"hostname": "DESTINATION.EXAMPLE."}
    checked(await client.put(source, json=rename), 409)
    checked(await client.post(hosts, json=rename), 409)
    for _ in range(2):
        assert checked(await client.put(source + "/endpoint-group", json=rename)) == {"host_id": target["id"]}
    assert checked(await client.get(source + "/endpoints")) == []
    moved, = checked(await client.get(destination + "/endpoints"))
    assert (moved["id"], moved["request_body"]) == (endpoint["id"], "order")
    assert checked(await client.get(destination + comments))["items"][0]["id"] == comment["id"]
    assert checked(await client.get(source))["hostname"] == "old.example"
    assert checked(await client.get(hosts))["total"] == 2


async def test_group_conflict_preserves_both_endpoint_lists(api):
    client, ids = api
    hosts = f"projects/{ids['project']}/hosts"
    source = f"{hosts}/{ids['host']}"
    target = checked(await client.post(hosts, json={"hostname": "other.example"}), 201)
    dest = f"{hosts}/{target['id']}"
    for host, path in [(source, "/first"), (source, "/shared"), (dest, "/shared")]:
        checked(await client.post(host + "/endpoints", json={"method": "GET", "path": path}), 201)
    checked(await client.put(source + "/endpoint-group", json={"hostname": "other.example"}), 409)
    assert {e["path"] for e in checked(await client.get(source + "/endpoints"))} == {"/first", "/shared"}
    assert len(checked(await client.get(dest + "/endpoints"))) == 1


async def test_group_rename_and_project_access(api):
    client, ids = api
    hosts = f"projects/{ids['project']}/hosts"
    source = f"{hosts}/{ids['host']}"
    checked(await client.post(source + "/endpoints", json={"method": "GET", "path": "/test"}), 201)
    payload = {"hostname": "New.Example."}
    assert checked(await client.put(source + "/endpoint-group", json=payload)) == {"host_id": ids["host"]}
    assert checked(await client.get(source))["hostname"] == "new.example"
    checked(await client.put(f"{hosts}/{ids['foreign_host']}/endpoint-group", json=payload), 404)
    client.cookies.set("access_token", create_access_token(ids["outsider"]))
    checked(await client.put(source + "/endpoint-group", json=payload), 403)


@pytest.mark.parametrize("address,canonical", [("192.0.2.1", "192.0.2.1"), ("[2001:0db8::1]", "2001:db8::1")])
async def test_ip_endpoint_has_own_ip_record_and_only_one_ip_job(api, monkeypatch, address, canonical):
    client, ids = api
    queued = []
    monkeypatch.setattr("app.farm.jobs.enqueue_job", lambda job, tasks: queued.append(job.kind))
    hosts = f"projects/{ids['project']}/hosts"
    responses = await asyncio.gather(*(client.post(hosts, json={"ip_address": value, "probe": True})
                                       for value in [address, canonical]))
    first, second = [checked(response, 201) for response in responses]
    assert first["id"] == second["id"] != ids["host"]
    assert first["origin"] == "ip" and first["hostname"] is None
    assert [row["ip_address"] for row in first["ip_addresses"]] == [canonical]
    assert queued == ["ips"]
    endpoint = checked(await client.post(f"{hosts}/{first['id']}/endpoints", json={"method": "GET", "path": "/ip"}), 201)
    row, = checked(await client.get(hosts, params={"origin": "ip"}))["items"]
    assert row["endpoints"][0]["id"] == endpoint["id"]
    assert [h["id"] for h in checked(await client.get(hosts, params={"origin": "host"}))["items"]] == [ids["host"]]


async def test_manual_ip_job_and_endpoint_import_reuse_the_same_address(api, monkeypatch):
    client, ids = api
    project = f"projects/{ids['project']}"
    queued = []
    def record(job, tasks):
        queued.append(job.id)
    monkeypatch.setattr("app.farm.jobs.enqueue_job", record)
    monkeypatch.setattr("app.routers.farm.enqueue_job", record)
    checked(await client.post(project + "/ip-farm", json={"raw": "192.0.2.1"}), 202)
    host = checked(await client.post(project + "/hosts", json={"ip_address": "192.0.2.1", "probe": True}), 201)
    assert len(queued) == 1 and host["origin"] == "ip"
    assert host["ip_addresses"][0]["ip_address"] == "192.0.2.1"
    assert checked(await client.get(project + "/hosts", params={"origin": "ip"}))["total"] == 1
