# backend/app/asset_identity.py

Сгенерировано из объявлений кода. [Правила чтения](../../../METHODS.md).

Методов и именованных функций: **1**.

## lock_asset_addresses

[backend/app/asset_identity.py:9](../../../../backend/app/asset_identity.py#L9)

```python
async def lock_asset_addresses(db: AsyncSession, project_id: int, addresses: Iterable[str]) -> None
```

Сериализует создание одного адреса в проекте, в том числе при пакетном импорте.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `db` | `AsyncSession` | `обязательный` | Асинхронная SQLAlchemy-сессия текущего запроса. |
| `project_id` | `int` | `обязательный` | ID проекта; доступ проверяет dependency маршрута, принадлежность ресурса — сервис. |
| `addresses` | `Iterable[str]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `None`.

Прямые операции с БД: `db.execute`.

<details>
<summary>Прямые вызовы в теле</summary>

- `db.execute`
- `set`
- `sorted`
- `text`

</details>
