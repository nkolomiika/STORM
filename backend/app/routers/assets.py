
from datetime import datetime

from fastapi import APIRouter, BackgroundTasks, Depends, Query, Request, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.enums import HostStatus
from app.dependencies import enforce_csrf, get_current_user, require_project_access
from app.farm import JsFarmService, enqueue_job
from app.models import User
from app.http_headers import content_disposition
from app.pagination import PageParams, PaginatedResponse, to_paginated_response
from app.schemas import (
    EndpointCreate,
    EndpointGroupHostUpdate,
    EndpointOut,
    EndpointUpdate,
    HiddenIpCreate,
    HostCreate,
    HostOut,
    HostUpdate,
    IpAddressChangeOut,
    IpAddressChangeRequest,
    JsBulkDeleteRequest,
    JsFileOut,
    PortCreate,
    PortOut,
    PortUpdate,
    ServiceCreate,
    ServiceOut,
    ServiceUpdate,
)
from app.services import AssetService

router = APIRouter(tags=["assets"])


@router.get("/projects/{project_id}/host-creation-times", response_model=list[datetime])
async def list_host_creation_times(
    project_id: int,
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> list[datetime]:
    """Даты создания всех хостов для графиков без IP, портов и эндпоинтов."""
    return await AssetService(db).list_host_creation_times(project_id)


@router.get("/projects/{project_id}/hosts", response_model=PaginatedResponse[HostOut])
async def list_hosts(
    project_id: int,
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=200),
    status_filter: HostStatus | None = Query(None, alias="status"),
    origin: str = Query("host", pattern="^(host|ip|all)$"),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> PaginatedResponse[HostOut]:
    """Возвращает список хостов проекта.

    По умолчанию только origin=host: служебные родители адресов из фермы IP
    в списке хостов не показываются. all — нужен фронту, чтобы одним запросом
    наполнить и таблицу хостов, и таблицу IP.
    """
    items, total = await AssetService(db).list_hosts(project_id, page, size, status_filter, origin)
    return to_paginated_response([HostOut.model_validate(it) for it in items], total, PageParams(page=page, size=size))


@router.post("/projects/{project_id}/hosts", response_model=HostOut, status_code=status.HTTP_201_CREATED)
async def create_host(
    project_id: int,
    payload: HostCreate,
    background_tasks: BackgroundTasks,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> HostOut:
    """Создаёт хост; probe=true запускает защищённую пробивку через очередь рекон-фермы."""
    host = await AssetService(db).create_host(project_id, payload.model_dump(), current_user.id, background_tasks=background_tasks)
    return HostOut.model_validate(host)


@router.get("/projects/{project_id}/hosts/{host_id}")
async def get_host(
    project_id: int,
    host_id: int,
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Возвращает хост с вложенными сущностями."""
    return await AssetService(db).get_host(project_id, host_id)


@router.put("/projects/{project_id}/hosts/{host_id}", response_model=HostOut)
async def update_host(
    project_id: int,
    host_id: int,
    payload: HostUpdate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> HostOut:
    """Обновляет хост."""
    host = await AssetService(db).update_host(project_id, host_id, payload.model_dump(exclude_unset=True), current_user.id)
    return HostOut.model_validate(host)


@router.delete("/projects/{project_id}/hosts/{host_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_host(
    project_id: int,
    host_id: int,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> None:
    """Удаляет хост."""
    await AssetService(db).delete_host(project_id, host_id, current_user.id)


# ── Скрытые IP: «удаление» адреса из вкладки IP без разрыва привязки к хостам ──
@router.put('/projects/{project_id}/ip-addresses/{old_ip}', response_model=IpAddressChangeOut, status_code=status.HTTP_202_ACCEPTED)
async def change_ip_address(
    project_id: int,
    old_ip: str,
    payload: IpAddressChangeRequest,
    background_tasks: BackgroundTasks,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Обновляет IP проекта и ставит повторный пробив после сброса старых замеров."""
    result = await AssetService(db).change_ip_address(project_id, old_ip, payload.ip_address, current_user.id)
    enqueue_job(result['job'], background_tasks)
    return result


@router.get("/projects/{project_id}/hidden-ips", response_model=list[str])
async def list_hidden_ips(
    project_id: int,
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> list[str]:
    """Адреса, скрытые из списка IP этого проекта (фронт фильтрует по ним)."""
    return await AssetService(db).list_hidden_ips(project_id)


@router.post("/projects/{project_id}/hidden-ips", status_code=status.HTTP_204_NO_CONTENT)
async def hide_ip(
    project_id: int,
    payload: HiddenIpCreate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> None:
    """Скрывает адрес из списка IP: сносит отдельную IP-запись (origin='ip') с этим
    адресом, но привязку к домен-хостам сохраняет."""
    await AssetService(db).hide_ip(project_id, payload.ip_address, current_user.id)


@router.delete("/projects/{project_id}/hidden-ips/{ip_address}", status_code=status.HTTP_204_NO_CONTENT)
async def unhide_ip(
    project_id: int,
    ip_address: str,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> None:
    """Снимает адрес со скрытия — снова показывается в списке IP."""
    await AssetService(db).unhide_ip(project_id, ip_address, current_user.id)


@router.get("/projects/{project_id}/hosts/{host_id}/ports", response_model=list[PortOut])
async def list_ports(
    project_id: int,
    host_id: int,
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> list[PortOut]:
    """Возвращает список портов хоста."""
    ports = await AssetService(db).list_ports(project_id, host_id)
    return [PortOut.model_validate(port) for port in ports]


@router.post("/projects/{project_id}/hosts/{host_id}/ports", response_model=PortOut, status_code=status.HTTP_201_CREATED)
async def create_port(
    project_id: int,
    host_id: int,
    payload: PortCreate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> PortOut:
    """Создаёт порт хоста."""
    port = await AssetService(db).create_port(project_id, host_id, payload.model_dump(), current_user.id)
    return PortOut.model_validate(port)


@router.get("/projects/{project_id}/hosts/{host_id}/ports/{port_id}", response_model=PortOut)
async def get_port(
    project_id: int,
    host_id: int,
    port_id: int,
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> PortOut:
    """Возвращает порт."""
    port = await AssetService(db).get_port(project_id, host_id, port_id)
    return PortOut.model_validate(port)


@router.put("/projects/{project_id}/hosts/{host_id}/ports/{port_id}", response_model=PortOut)
async def update_port(
    project_id: int,
    host_id: int,
    port_id: int,
    payload: PortUpdate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> PortOut:
    """Обновляет порт."""
    port = await AssetService(db).update_port(project_id, host_id, port_id, payload.model_dump(exclude_unset=True), current_user.id)
    return PortOut.model_validate(port)


@router.delete("/projects/{project_id}/hosts/{host_id}/ports/{port_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_port(
    project_id: int,
    host_id: int,
    port_id: int,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> None:
    """Удаляет порт."""
    await AssetService(db).delete_port(project_id, host_id, port_id, current_user.id)


@router.get("/projects/{project_id}/hosts/{host_id}/ports/{port_id}/services", response_model=list[ServiceOut])
async def list_services(
    project_id: int,
    host_id: int,
    port_id: int,
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> list[ServiceOut]:
    """Возвращает список сервисов порта."""
    services = await AssetService(db).list_services(project_id, host_id, port_id)
    return [ServiceOut.model_validate(service) for service in services]


@router.post(
    "/projects/{project_id}/hosts/{host_id}/ports/{port_id}/services",
    response_model=ServiceOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_service(
    project_id: int,
    host_id: int,
    port_id: int,
    payload: ServiceCreate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> ServiceOut:
    """Создаёт сервис."""
    service = await AssetService(db).create_service(project_id, host_id, port_id, payload.model_dump(), current_user.id)
    return ServiceOut.model_validate(service)


@router.put("/projects/{project_id}/hosts/{host_id}/ports/{port_id}/services/{service_id}", response_model=ServiceOut)
async def update_service(
    project_id: int,
    host_id: int,
    port_id: int,
    service_id: int,
    payload: ServiceUpdate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> ServiceOut:
    """Обновляет сервис."""
    service = await AssetService(db).update_service(
        project_id,
        host_id,
        port_id,
        service_id,
        payload.model_dump(exclude_unset=True),
        current_user.id,
    )
    return ServiceOut.model_validate(service)


@router.delete("/projects/{project_id}/hosts/{host_id}/ports/{port_id}/services/{service_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_service(
    project_id: int,
    host_id: int,
    port_id: int,
    service_id: int,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> None:
    """Удаляет сервис."""
    await AssetService(db).delete_service(project_id, host_id, port_id, service_id, current_user.id)


@router.get("/projects/{project_id}/js-files", response_model=PaginatedResponse[JsFileOut])
async def list_js_files(
    project_id: int,
    page: int = Query(1, ge=1),
    size: int = Query(200, ge=1, le=1000),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> PaginatedResponse[JsFileOut]:
    """JS-файлы проекта с находками (пагинация) — раздел JS группирует по хосту на фронте."""
    params = PageParams(page=page, size=size)
    items, total = await AssetService(db).list_js_files(project_id, params.offset, params.size)
    return to_paginated_response(
        [JsFileOut.model_validate(it) for it in items], total, params
    )


@router.post("/projects/{project_id}/js-files/bulk-delete", response_model=dict)
async def bulk_delete_js_files(
    project_id: int,
    payload: JsBulkDeleteRequest,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Удаляет JS-находки проекта по списку id. Отдаёт {"deleted": N}."""
    deleted = await AssetService(db).bulk_delete_js_files(project_id, payload.ids, current_user.id)
    return {"deleted": deleted}


@router.delete(
    "/projects/{project_id}/js-files/hosts/{host_id}", status_code=status.HTTP_204_NO_CONTENT
)
async def delete_js_for_host(
    project_id: int,
    host_id: int,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> None:
    """Удаляет все JS-находки одного хоста в проекте."""
    await AssetService(db).delete_js_for_host(project_id, host_id, current_user.id)


@router.get("/projects/{project_id}/js-files/archive")
async def download_js_archive(
    project_id: int,
    host_id: int | None = Query(None),
    _project=Depends(require_project_access),
    _current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Response:
    """Zip-архив найденных .js. Файлы в БД не хранятся — их URL докачиваются по
    требованию через тот же SSRF-safe транспорт, что и скан. `host_id` сужает
    архив до одного хоста; без него — все домены проекта."""
    name, blob = await JsFarmService(db).build_archive(project_id, host_id)
    return Response(
        content=blob,
        media_type="application/zip",
        headers={"Content-Disposition": content_disposition(name)},
    )


@router.get("/projects/{project_id}/hosts/{host_id}/endpoints", response_model=list[EndpointOut])
async def list_endpoints(
    project_id: int,
    host_id: int,
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> list[EndpointOut]:
    """Возвращает endpoints хоста."""
    endpoints = await AssetService(db).list_endpoints(project_id, host_id)
    return [EndpointOut.model_validate(endpoint) for endpoint in endpoints]


@router.put("/projects/{project_id}/hosts/{host_id}/endpoint-group")
async def set_endpoint_group_host(
    project_id: int, host_id: int, payload: EndpointGroupHostUpdate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> dict[str, int]:
    """Меняет адрес группы эндпоинтов в пределах доступного проекта."""
    destination = await AssetService(db).set_endpoint_group_host(project_id, host_id, payload.hostname, current_user.id)
    return {"host_id": destination}


@router.post("/projects/{project_id}/hosts/{host_id}/endpoints", response_model=EndpointOut, status_code=status.HTTP_201_CREATED)
async def create_endpoint(
    project_id: int,
    host_id: int,
    payload: EndpointCreate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> EndpointOut:
    """Создаёт endpoint."""
    endpoint = await AssetService(db).create_endpoint(project_id, host_id, payload.model_dump(), current_user.id)
    return EndpointOut.model_validate(endpoint)


@router.put("/projects/{project_id}/hosts/{host_id}/endpoints/{endpoint_id}", response_model=EndpointOut)
async def update_endpoint(
    project_id: int,
    host_id: int,
    endpoint_id: int,
    payload: EndpointUpdate,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> EndpointOut:
    """Обновляет endpoint."""
    endpoint = await AssetService(db).update_endpoint(project_id, host_id, endpoint_id, payload.model_dump(exclude_unset=True), current_user.id)
    return EndpointOut.model_validate(endpoint)


@router.delete("/projects/{project_id}/hosts/{host_id}/endpoints/{endpoint_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_endpoint(
    project_id: int,
    host_id: int,
    endpoint_id: int,
    _: None = Depends(enforce_csrf),
    current_user: User = Depends(get_current_user),
    _project=Depends(require_project_access),
    db: AsyncSession = Depends(get_db),
) -> None:
    """Удаляет endpoint."""
    await AssetService(db).delete_endpoint(project_id, host_id, endpoint_id, current_user.id)
