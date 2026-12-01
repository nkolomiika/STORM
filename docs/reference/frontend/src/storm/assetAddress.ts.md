# frontend/src/storm/assetAddress.ts

Сгенерировано из объявлений кода. [Правила чтения](../../../../METHODS.md).

Методов и именованных функций: **4**.

## parseAssetAddress

[frontend/src/storm/assetAddress.ts:2](../../../../../frontend/src/storm/assetAddress.ts#L2)

```typescript
parseAssetAddress(value: string) => URL | null
```

Разбирает домен, IP или HTTP(S)-адрес без сетевых обращений.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `value` | `string` | `обязательный` | Входное значение преобразования/проверки. |

Возвращает: `URL \| null`.

<details>
<summary>Прямые вызовы в теле</summary>

- `/[\s\\]/.test`
- `/^[\da-f:.]+$/i.test`
- `/^[a-z][a-z\d+.-]*:\/\//i.test`
- `["https:", "http:"].includes`
- `name.split`
- `name.split(".").every`
- `name.startsWith`
- `text.startsWith`
- `url.hostname.replace`
- `urlHostname`
- `value.trim`

</details>

## parseHostOrigin

[frontend/src/storm/assetAddress.ts:18](../../../../../frontend/src/storm/assetAddress.ts#L18)

```typescript
parseHostOrigin(value: string) => URL | null
```

В поле выбора принимается только адрес сервера, в том числе с портом.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `value` | `string` | `обязательный` | Входное значение преобразования/проверки. |

Возвращает: `URL \| null`.

<details>
<summary>Прямые вызовы в теле</summary>

- `parseAssetAddress`

</details>

## isIpHostname

[frontend/src/storm/assetAddress.ts:23](../../../../../frontend/src/storm/assetAddress.ts#L23)

```typescript
isIpHostname(name: string) => boolean
```

В теле вызывает `/^\d+\.\d+\.\d+\.\d+$/.test`, `name.includes`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `name` | `string` | `обязательный` | Имя/название обрабатываемого объекта. |

Возвращает: `boolean`.

<details>
<summary>Прямые вызовы в теле</summary>

- `/^\d+\.\d+\.\d+\.\d+$/.test`
- `name.includes`

</details>

## urlHostname

[frontend/src/storm/assetAddress.ts:28](../../../../../frontend/src/storm/assetAddress.ts#L28)

```typescript
urlHostname(name: string) => string
```

В URL и заголовке Host IPv6-литерал записывается в квадратных скобках.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `name` | `string` | `обязательный` | Имя/название обрабатываемого объекта. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `name.indexOf`
- `name.lastIndexOf`
- `name.startsWith`

</details>
