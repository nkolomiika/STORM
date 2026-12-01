# frontend/src/storm/HostPicker.tsx

Сгенерировано из объявлений кода. [Правила чтения](../../../../METHODS.md).

Методов и именованных функций: **2**.

## HostPicker

[frontend/src/storm/HostPicker.tsx:5](../../../../../frontend/src/storm/HostPicker.tsx#L5)

```typescript
HostPicker({ value, onChange, hosts, label, autoFocus = false }: { value: string; onChange: (value: string) => void; hosts: string[]; label: string; autoFocus?: boolean; }) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

Выбор адреса проекта с поиском и свободным вводом нового хоста или IP.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `{ value, onChange, hosts, label, autoFocus = false }` | `{ value: string; onChange: (value: string) => void; hosts: string[]; label: string; autoFocus?: boolean; }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `hosts.filter`
- `hosts.filter((host) => host.toLowerCase().includes(filter.toLowerCase())).slice`
- `matches.map`
- `t`
- `useId`
- `useState`

</details>

## HostPicker.pick

[frontend/src/storm/HostPicker.tsx:14](../../../../../frontend/src/storm/HostPicker.tsx#L14)

```typescript
pick(name: string) => void
```

В теле вызывает `onChange`, `setActive`, `setOpen`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `name` | `string` | `обязательный` | Имя/название обрабатываемого объекта. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `onChange`
- `setActive`
- `setOpen`

</details>
