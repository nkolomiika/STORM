# frontend/src/storm/SwaggerEndpointImport.tsx

Сгенерировано из объявлений кода. [Правила чтения](../../../../METHODS.md).

Методов и именованных функций: **6**.

## readJson

[frontend/src/storm/SwaggerEndpointImport.tsx:13](../../../../../frontend/src/storm/SwaggerEndpointImport.tsx#L13)

```typescript
readJson(file: File) => Promise<unknown>
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `file` | `File` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<unknown>`.

## SwaggerEndpointImport

[frontend/src/storm/SwaggerEndpointImport.tsx:23](../../../../../frontend/src/storm/SwaggerEndpointImport.tsx#L23)

```typescript
SwaggerEndpointImport({ onParsed, hosts = [], disabled = false }: { hosts?: string[]; disabled?: boolean; onParsed: (lines: string[]) => void }) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `createPortal`, `parseHostOrigin`, `t`, `useEffect`, `useRef`, `useState`, `useToastStore`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `{ onParsed, hosts = [], disabled = false }` | `{ hosts?: string[]; disabled?: boolean; onParsed: (lines: string[]) => void }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `createPortal`
- `parseHostOrigin`
- `t`
- `useEffect`
- `useRef`
- `useState`
- `useToastStore`

</details>

## SwaggerEndpointImport.close

[frontend/src/storm/SwaggerEndpointImport.tsx:35](../../../../../frontend/src/storm/SwaggerEndpointImport.tsx#L35)

```typescript
close() => void
```

В теле вызывает `setBusy`, `setDragging`, `setHost`, `setOpen`, `setPending`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setBusy`
- `setDragging`
- `setHost`
- `setOpen`
- `setPending`

</details>

## SwaggerEndpointImport.onKey

[frontend/src/storm/SwaggerEndpointImport.tsx:38](../../../../../frontend/src/storm/SwaggerEndpointImport.tsx#L38)

```typescript
onKey(event: KeyboardEvent) => void
```

В теле вызывает `close`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `event` | `KeyboardEvent` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `close`

</details>

## SwaggerEndpointImport.preview

[frontend/src/storm/SwaggerEndpointImport.tsx:42](../../../../../frontend/src/storm/SwaggerEndpointImport.tsx#L42)

```typescript
preview(documents: SwaggerDocument[], origin?: string) => void
```

В теле вызывает `close`, `getApiErrorMessage`, `onParsed`, `parseSwaggerDocuments`, `pushToast`, `setPending`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `documents` | `SwaggerDocument[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `origin` | `string` | `undefined (optional)` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `close`
- `getApiErrorMessage`
- `onParsed`
- `parseSwaggerDocuments`
- `pushToast`
- `setPending`
- `t`

</details>

## SwaggerEndpointImport.load

[frontend/src/storm/SwaggerEndpointImport.tsx:54](../../../../../frontend/src/storm/SwaggerEndpointImport.tsx#L54)

```typescript
async load(files: File[]) => Promise<void>
```

В теле вызывает `Promise.all`, `files.map`, `files.reduce`, `files.some`, `getApiErrorMessage`, `preview`, `pushToast`, `setBusy`; полный список ниже.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `files` | `File[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

Явные throw в теле:

```typescript
new UserInputError(t("Choose up to 32 JSON files, 2 MB each, 8 MB total"))
new UserInputError(t("Choose JSON files"))
```

<details>
<summary>Прямые вызовы в теле</summary>

- `Promise.all`
- `files.map`
- `files.reduce`
- `files.some`
- `getApiErrorMessage`
- `preview`
- `pushToast`
- `setBusy`
- `t`

</details>
