# frontend/src/storm/StormApp.tsx

Сгенерировано из объявлений кода. [Правила чтения](../../../../METHODS.md).

Методов и именованных функций: **323**.

## getApiErrorMessage

[frontend/src/storm/StormApp.tsx:204](../../../../../frontend/src/storm/StormApp.tsx#L204)

```typescript
getApiErrorMessage(error: unknown, fallback: string) => string
```

В теле вызывает `rawGetApiErrorMessage`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `error` | `unknown` | `обязательный` | Перехваченное исключение/ответ ошибки. |
| `fallback` | `string` | `обязательный` | Запасное значение при отсутствии основного. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `rawGetApiErrorMessage`
- `t`

</details>

## stop

[frontend/src/storm/StormApp.tsx:732](../../../../../frontend/src/storm/StormApp.tsx#L732)

```typescript
stop(e: { stopPropagation: () => void }) => void
```

В теле вызывает `e.stopPropagation`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `{ stopPropagation: () => void }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `e.stopPropagation`

</details>

## cap

[frontend/src/storm/StormApp.tsx:733](../../../../../frontend/src/storm/StormApp.tsx#L733)

```typescript
cap(s: string) => string
```

В теле вызывает `s.charAt`, `s.charAt(0).toUpperCase`, `s.slice`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `s` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `s.charAt`
- `s.charAt(0).toUpperCase`
- `s.slice`

</details>

## Collapse

[frontend/src/storm/StormApp.tsx:742](../../../../../frontend/src/storm/StormApp.tsx#L742)

```typescript
Collapse({ open, children }: { open: boolean; children: ReactNode }) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `{ open, children }` | `{ open: boolean; children: ReactNode }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

## FilePreview

[frontend/src/storm/StormApp.tsx:755](../../../../../frontend/src/storm/StormApp.tsx#L755)

```typescript
FilePreview({ file, onClose }: { file: ApiVulnFile; onClose: () => void }) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").ReactPortal
```

В теле вызывает `/(json|xml|javascript|x-sh|yaml|csv|html)/.test`, `Math.round`, `createPortal`, `ct.startsWith`, `t`, `useEffect`, `useState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `{ file, onClose }` | `{ file: ApiVulnFile; onClose: () => void }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").ReactPortal`.

<details>
<summary>Прямые вызовы в теле</summary>

- `/(json|xml|javascript|x-sh|yaml|csv|html)/.test`
- `Math.round`
- `createPortal`
- `ct.startsWith`
- `t`
- `useEffect`
- `useState`

</details>

## toggleIn

[frontend/src/storm/StormApp.tsx:829](../../../../../frontend/src/storm/StormApp.tsx#L829)

```typescript
toggleIn<T>(arr: T[], v: T) => T[]
```

Multi-select filter toggle: add the value if absent, drop it if already held.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `arr` | `T[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `v` | `T` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `T[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `arr.filter`
- `arr.includes`

</details>

## fstr

[frontend/src/storm/StormApp.tsx:831](../../../../../frontend/src/storm/StormApp.tsx#L831)

```typescript
fstr(v: string | string[] | undefined) => string
```

Coerce an editor-form value (string or tag-array) to a plain string.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string \| string[] \| undefined` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

## toDispDate

[frontend/src/storm/StormApp.tsx:834](../../../../../frontend/src/storm/StormApp.tsx#L834)

```typescript
toDispDate(s?: string) => string
```

dd.mm.yyyy → yyyy-mm-dd (for <input type=date>) and back.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `s` | `string` | `undefined (optional)` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `String`
- `String(s).match`

</details>

## fmtDateTime

[frontend/src/storm/StormApp.tsx:841](../../../../../frontend/src/storm/StormApp.tsx#L841)

```typescript
fmtDateTime(s?: string | null) => string
```

ISO-таймстамп → «ДД.ММ.ГГГГ, ЧЧ:ММ» (привлекательнее сырого ISO).

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `s` | `string \| null` | `undefined (optional)` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Number.isNaN`
- `String`
- `dt.getDate`
- `dt.getFullYear`
- `dt.getHours`
- `dt.getMinutes`
- `dt.getMonth`
- `dt.getTime`
- `p`

</details>

## fmtDateTime.p

[frontend/src/storm/StormApp.tsx:845](../../../../../frontend/src/storm/StormApp.tsx#L845)

```typescript
p(n: number) => string
```

В теле вызывает `String`, `String(n).padStart`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `n` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `String`
- `String(n).padStart`

</details>

## pathFor

[frontend/src/storm/StormApp.tsx:856](../../../../../frontend/src/storm/StormApp.tsx#L856)

```typescript
pathFor(s: { view: ViewId; nav: NavId; openProjectId: number | null; section: SectionId; reconView: ReconView; profileTab: ProfileTab; openVulnId: number | null; openNoteId: number | null; openHostId: number | null; openIp: string | null; openJsFileId: number | null; tasksOpenKey: string | null; }) => string
```

Build the URL path that represents the current navigation state.

The open vulnerability is part of the path (`…/vulns/{id}`) so that a finding
can be deep-linked — that is what notification and activity-feed links point
at. Keep this in sync with `navStateFromPath`: any field encoded here must be
parsed back there, or the round-trip through the router will drop it.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `s` | `{ view: ViewId; nav: NavId; openProjectId: number \| null; section: SectionId; reconView: ReconView; profileTab: ProfileTab; openVulnId: number \| null; openNoteId: number \| null; openHostId: number \| null; openIp: string \| null; openJsFileId: number \| null; tasksOpenKey: string \| null; }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `encodeURIComponent`

</details>

## navStateFromPath

[frontend/src/storm/StormApp.tsx:893](../../../../../frontend/src/storm/StormApp.tsx#L893)

```typescript
navStateFromPath(path: string) => Partial<StormState>
```

Parse a URL path back into the navigation-state fields it encodes.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `path` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Partial<StormState>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Number`
- `Number.isFinite`
- `["security", "api", "customizing"].includes`
- `decodeURIComponent`
- `entityId`
- `path.split`
- `path.split("/").filter`

</details>

## navStateFromPath.entityId

[frontend/src/storm/StormApp.tsx:913](../../../../../frontend/src/storm/StormApp.tsx#L913)

```typescript
entityId() => number | null
```

`/…/vulns/7` → 7; a missing or non-numeric segment → null.

Возвращает: `number \| null`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Number`
- `Number.isFinite`

</details>

## avatarLetter

[frontend/src/storm/StormApp.tsx:961](../../../../../frontend/src/storm/StormApp.tsx#L961)

```typescript
avatarLetter(username: string) => string
```

В теле вызывает `(Array.from(username.trim())[0] || "U").toUpperCase`, `Array.from`, `username.trim`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `username` | `string` | `обязательный` | Имя пользователя. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(Array.from(username.trim())[0] || "U").toUpperCase`
- `Array.from`
- `username.trim`

</details>

## computeCvss4

[frontend/src/storm/StormApp.tsx:974](../../../../../frontend/src/storm/StormApp.tsx#L974)

```typescript
computeCvss4(vector?: string) => { score: number; sev: Severity } | null
```

CVSS 4.0 scorer.

Раньше здесь была упрощённая формула из прототипа (сумма весов), которая
расходилась со спецификацией: например
CVSS:4.0/AV:L/AC:L/AT:P/PR:L/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N давала 8.8
вместо 7.3. Реальный CVSS 4.0 считается по MacroVector-таблицам, поэтому
используем спецификационную реализацию из ../cvss — ту же оценку выдаёт и
бэкенд (библиотека cvss), так что превью и сохранённое значение совпадают.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `vector` | `string` | `undefined (optional)` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `{ score: number; sev: Severity } \| null`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(vector || "").trim`
- `/^CVSS:4\.0\//i.test`
- `Number.isNaN`
- `calculateCvssScore`
- `severityFromCvssScore`

</details>

## renderMarkdown

[frontend/src/storm/StormApp.tsx:983](../../../../../frontend/src/storm/StormApp.tsx#L983)

```typescript
renderMarkdown(src: string) => ReactNode
```

Единый безопасный GFM-рендерер для заметок и Markdown-полей.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `src` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `ReactNode`.

## cumulativeSpark

[frontend/src/storm/StormApp.tsx:1001](../../../../../frontend/src/storm/StormApp.tsx#L1001)

```typescript
cumulativeSpark(timestamps: (string | null | undefined)[], startMs: number, endMs: number, w = 111, h = 30, pad = 3) => string
```

Cumulative-count sparkline driven by real "added at" timestamps.

X is the engagement window [start, end]; the line is drawn only up to today,
so an unfinished project stops partway across the card. Y is the running
number of entities created at or before each sampled instant — every add
pushes the line up, and a burst of adds shows as a steeper climb.

`startMs`/`endMs` are epoch millis (NaN when the project has no dates set); we
then fall back to the entities' own first/last timestamps so the card still
renders something meaningful.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `timestamps` | `(string \| null \| undefined)[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `startMs` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `endMs` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `w` | `number` | `111` | Определяется именем/типом и контрактом вызывающего кода. |
| `h` | `number` | `30` | Определяется именем/типом и контрактом вызывающего кода. |
| `pad` | `number` | `3` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Date.now`
- `Math.max`
- `Math.min`
- `Math.round`
- `Number.isFinite`
- `pts.join`
- `pts.push`
- `timestamps .map`
- `timestamps .map((t) => Date.parse(t ?? "")) .filter`
- `timestamps .map((t) => Date.parse(t ?? "")) .filter((t) => Number.isFinite(t)) .sort`

</details>

## sparkArea

[frontend/src/storm/StormApp.tsx:1049](../../../../../frontend/src/storm/StormApp.tsx#L1049)

```typescript
sparkArea(points: string, w: number, h = 30) => string
```

Замыкает спарклайн вниз до базовой линии — заливка того же цвета под графиком.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `points` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `w` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `h` | `number` | `30` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

## toStormMethod

[frontend/src/storm/StormApp.tsx:1063](../../../../../frontend/src/storm/StormApp.tsx#L1063)

```typescript
toStormMethod(m: ApiEndpoint["method"]) => Method
```

Сохраняем HTTP-метод без подмены HEAD/OPTIONS/TRACE/QUERY на GET.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `m` | `ApiEndpoint["method"]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Method`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(STORM_METHODS as string[]).includes`

</details>

## isFarmJobInFlight

[frontend/src/storm/StormApp.tsx:1069](../../../../../frontend/src/storm/StormApp.tsx#L1069)

```typescript
isFarmJobInFlight(status: string) => boolean
```

A farm job still worth polling. `pending`/`queued` are the recon-worker's
pre-run states — a job sits there until the worker picks it off the queue.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `status` | `string` | `обязательный` | Статус операции/ресурса; допустимые значения задаёт Enum или схема. |

Возвращает: `boolean`.

## toStormPort

[frontend/src/storm/StormApp.tsx:1074](../../../../../frontend/src/storm/StormApp.tsx#L1074)

```typescript
toStormPort(p: ApiPortWithServices) => Host["ports"][number]
```

Ports live under each IP on the backend; Storm shows them flat per host.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `p` | `ApiPortWithServices` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Host["ports"][number]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(p.services ?? []).map`

</details>

## toStormPorts

[frontend/src/storm/StormApp.tsx:1085](../../../../../frontend/src/storm/StormApp.tsx#L1085)

```typescript
toStormPorts(h: ApiHost) => Host["ports"]
```

В теле вызывает `h.ip_addresses.flatMap`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `h` | `ApiHost` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Host["ports"]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `h.ip_addresses.flatMap`

</details>

## toStormHost

[frontend/src/storm/StormApp.tsx:1089](../../../../../frontend/src/storm/StormApp.tsx#L1089)

```typescript
toStormHost(h: ApiHost, endpoints: Endpoint[] = []) => Host
```

В теле вызывает `h.ip_addresses.map`, `toStormPorts`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `h` | `ApiHost` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `endpoints` | `Endpoint[]` | `[]` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Host`.

<details>
<summary>Прямые вызовы в теле</summary>

- `h.ip_addresses.map`
- `toStormPorts`

</details>

## toStormVuln

[frontend/src/storm/StormApp.tsx:1112](../../../../../frontend/src/storm/StormApp.tsx#L1112)

```typescript
toStormVuln(v: ApiVulnerability, hostName: string) => Vuln
```

Backend workflow steps carry ids/endpoints/images; Storm's editor shows the text only.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `ApiVulnerability` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `hostName` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Vuln`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(() => { const rows = v.workflow_steps.map((s) => ({ desc: s.description || "", ids: s.image_file_ids || [] })); while (rows.length && !rows[rows.length - 1].desc.trim() && rows[rows.length - 1].ids.length === 0) rows.pop(); const stepImages: Record<number, number[]> = {}; rows.forEach((r, i) => { if (r.ids.length) stepImages[i] = r.ids; }); return { steps: rows.map((r) => r.desc), stepImages }; })`

</details>

## toStormNote

[frontend/src/storm/StormApp.tsx:1143](../../../../../frontend/src/storm/StormApp.tsx#L1143)

```typescript
toStormNote(n: ProjectNote) => Note
```

В теле вызывает `(n.updated_at || n.created_at || "").slice`, `toDispDate`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `n` | `ProjectNote` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Note`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(n.updated_at || n.created_at || "").slice`
- `toDispDate`

</details>

## toStormCred

[frontend/src/storm/StormApp.tsx:1153](../../../../../frontend/src/storm/StormApp.tsx#L1153)

```typescript
toStormCred(c: ApiProjectCredential) => Cred
```

В теле вызывает `(c.updated_at || c.created_at || "").slice`, `toDispDate`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `c` | `ApiProjectCredential` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Cred`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(c.updated_at || c.created_at || "").slice`
- `toDispDate`

</details>

## toStormMember

[frontend/src/storm/StormApp.tsx:1165](../../../../../frontend/src/storm/StormApp.tsx#L1165)

```typescript
toStormMember(m: ApiProjectMember, idx: number) => Member
```

В теле вызывает `avatarLetter`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `m` | `ApiProjectMember` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `idx` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Member`.

<details>
<summary>Прямые вызовы в теле</summary>

- `avatarLetter`

</details>

## actDetail

[frontend/src/storm/StormApp.tsx:1243](../../../../../frontend/src/storm/StormApp.tsx#L1243)

```typescript
actDetail(a: ProjectActivityItem, k: string) => string
```

В теле вызывает `String`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `a` | `ProjectActivityItem` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `k` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `String`

</details>

## activityLine

[frontend/src/storm/StormApp.tsx:1258](../../../../../frontend/src/storm/StormApp.tsx#L1258)

```typescript
activityLine(a: ProjectActivityItem, resolve: ActivityResolver) => ActivityLine
```

В теле вызывает `Array.isArray`, `String`, `a.details.targets.filter`, `actDetail`, `resolve`, `t`, `targets.join`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `a` | `ProjectActivityItem` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `resolve` | `ActivityResolver` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `ActivityLine`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Array.isArray`
- `String`
- `a.details.targets.filter`
- `actDetail`
- `resolve`
- `t`
- `targets.join`

</details>

## activitySubject

[frontend/src/storm/StormApp.tsx:1304](../../../../../frontend/src/storm/StormApp.tsx#L1304)

```typescript
activitySubject(type: string, n: number) => string
```

What the action applied to, straight after the verb: "3 IP addresses", "finding".

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `type` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `n` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `activityNoun`
- `type.replace`

</details>

## groupActivity

[frontend/src/storm/StormApp.tsx:1313](../../../../../frontend/src/storm/StormApp.tsx#L1313)

```typescript
groupActivity(items: ProjectActivityItem[], resolve: ActivityResolver = () => null) => ActivityGroup[]
```

В теле вызывает `flush`, `items .filter`, `items .filter((a) => !ACT_HIDDEN.has(a.entity_type || "")) .forEach`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `items` | `ProjectActivityItem[]` | `обязательный` | Набор элементов для обработки. |
| `resolve` | `ActivityResolver` | `() => null` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `ActivityGroup[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `flush`
- `items .filter`
- `items .filter((a) => !ACT_HIDDEN.has(a.entity_type || "")) .forEach`

</details>

## groupActivity.flush

[frontend/src/storm/StormApp.tsx:1316](../../../../../frontend/src/storm/StormApp.tsx#L1316)

```typescript
flush() => void
```

В теле вызывает `activitySubject`, `activityVerb`, `bucket.map`, `first.action.toLowerCase`, `first.action.toLowerCase().replace`, `groups.push`, `relTime`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `activitySubject`
- `activityVerb`
- `bucket.map`
- `first.action.toLowerCase`
- `first.action.toLowerCase().replace`
- `groups.push`
- `relTime`

</details>

## elapsedPct

[frontend/src/storm/StormApp.tsx:1363](../../../../../frontend/src/storm/StormApp.tsx#L1363)

```typescript
elapsedPct(startISO: string, endISO: string) => number
```

Percentage of the engagement window that has elapsed (the overview progress bar).

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `startISO` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `endISO` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `number`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Date.now`
- `Date.parse`
- `Math.max`
- `Math.min`
- `Math.round`
- `Number.isFinite`

</details>

## StormApp

[frontend/src/storm/StormApp.tsx:1371](../../../../../frontend/src/storm/StormApp.tsx#L1371)

```typescript
StormApp() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `(() => { const g = state.activityModalKey ? activityGroups.find((x) => x.key === state.activityModalKey) : undefined; const close = () => setState({ activityModalKey: null }); return modalShell( !!g, close, 60, 620, <> <h2 style={{ margin: 0, fontSize: 20, fontWeight: 800, color: "var(--st-text)", letterSpacing: "-.4px" }}> {g ? `${g.actor === "System" ? t("System") : g.actor} ${t(g.verb)} ${g.subject}` : ""} </h2> {g && <div className="mono" style={{ marginTop: 6, fontSize: 11.5, color: "var(--st-text-faint)" }}>{g.time}</div>} <div style={{ marginTop: 16, background: "var(--st-code-bg)", borderRadius: 10, padding: "12px 13px", display: "flex", flexDirection: "column", gap: 6, maxHeight: 420, overflow: "auto" }}> {g?.lines.map((l) => activityLineRow(l, g.tone))} </div> <div style={{ display: "flex", justifyContent: "flex-end", marginTop: 20 }}> <button className="clk" onClick={close} style={{ height: 40, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 10, background: "var(--st-surface)", font: "700 13px Inter,sans-serif", color: "var(--st-text-2)", cursor: "pointer" }}>{t("Close")}</button> </div> </> ); })`, `(() => { const total = vulns.filter((finding) => finding.sev !== "unrealized").length; const excluded = vulns.length - total; const pct = state.taskTrackerBulkTotal > 0 ? Math.round((state.taskTrackerBulkDone / state.taskTrackerBulkTotal) * 100) : 0; return ( <> <h2 style={{ margin: 0, fontSize: 21, fontWeight: 800, color: "var(--st-text)", letterSpacing: "-.4px" }}>{t("Export all to Task Tracker")}</h2> {excluded > 0 && <p style={{ color: "var(--st-text-2)", fontSize: 12 }}>{t("Unrealized findings skipped: {count}", { count: excluded })}</p>} <div style={{ marginTop: 16 }}> {state.taskTrackerBulkFinished ? ( <div style={{ border: "1px solid var(--st-success-soft)", background: "var(--st-success-soft)", borderRadius: 12, padding: "14px 16px" }}> <div style={{ display: "flex", alignItems: "center", gap: 9, marginBottom: 8 }}><Icon name="check-circle" size={18} color="var(--st-success)" sw={2.2} /><span style={{ font: "700 13.5px Inter,sans-serif", color: "var(--st-text)" }}>{t("Export finished")}</span></div> <div style={{ font: "600 13px Inter,sans-serif", color: "var(--st-text-2)", lineHeight: 1.7 }}> {t("Created:")} <b>{state.taskTrackerBulkCreated}</b><br /> {t("Already linked (skipped):")} <b>{state.taskTrackerBulkSkipped}</b><br /> {t("Failed:")} <b style={{ color: state.taskTrackerBulkFailed ? "var(--st-danger)" : "var(--st-text-2)" }}>{state.taskTrackerBulkFailed}</b> </div> </div> ) : state.taskTrackerBulkRunning ? ( <div> <div style={{ font: "600 13px Inter,sans-serif", color: "var(--st-text-2)", marginBottom: 10 }}>{t("Exporting")} {state.taskTrackerBulkDone} / {state.taskTrackerBulkTotal}…</div> <div style={{ height: 8, background: "var(--st-divider)", borderRadius: 6, overflow: "hidden" }}> <div style={{ width: `${pct}%`, height: "100%", background: "var(--st-accent)", transition: "width .2s" }} /> </div> </div> ) : ( <div style={{ font: "600 13px Inter,sans-serif", color: "var(--st-text-2)", lineHeight: 1.5 }}> {t("This will create a Task Tracker issue (in To Do) for each of the")} <b style={{ color: "var(--st-text)" }}>{total}</b> {t("listed")} {total === 1 ? t("vulnerability") : t("vulnerabilities")} {t("(page filters apply). Already-linked findings are skipped.")} </div> )} </div> <div style={{ display: "flex", justifyContent: "flex-end", gap: 10, marginTop: 22 }}> {state.taskTrackerBulkFinished ? ( <> {state.taskTrackerBulkProjectUrl && ( <a className="clk" href={state.taskTrackerBulkProjectUrl} target="_blank" rel="noreferrer" style={{ height: 42, padding: "0 20px", borderRadius: 11, background: "var(--st-accent-2)", color: "var(--st-on-accent)", font: "700 13.5px Inter,sans-serif", display: "inline-flex", alignItems: "center", textDecoration: "none" }}>{t("Open Task Tracker")}</a> )} <button className="clk" onClick={closeBulkTaskTracker} style={{ height: 42, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 11, background: "var(--st-surface)", font: "700 13.5px Inter,sans-serif", color: "var(--st-text-2)" }}>{t("Done")}</button> </> ) : ( <> <button className="clk" onClick={closeBulkTaskTracker} disabled={state.taskTrackerBulkRunning} style={{ height: 42, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 11, background: "var(--st-surface)", font: "700 13.5px Inter,sans-serif", color: "var(--st-text-2)", cursor: state.taskTrackerBulkRunning ? "default" : "pointer" }}>{t("Cancel")}</button> <button className="clk" onClick={doBulkTaskTrackerExport} disabled={state.taskTrackerBulkRunning || total === 0} style={{ height: 42, padding: "0 22px", border: "none", borderRadius: 11, background: state.taskTrackerBulkRunning || total === 0 ? "var(--st-accent-muted)" : "var(--st-accent-2)", color: "var(--st-on-accent)", font: "700 13.5px Inter,sans-serif", cursor: state.taskTrackerBulkRunning || total === 0 ? "default" : "pointer" }}> {state.taskTrackerBulkRunning ? t("Exporting…") : `${t("Export")} ${total}`} </button> </> )} </div> </> ); })`, `(() => { const v = state.taskTrackerExportVulnId != null ? d.vulns.find((x) => x.id === state.taskTrackerExportVulnId) : undefined; const link = state.taskTrackerExportLink; const isLinked = !!(link && link.status === "linked" && link.task_tracker_issue_key); const exportDisabled = state.taskTrackerExportBusy || state.taskTrackerExportChecking; return ( <> <h2 style={{ margin: 0, fontSize: 21, fontWeight: 800, color: "var(--st-text)", letterSpacing: "-.4px" }}>{t("Export to Task Tracker")}</h2> {v && ( <div style={{ display: "flex", alignItems: "center", gap: 10, marginTop: 16, padding: "12px 14px", border: "1px solid var(--st-divider)", borderRadius: 12 }}> <span style={{ font: "700 10px Inter,sans-serif", textTransform: "uppercase", letterSpacing: ".5px", borderRadius: 7, padding: "4px 9px", background: SEV[v.sev].bg, color: SEV[v.sev].color, flex: "none" }}>{t(v.sev)}</span> <div style={{ minWidth: 0 }}> <div style={{ font: "600 14px Inter,sans-serif", color: "var(--st-text)", overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>{v.title}</div> <div className="mono" style={{ fontSize: 12, color: "var(--st-text-3)", marginTop: 2 }}>{v.host}</div> </div> </div> )} {/* Статус-блок рендерим ТОЛЬКО когда есть что показать (проверка / уже экспортировано / ошибка). Иначе — без пустого зарезервированного пространства: карточка находки идёт сразу к кнопкам. */} {(state.taskTrackerExportChecking || isLinked || state.taskTrackerExportError) && ( <div style={{ marginTop: 16 }}> {state.taskTrackerExportChecking ? ( <div style={{ font: "600 13px Inter,sans-serif", color: "var(--st-text-3)" }}>{t("Checking status…")}</div> ) : isLinked ? ( <div style={{ display: "flex", alignItems: "center", gap: 10, border: "1px solid var(--st-success-soft)", background: "var(--st-success-soft)", borderRadius: 12, padding: "13px 15px" }}> <Icon name="check-circle" size={18} color="var(--st-success)" sw={2.2} /> <div style={{ font: "600 13.5px Inter,sans-serif", color: "var(--st-text)" }}> {t("Already exported:")}{" "} <a href={link!.task_tracker_issue_url} target="_blank" rel="noreferrer" style={{ color: "var(--st-accent)", fontWeight: 700 }}>{link!.task_tracker_issue_key}</a> </div> </div> ) : ( <div style={{ color: "var(--st-danger)", font: "600 12.5px Inter,sans-serif" }}>{state.taskTrackerExportError}</div> )} </div> )} <div style={{ display: "flex", justifyContent: "flex-end", gap: 10, marginTop: 22 }}> {isLinked ? ( <> <a className="clk" href={link!.task_tracker_issue_url} target="_blank" rel="noreferrer" style={{ height: 42, padding: "0 20px", borderRadius: 11, background: "var(--st-accent-2)", color: "var(--st-on-accent)", font: "700 13.5px Inter,sans-serif", display: "inline-flex", alignItems: "center", textDecoration: "none" }}>{t("Open in Task Tracker")}</a> <button className="clk" onClick={closeTaskTrackerExport} style={{ height: 42, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 11, background: "var(--st-surface)", font: "700 13.5px Inter,sans-serif", color: "var(--st-text-2)" }}>{t("Done")}</button> </> ) : ( <> <button className="clk" onClick={closeTaskTrackerExport} style={{ height: 42, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 11, background: "var(--st-surface)", font: "700 13.5px Inter,sans-serif", color: "var(--st-text-2)" }}>{t("Cancel")}</button> <button className="clk" onClick={doTaskTrackerExport} disabled={exportDisabled} style={{ height: 42, padding: "0 22px", border: "none", borderRadius: 11, background: exportDisabled ? "var(--st-accent-muted)" : "var(--st-accent-2)", color: "var(--st-on-accent)", font: "700 13.5px Inter,sans-serif", cursor: exportDisabled ? "default" : "pointer" }}> {state.taskTrackerExportBusy ? t("Exporting…") : t("Export")} </button> </> )} </div> </> ); })`, `([ { id: "projects" as const, icon: "folder" as const, label: "Projects", onClick: selProjects }, { id: "tasks" as const, icon: "check-square" as const, label: "Tasks", onClick: () => setState({ nav: "tasks", view: "list", tasksOpenKey: null }) }, { id: "docs" as const, icon: "doc" as const, label: "Docs", onClick: () => setState({ nav: "docs", view: "list" }) }, ...(isAdmin ? [{ id: "members" as const, icon: "users" as const, label: "Members", onClick: selWSMembers }] : []), ]).map`, `(["critical", "high", "medium", "low", "info", "unrealized"] as Severity[]).map`, `(state.apiJsFiles ?? []).map`, `(state.apiMembers ?? []).some`, `(state.apiProjects ?? []).map`; полный список ниже.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(() => { const g = state.activityModalKey ? activityGroups.find((x) => x.key === state.activityModalKey) : undefined; const close = () => setState({ activityModalKey: null }); return modalShell( !!g, close, 60, 620, <> <h2 style={{ margin: 0, fontSize: 20, fontWeight: 800, color: "var(--st-text)", letterSpacing: "-.4px" }}> {g ? `${g.actor === "System" ? t("System") : g.actor} ${t(g.verb)} ${g.subject}` : ""} </h2> {g && <div className="mono" style={{ marginTop: 6, fontSize: 11.5, color: "var(--st-text-faint)" }}>{g.time}</div>} <div style={{ marginTop: 16, background: "var(--st-code-bg)", borderRadius: 10, padding: "12px 13px", display: "flex", flexDirection: "column", gap: 6, maxHeight: 420, overflow: "auto" }}> {g?.lines.map((l) => activityLineRow(l, g.tone))} </div> <div style={{ display: "flex", justifyContent: "flex-end", marginTop: 20 }}> <button className="clk" onClick={close} style={{ height: 40, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 10, background: "var(--st-surface)", font: "700 13px Inter,sans-serif", color: "var(--st-text-2)", cursor: "pointer" }}>{t("Close")}</button> </div> </> ); })`
- `(() => { const total = vulns.filter((finding) => finding.sev !== "unrealized").length; const excluded = vulns.length - total; const pct = state.taskTrackerBulkTotal > 0 ? Math.round((state.taskTrackerBulkDone / state.taskTrackerBulkTotal) * 100) : 0; return ( <> <h2 style={{ margin: 0, fontSize: 21, fontWeight: 800, color: "var(--st-text)", letterSpacing: "-.4px" }}>{t("Export all to Task Tracker")}</h2> {excluded > 0 && <p style={{ color: "var(--st-text-2)", fontSize: 12 }}>{t("Unrealized findings skipped: {count}", { count: excluded })}</p>} <div style={{ marginTop: 16 }}> {state.taskTrackerBulkFinished ? ( <div style={{ border: "1px solid var(--st-success-soft)", background: "var(--st-success-soft)", borderRadius: 12, padding: "14px 16px" }}> <div style={{ display: "flex", alignItems: "center", gap: 9, marginBottom: 8 }}><Icon name="check-circle" size={18} color="var(--st-success)" sw={2.2} /><span style={{ font: "700 13.5px Inter,sans-serif", color: "var(--st-text)" }}>{t("Export finished")}</span></div> <div style={{ font: "600 13px Inter,sans-serif", color: "var(--st-text-2)", lineHeight: 1.7 }}> {t("Created:")} <b>{state.taskTrackerBulkCreated}</b><br /> {t("Already linked (skipped):")} <b>{state.taskTrackerBulkSkipped}</b><br /> {t("Failed:")} <b style={{ color: state.taskTrackerBulkFailed ? "var(--st-danger)" : "var(--st-text-2)" }}>{state.taskTrackerBulkFailed}</b> </div> </div> ) : state.taskTrackerBulkRunning ? ( <div> <div style={{ font: "600 13px Inter,sans-serif", color: "var(--st-text-2)", marginBottom: 10 }}>{t("Exporting")} {state.taskTrackerBulkDone} / {state.taskTrackerBulkTotal}…</div> <div style={{ height: 8, background: "var(--st-divider)", borderRadius: 6, overflow: "hidden" }}> <div style={{ width: `${pct}%`, height: "100%", background: "var(--st-accent)", transition: "width .2s" }} /> </div> </div> ) : ( <div style={{ font: "600 13px Inter,sans-serif", color: "var(--st-text-2)", lineHeight: 1.5 }}> {t("This will create a Task Tracker issue (in To Do) for each of the")} <b style={{ color: "var(--st-text)" }}>{total}</b> {t("listed")} {total === 1 ? t("vulnerability") : t("vulnerabilities")} {t("(page filters apply). Already-linked findings are skipped.")} </div> )} </div> <div style={{ display: "flex", justifyContent: "flex-end", gap: 10, marginTop: 22 }}> {state.taskTrackerBulkFinished ? ( <> {state.taskTrackerBulkProjectUrl && ( <a className="clk" href={state.taskTrackerBulkProjectUrl} target="_blank" rel="noreferrer" style={{ height: 42, padding: "0 20px", borderRadius: 11, background: "var(--st-accent-2)", color: "var(--st-on-accent)", font: "700 13.5px Inter,sans-serif", display: "inline-flex", alignItems: "center", textDecoration: "none" }}>{t("Open Task Tracker")}</a> )} <button className="clk" onClick={closeBulkTaskTracker} style={{ height: 42, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 11, background: "var(--st-surface)", font: "700 13.5px Inter,sans-serif", color: "var(--st-text-2)" }}>{t("Done")}</button> </> ) : ( <> <button className="clk" onClick={closeBulkTaskTracker} disabled={state.taskTrackerBulkRunning} style={{ height: 42, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 11, background: "var(--st-surface)", font: "700 13.5px Inter,sans-serif", color: "var(--st-text-2)", cursor: state.taskTrackerBulkRunning ? "default" : "pointer" }}>{t("Cancel")}</button> <button className="clk" onClick={doBulkTaskTrackerExport} disabled={state.taskTrackerBulkRunning || total === 0} style={{ height: 42, padding: "0 22px", border: "none", borderRadius: 11, background: state.taskTrackerBulkRunning || total === 0 ? "var(--st-accent-muted)" : "var(--st-accent-2)", color: "var(--st-on-accent)", font: "700 13.5px Inter,sans-serif", cursor: state.taskTrackerBulkRunning || total === 0 ? "default" : "pointer" }}> {state.taskTrackerBulkRunning ? t("Exporting…") : `${t("Export")} ${total}`} </button> </> )} </div> </> ); })`
- `(() => { const v = state.taskTrackerExportVulnId != null ? d.vulns.find((x) => x.id === state.taskTrackerExportVulnId) : undefined; const link = state.taskTrackerExportLink; const isLinked = !!(link && link.status === "linked" && link.task_tracker_issue_key); const exportDisabled = state.taskTrackerExportBusy || state.taskTrackerExportChecking; return ( <> <h2 style={{ margin: 0, fontSize: 21, fontWeight: 800, color: "var(--st-text)", letterSpacing: "-.4px" }}>{t("Export to Task Tracker")}</h2> {v && ( <div style={{ display: "flex", alignItems: "center", gap: 10, marginTop: 16, padding: "12px 14px", border: "1px solid var(--st-divider)", borderRadius: 12 }}> <span style={{ font: "700 10px Inter,sans-serif", textTransform: "uppercase", letterSpacing: ".5px", borderRadius: 7, padding: "4px 9px", background: SEV[v.sev].bg, color: SEV[v.sev].color, flex: "none" }}>{t(v.sev)}</span> <div style={{ minWidth: 0 }}> <div style={{ font: "600 14px Inter,sans-serif", color: "var(--st-text)", overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>{v.title}</div> <div className="mono" style={{ fontSize: 12, color: "var(--st-text-3)", marginTop: 2 }}>{v.host}</div> </div> </div> )} {/* Статус-блок рендерим ТОЛЬКО когда есть что показать (проверка / уже экспортировано / ошибка). Иначе — без пустого зарезервированного пространства: карточка находки идёт сразу к кнопкам. */} {(state.taskTrackerExportChecking || isLinked || state.taskTrackerExportError) && ( <div style={{ marginTop: 16 }}> {state.taskTrackerExportChecking ? ( <div style={{ font: "600 13px Inter,sans-serif", color: "var(--st-text-3)" }}>{t("Checking status…")}</div> ) : isLinked ? ( <div style={{ display: "flex", alignItems: "center", gap: 10, border: "1px solid var(--st-success-soft)", background: "var(--st-success-soft)", borderRadius: 12, padding: "13px 15px" }}> <Icon name="check-circle" size={18} color="var(--st-success)" sw={2.2} /> <div style={{ font: "600 13.5px Inter,sans-serif", color: "var(--st-text)" }}> {t("Already exported:")}{" "} <a href={link!.task_tracker_issue_url} target="_blank" rel="noreferrer" style={{ color: "var(--st-accent)", fontWeight: 700 }}>{link!.task_tracker_issue_key}</a> </div> </div> ) : ( <div style={{ color: "var(--st-danger)", font: "600 12.5px Inter,sans-serif" }}>{state.taskTrackerExportError}</div> )} </div> )} <div style={{ display: "flex", justifyContent: "flex-end", gap: 10, marginTop: 22 }}> {isLinked ? ( <> <a className="clk" href={link!.task_tracker_issue_url} target="_blank" rel="noreferrer" style={{ height: 42, padding: "0 20px", borderRadius: 11, background: "var(--st-accent-2)", color: "var(--st-on-accent)", font: "700 13.5px Inter,sans-serif", display: "inline-flex", alignItems: "center", textDecoration: "none" }}>{t("Open in Task Tracker")}</a> <button className="clk" onClick={closeTaskTrackerExport} style={{ height: 42, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 11, background: "var(--st-surface)", font: "700 13.5px Inter,sans-serif", color: "var(--st-text-2)" }}>{t("Done")}</button> </> ) : ( <> <button className="clk" onClick={closeTaskTrackerExport} style={{ height: 42, padding: "0 20px", border: "1px solid var(--st-border)", borderRadius: 11, background: "var(--st-surface)", font: "700 13.5px Inter,sans-serif", color: "var(--st-text-2)" }}>{t("Cancel")}</button> <button className="clk" onClick={doTaskTrackerExport} disabled={exportDisabled} style={{ height: 42, padding: "0 22px", border: "none", borderRadius: 11, background: exportDisabled ? "var(--st-accent-muted)" : "var(--st-accent-2)", color: "var(--st-on-accent)", font: "700 13.5px Inter,sans-serif", cursor: exportDisabled ? "default" : "pointer" }}> {state.taskTrackerExportBusy ? t("Exporting…") : t("Export")} </button> </> )} </div> </> ); })`
- `([ { id: "projects" as const, icon: "folder" as const, label: "Projects", onClick: selProjects }, { id: "tasks" as const, icon: "check-square" as const, label: "Tasks", onClick: () => setState({ nav: "tasks", view: "list", tasksOpenKey: null }) }, { id: "docs" as const, icon: "doc" as const, label: "Docs", onClick: () => setState({ nav: "docs", view: "list" }) }, ...(isAdmin ? [{ id: "members" as const, icon: "users" as const, label: "Members", onClick: selWSMembers }] : []), ]).map`
- `(["critical", "high", "medium", "low", "info", "unrealized"] as Severity[]).map`
- `(state.apiJsFiles ?? []).map`
- `(state.apiMembers ?? []).some`
- `(state.apiProjects ?? []).map`
- `API_SCOPES.map`
- `Object.fromEntries`
- `PROJECT_STATUS_ORDER.map`
- `REPORT_KINDS.map`
- `String`
- `VSTATUS_OPEN.reduce`
- `VSTATUS_ORDER.map`
- `[...ipRowsByAddr.values()] // Скрытые («удалённые» из списка) адреса не показываем — привязка к хостам при // этом сохранена на бэке, адрес просто не значится во вкладке IP. .filter`
- `[...ipRowsByAddr.values()] // Скрытые («удалённые» из списка) адреса не показываем — привязка к хостам при // этом сохранена на бэке, адрес просто не значится во вкладке IP. .filter((row0) => !state.hiddenIps.includes(row0.ip)) .map`
- `[...ipRowsByAddr.values()] // Скрытые («удалённые» из списка) адреса не показываем — привязка к хостам при // этом сохранена на бэке, адрес просто не значится во вкладке IP. .filter((row0) => !state.hiddenIps.includes(row0.ip)) .map((row0) => { // Bare-IP measurement wins; domain probe is the fallback for addresses only // ever resolved from a domain. const meas = row0.ipMeas ?? row0.domainMeas ?? { ports: [], status: "unknown" as Host["status"] }; const row = { ...row0, ports: meas.ports, status: meas.status }; // Dedup names across every host that carries the address; a name confirmed // by any of them is confirmed. PTR entries win over a bare host name. const byName = new Map<string, { hostname: string; source: string; confirmed: boolean }>(); for (const n of row.names) { const cur = byName.get(n.hostname); if (!cur) byName.set(n.hostname, { ...n }); else { cur.confirmed = cur.confirmed || n.confirmed; if (cur.source !== "ptr" && n.source === "ptr") cur.source = n.source; } } const names = [...byName.values()].sort( (a, b) => Number(b.confirmed) - Number(a.confirmed) || a.hostname.localeCompare(b.hostname), ); return { ...row, names }; }) .filter`
- `[...ipRowsByAddr.values()] // Скрытые («удалённые» из списка) адреса не показываем — привязка к хостам при // этом сохранена на бэке, адрес просто не значится во вкладке IP. .filter((row0) => !state.hiddenIps.includes(row0.ip)) .map((row0) => { // Bare-IP measurement wins; domain probe is the fallback for addresses only // ever resolved from a domain. const meas = row0.ipMeas ?? row0.domainMeas ?? { ports: [], status: "unknown" as Host["status"] }; const row = { ...row0, ports: meas.ports, status: meas.status }; // Dedup names across every host that carries the address; a name confirmed // by any of them is confirmed. PTR entries win over a bare host name. const byName = new Map<string, { hostname: string; source: string; confirmed: boolean }>(); for (const n of row.names) { const cur = byName.get(n.hostname); if (!cur) byName.set(n.hostname, { ...n }); else { cur.confirmed = cur.confirmed || n.confirmed; if (cur.source !== "ptr" && n.source === "ptr") cur.source = n.source; } } const names = [...byName.values()].sort( (a, b) => Number(b.confirmed) - Number(a.confirmed) || a.hostname.localeCompare(b.hostname), ); return { ...row, names }; }) .filter( (row) => !ipQ || row.ip.toLowerCase().includes(ipQ) || row.names.some((n) => n.hostname.toLowerCase().includes(ipQ)), ) // Same status filter as hosts. The Status *column* is gone from this table, // but filtering by HTTP code still answers a real question here. .filter`
- `[...ipRowsByAddr.values()] // Скрытые («удалённые» из списка) адреса не показываем — привязка к хостам при // этом сохранена на бэке, адрес просто не значится во вкладке IP. .filter((row0) => !state.hiddenIps.includes(row0.ip)) .map((row0) => { // Bare-IP measurement wins; domain probe is the fallback for addresses only // ever resolved from a domain. const meas = row0.ipMeas ?? row0.domainMeas ?? { ports: [], status: "unknown" as Host["status"] }; const row = { ...row0, ports: meas.ports, status: meas.status }; // Dedup names across every host that carries the address; a name confirmed // by any of them is confirmed. PTR entries win over a bare host name. const byName = new Map<string, { hostname: string; source: string; confirmed: boolean }>(); for (const n of row.names) { const cur = byName.get(n.hostname); if (!cur) byName.set(n.hostname, { ...n }); else { cur.confirmed = cur.confirmed || n.confirmed; if (cur.source !== "ptr" && n.source === "ptr") cur.source = n.source; } } const names = [...byName.values()].sort( (a, b) => Number(b.confirmed) - Number(a.confirmed) || a.hostname.localeCompare(b.hostname), ); return { ...row, names }; }) .filter( (row) => !ipQ || row.ip.toLowerCase().includes(ipQ) || row.names.some((n) => n.hostname.toLowerCase().includes(ipQ)), ) // Same status filter as hosts. The Status *column* is gone from this table, // but filtering by HTTP code still answers a real question here. .filter((row) => matchesStatusFilters(row.ports, row.status, state.ipFilters)) .map`
- `[...new Set(jsFilesFiltered.map((f) => f.host))].map`
- `allProjects .filter`
- `allProjects .filter((p) => (state.tab === "active" ? !isArchivedStatus(p.status) : isArchivedStatus(p.status))) .filter`
- `allProjects.filter`
- `avatarLetter`
- `computeCvss4`
- `d.members.map`
- `d.notes.find`
- `d.vulns .map`
- `d.vulns .map((v, idx) => ({ v, idx })) .filter`
- `d.vulns .map((v, idx) => ({ v, idx })) .filter( ({ v }) => (!vfA || v.author.toLowerCase().includes(vfA)) && (vfS.length === 0 || vfS.includes(v.status)) && (vfSev.length === 0 || vfSev.includes(v.sev)) && (!vfQ || v.host.toLowerCase().includes(vfQ) || v.title.toLowerCase().includes(vfQ)) ) // Newest first: a just-added finding lands at the top, not buried at the end. // idx is captured above, so edit/delete still address the right d.vulns entry. .sort`
- `d.vulns .map((v, idx) => ({ v, idx })) .filter( ({ v }) => (!vfA || v.author.toLowerCase().includes(vfA)) && (vfS.length === 0 || vfS.includes(v.status)) && (vfSev.length === 0 || vfSev.includes(v.sev)) && (!vfQ || v.host.toLowerCase().includes(vfQ) || v.title.toLowerCase().includes(vfQ)) ) // Newest first: a just-added finding lands at the top, not buried at the end. // idx is captured above, so edit/delete still address the right d.vulns entry. .sort((a, b) => b.v.id - a.v.id) .map`
- `d.vulns.filter`
- `d.vulns.find`
- `d.vulns.forEach`
- `datesInvalid`
- `editorFields.map`
- `efCfg.filter`
- `efCfg.map`
- `elapsedPct`
- `emptyAppsecFields`
- `endpointGroups.reduce`
- `fileBase`
- `fstr`
- `fstr(state.editorForm.ip).trim`
- `groupActivity`
- `hosts .map`
- `hosts .map((h, idx) => ({ h, idx })) .filter`
- `hosts.find`
- `hosts.forEach`
- `ipRowsByAddr.values`
- `ipsRows.find`
- `isFarmJobInFlight`
- `jsFiles.filter`
- `jsFiles.find`
- `jsFilesFiltered.map`
- `meAvatar`
- `modalFooter`
- `modalShell`
- `new Date().toISOString`
- `new Date().toISOString().slice`
- `notifs.filter`
- `notifs.map`
- `projRows.sort`
- `renderDetail`
- `renderNoAccessPage`
- `renderProfile`
- `renderProjects`
- `renderTasks`
- `renderWorkspaceMembers`
- `secStyle`
- `state.apiProjects?.find`
- `state.epHostQuery.trim`
- `state.epHostQuery.trim().toLowerCase`
- `state.epPathQuery.trim`
- `state.epPathQuery.trim().toLowerCase`
- `state.ipQuery.trim`
- `state.ipQuery.trim().toLowerCase`
- `state.jsQuery.trim`
- `state.jsQuery.trim().toLowerCase`
- `state.newName.trim`
- `state.noteForm.title.trim`
- `state.notifs.map`
- `state.query.trim`
- `state.query.trim().toLowerCase`
- `state.vulnFilterAuthor.trim`
- `state.vulnFilterAuthor.trim().toLowerCase`
- `state.vulnFilterHost.trim`
- `state.vulnFilterHost.trim().toLowerCase`
- `state.workspaceUsers.filter`
- `stsMissing.map`
- `stsMissing.map((field) => t(field)).join`
- `t`
- `toDispDate`
- `useAuthStore`
- `useEffect`
- `useLangStore`
- `useLocation`
- `useMemo`
- `useNavigate`
- `useReconJobPolling`
- `useRef`
- `useState`
- `useThemeStore`
- `useToastStore`
- `vdCvss.score.toFixed`
- `vfPill`

</details>

## StormApp.sync

[frontend/src/storm/StormApp.tsx:1375](../../../../../frontend/src/storm/StormApp.tsx#L1375)

```typescript
sync() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.setState

[frontend/src/storm/StormApp.tsx:1392](../../../../../frontend/src/storm/StormApp.tsx#L1392)

```typescript
setState(patch: Partial<StormState> | ((s: StormState) => Partial<StormState>)) => void
```

В теле вызывает `setStateRaw`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `patch` | `Partial<StormState> \| ((s: StormState) => Partial<StormState>)` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.toggle

[frontend/src/storm/StormApp.tsx:1394](../../../../../frontend/src/storm/StormApp.tsx#L1394)

```typescript
toggle(k: keyof StormState) => void
```

В теле вызывает `setStateRaw`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `k` | `keyof StormState` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.clearAvatarPick

[frontend/src/storm/StormApp.tsx:1431](../../../../../frontend/src/storm/StormApp.tsx#L1431)

```typescript
clearAvatarPick() => void
```

В теле вызывает `setAvatarFile`, `setAvatarPreview`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setAvatarFile`
- `setAvatarPreview`

</details>

## StormApp.onAvatarPick

[frontend/src/storm/StormApp.tsx:1439](../../../../../frontend/src/storm/StormApp.tsx#L1439)

```typescript
onAvatarPick(e: ChangeEvent<HTMLInputElement>) => void
```

В теле вызывает `AVATAR_TYPES.includes`, `pushToast`, `setAvatarFile`, `setAvatarPreview`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ChangeEvent<HTMLInputElement>` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `AVATAR_TYPES.includes`
- `pushToast`
- `setAvatarFile`
- `setAvatarPreview`
- `t`

</details>

## StormApp.saveAvatar

[frontend/src/storm/StormApp.tsx:1458](../../../../../frontend/src/storm/StormApp.tsx#L1458)

```typescript
async saveAvatar(action: "upload" | "delete") => Promise<void>
```

В теле вызывает `apiDeleteMyAvatar`, `apiUploadMyAvatar`, `clearAvatarPick`, `getApiErrorMessage`, `pushToast`, `setAvatarAction`, `setUser`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `action` | `"upload" \| "delete"` | `обязательный` | Тип события аудита. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDeleteMyAvatar`
- `apiUploadMyAvatar`
- `clearAvatarPick`
- `getApiErrorMessage`
- `pushToast`
- `setAvatarAction`
- `setUser`
- `t`

</details>

## StormApp.meAvatar

[frontend/src/storm/StormApp.tsx:1480](../../../../../frontend/src/storm/StormApp.tsx#L1480)

```typescript
meAvatar(size: number, fontPx: number, text: string, src: string | null = authUser?.avatar_url ?? null) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

Фото текущего пользователя; запасной вариант — первая буква логина.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `size` | `number` | `обязательный` | Число элементов страницы; верхняя граница задаётся маршрутом. |
| `fontPx` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `text` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `src` | `string \| null` | `authUser?.avatar_url ?? null` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

## StormApp.handleProjectError

[frontend/src/storm/StormApp.tsx:1484](../../../../../frontend/src/storm/StormApp.tsx#L1484)

```typescript
handleProjectError(e: unknown, fallback: string) => void
```

Any request that 403s for the open project flips the no-access screen on.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `unknown` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `fallback` | `string` | `обязательный` | Запасное значение при отсутствии основного. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `getApiErrorMessage`
- `getApiErrorStatus`
- `pushToast`
- `setStateRaw`

</details>

## StormApp.reloadProjects

[frontend/src/storm/StormApp.tsx:1493](../../../../../frontend/src/storm/StormApp.tsx#L1493)

```typescript
reloadProjects() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.reloadUsers

[frontend/src/storm/StormApp.tsx:1610](../../../../../frontend/src/storm/StormApp.tsx#L1610)

```typescript
reloadUsers() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.reloadHosts

[frontend/src/storm/StormApp.tsx:1668](../../../../../frontend/src/storm/StormApp.tsx#L1668)

```typescript
reloadHosts() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.reloadJsFiles

[frontend/src/storm/StormApp.tsx:1710](../../../../../frontend/src/storm/StormApp.tsx#L1710)

```typescript
reloadJsFiles() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.reloadJsFilesThrottled

[frontend/src/storm/StormApp.tsx:1712](../../../../../frontend/src/storm/StormApp.tsx#L1712)

```typescript
reloadJsFilesThrottled() => void
```

В теле вызывает `Date.now`, `reloadJsFiles`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Date.now`
- `reloadJsFiles`

</details>

## StormApp.hostFarmDoneToast

[frontend/src/storm/StormApp.tsx:1760](../../../../../frontend/src/storm/StormApp.tsx#L1760)

```typescript
hostFarmDoneToast(r: NonNullable<ApiHostFarmJob["result"]>) => void
```

В теле вызывает `pushToast`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `r` | `NonNullable<ApiHostFarmJob["result"]>` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `pushToast`
- `t`

</details>

## StormApp.ipFarmDoneToast

[frontend/src/storm/StormApp.tsx:1768](../../../../../frontend/src/storm/StormApp.tsx#L1768)

```typescript
ipFarmDoneToast(r: NonNullable<ApiIpFarmJob["result"]>) => void
```

В теле вызывает `pushToast`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `r` | `NonNullable<ApiIpFarmJob["result"]>` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `pushToast`
- `t`

</details>

## StormApp.update

[frontend/src/storm/StormApp.tsx:1779](../../../../../frontend/src/storm/StormApp.tsx#L1779)

```typescript
update(next) => void
```

В теле вызывает `hostFarmDoneToast`, `pushToast`, `reloadHosts`, `setStateRaw`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `next` | `HostFarmJob` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `hostFarmDoneToast`
- `pushToast`
- `reloadHosts`
- `setStateRaw`
- `t`

</details>

## StormApp.retry

[frontend/src/storm/StormApp.tsx:1785](../../../../../frontend/src/storm/StormApp.tsx#L1785)

```typescript
retry() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.error

[frontend/src/storm/StormApp.tsx:1786](../../../../../frontend/src/storm/StormApp.tsx#L1786)

```typescript
error(error) => void
```

В теле вызывает `getApiErrorMessage`, `pushToast`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `error` | `unknown` | `обязательный` | Перехваченное исключение/ответ ошибки. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `getApiErrorMessage`
- `pushToast`

</details>

## StormApp.update

[frontend/src/storm/StormApp.tsx:1791](../../../../../frontend/src/storm/StormApp.tsx#L1791)

```typescript
update(next) => void
```

В теле вызывает `ipFarmDoneToast`, `pushToast`, `reloadHosts`, `setStateRaw`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `next` | `IpFarmJob` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `ipFarmDoneToast`
- `pushToast`
- `reloadHosts`
- `setStateRaw`
- `t`

</details>

## StormApp.retry

[frontend/src/storm/StormApp.tsx:1797](../../../../../frontend/src/storm/StormApp.tsx#L1797)

```typescript
retry() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.error

[frontend/src/storm/StormApp.tsx:1798](../../../../../frontend/src/storm/StormApp.tsx#L1798)

```typescript
error(error) => void
```

В теле вызывает `getApiErrorMessage`, `pushToast`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `error` | `unknown` | `обязательный` | Перехваченное исключение/ответ ошибки. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `getApiErrorMessage`
- `pushToast`

</details>

## StormApp.update

[frontend/src/storm/StormApp.tsx:1803](../../../../../frontend/src/storm/StormApp.tsx#L1803)

```typescript
update(next) => void
```

В теле вызывает `isFarmJobInFlight`, `pushToast`, `reloadJsFiles`, `reloadJsFilesThrottled`, `setStateRaw`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `next` | `JsFarmJob` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `isFarmJobInFlight`
- `pushToast`
- `reloadJsFiles`
- `reloadJsFilesThrottled`
- `setStateRaw`
- `t`

</details>

## StormApp.retry

[frontend/src/storm/StormApp.tsx:1809](../../../../../frontend/src/storm/StormApp.tsx#L1809)

```typescript
retry() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.error

[frontend/src/storm/StormApp.tsx:1810](../../../../../frontend/src/storm/StormApp.tsx#L1810)

```typescript
error(error) => void
```

В теле вызывает `getApiErrorMessage`, `pushToast`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `error` | `unknown` | `обязательный` | Перехваченное исключение/ответ ошибки. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `getApiErrorMessage`
- `pushToast`

</details>

## StormApp.subdomainsOf

[frontend/src/storm/StormApp.tsx:1820](../../../../../frontend/src/storm/StormApp.tsx#L1820)

```typescript
subdomainsOf(host: Host) => Host[]
```

В теле вызывает `hostIndex.descendants.get`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `host` | `Host` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Host[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `hostIndex.descendants.get`

</details>

## StormApp.reloadMembers

[frontend/src/storm/StormApp.tsx:1824](../../../../../frontend/src/storm/StormApp.tsx#L1824)

```typescript
reloadMembers() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.reloadVulns

[frontend/src/storm/StormApp.tsx:1854](../../../../../frontend/src/storm/StormApp.tsx#L1854)

```typescript
reloadVulns() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.reloadNotes

[frontend/src/storm/StormApp.tsx:1891](../../../../../frontend/src/storm/StormApp.tsx#L1891)

```typescript
reloadNotes() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.reloadCreds

[frontend/src/storm/StormApp.tsx:1917](../../../../../frontend/src/storm/StormApp.tsx#L1917)

```typescript
reloadCreds() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.canExportFinding

[frontend/src/storm/StormApp.tsx:1961](../../../../../frontend/src/storm/StormApp.tsx#L1961)

```typescript
canExportFinding(severity?: Severity) => boolean
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `severity` | `Severity` | `undefined (optional)` | Критичность находки (Enum Severity). |

Возвращает: `boolean`.

## StormApp.findingExportHint

[frontend/src/storm/StormApp.tsx:1962](../../../../../frontend/src/storm/StormApp.tsx#L1962)

```typescript
findingExportHint(severity?: Severity) => string
```

В теле вызывает `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `severity` | `Severity` | `undefined (optional)` | Критичность находки (Enum Severity). |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `t`

</details>

## StormApp.canDeleteProjectRow

[frontend/src/storm/StormApp.tsx:1994](../../../../../frontend/src/storm/StormApp.tsx#L1994)

```typescript
canDeleteProjectRow(row: ApiProjectRow) => boolean
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `row` | `ApiProjectRow` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `boolean`.

## StormApp.selProjects

[frontend/src/storm/StormApp.tsx:2000](../../../../../frontend/src/storm/StormApp.tsx#L2000)

```typescript
selProjects() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openProject

[frontend/src/storm/StormApp.tsx:2012](../../../../../frontend/src/storm/StormApp.tsx#L2012)

```typescript
openProject(id: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openProfile

[frontend/src/storm/StormApp.tsx:2014](../../../../../frontend/src/storm/StormApp.tsx#L2014)

```typescript
openProfile() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.selWSMembers

[frontend/src/storm/StormApp.tsx:2015](../../../../../frontend/src/storm/StormApp.tsx#L2015)

```typescript
selWSMembers() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.reloadActivity

[frontend/src/storm/StormApp.tsx:2018](../../../../../frontend/src/storm/StormApp.tsx#L2018)

```typescript
reloadActivity() => void
```

В теле вызывает `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setStateRaw`

</details>

## StormApp.loadActivity

[frontend/src/storm/StormApp.tsx:2019](../../../../../frontend/src/storm/StormApp.tsx#L2019)

```typescript
loadActivity(pid: number) => void
```

В теле вызывает `(async () => { try { const items = await apiGetProjectActivity(pid, 50); setStateRaw((s) => ({ ...s, activity: items, activityLoading: false })); } catch (e) { if (getApiErrorStatus(e) === 403 || getApiErrorStatus(e) === 404) { setStateRaw((s) => ({ ...s, activity: [], activityLoading: false, accessDenied: true })); return; } setStateRaw((s) => ({ ...s, activity: [], activityError: getApiErrorMessage(e, "Couldn't load activity"), activityLoading: false })); } })`, `setStateRaw`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `pid` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(async () => { try { const items = await apiGetProjectActivity(pid, 50); setStateRaw((s) => ({ ...s, activity: items, activityLoading: false })); } catch (e) { if (getApiErrorStatus(e) === 403 || getApiErrorStatus(e) === 404) { setStateRaw((s) => ({ ...s, activity: [], activityLoading: false, accessDenied: true })); return; } setStateRaw((s) => ({ ...s, activity: [], activityError: getApiErrorMessage(e, "Couldn't load activity"), activityLoading: false })); } })`
- `setStateRaw`

</details>

## StormApp.setSection

[frontend/src/storm/StormApp.tsx:2040](../../../../../frontend/src/storm/StormApp.tsx#L2040)

```typescript
setSection(s: SectionId) => void
```

A section tab always lands on that section's list, never on a card left open in it.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `s` | `SectionId` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.selRecon

[frontend/src/storm/StormApp.tsx:2042](../../../../../frontend/src/storm/StormApp.tsx#L2042)

```typescript
selRecon(v: ReconView) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `ReconView` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.loadTasks

[frontend/src/storm/StormApp.tsx:2101](../../../../../frontend/src/storm/StormApp.tsx#L2101)

```typescript
loadTasks(append = false, refresh = false) => void
```

В теле вызывает `(async () => { try { const res = await apiGetTasks({ page_number: page, category: state.tasksTab, sort: state.tasksSort, ...(state.tasksQuery.trim() ? { query: state.tasksQuery.trim() } : {}), ...(refresh ? { refresh: true } : {}) }); if (request !== tasksListRequest.current) return; setStateRaw((s) => ({ ...s, tasksRows: append ? [...new Map([...(s.tasksRows ?? []), ...res.items].map((task) => [task.key, task])).values()] : res.items, tasksNextPage: res.next_page_token, tasksTotal: res.total ?? null, tasksActiveTotal: res.active_total ?? null, tasksClosedTotal: res.closed_total ?? null, tasksLoading: false, tasksRefreshing: false })); } catch (e) { if (request !== tasksListRequest.current) return; const message = getApiErrorMessage(e, "Couldn't load tasks from Task Tracker"); if (append || hadRows) { setState({ tasksLoading: false, tasksRefreshing: false }); pushToast(message, "error"); } else setStateRaw((s) => ({ ...s, tasksRows: [], tasksNextPage: null, tasksTotal: null, tasksLoading: false, tasksRefreshing: false, tasksError: message })); } })`, `Number`, `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `append` | `boolean` | `false` | Определяется именем/типом и контрактом вызывающего кода. |
| `refresh` | `boolean` | `false` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(async () => { try { const res = await apiGetTasks({ page_number: page, category: state.tasksTab, sort: state.tasksSort, ...(state.tasksQuery.trim() ? { query: state.tasksQuery.trim() } : {}), ...(refresh ? { refresh: true } : {}) }); if (request !== tasksListRequest.current) return; setStateRaw((s) => ({ ...s, tasksRows: append ? [...new Map([...(s.tasksRows ?? []), ...res.items].map((task) => [task.key, task])).values()] : res.items, tasksNextPage: res.next_page_token, tasksTotal: res.total ?? null, tasksActiveTotal: res.active_total ?? null, tasksClosedTotal: res.closed_total ?? null, tasksLoading: false, tasksRefreshing: false })); } catch (e) { if (request !== tasksListRequest.current) return; const message = getApiErrorMessage(e, "Couldn't load tasks from Task Tracker"); if (append || hadRows) { setState({ tasksLoading: false, tasksRefreshing: false }); pushToast(message, "error"); } else setStateRaw((s) => ({ ...s, tasksRows: [], tasksNextPage: null, tasksTotal: null, tasksLoading: false, tasksRefreshing: false, tasksError: message })); } })`
- `Number`
- `setState`

</details>

## StormApp.reloadTasks

[frontend/src/storm/StormApp.tsx:2128](../../../../../frontend/src/storm/StormApp.tsx#L2128)

```typescript
reloadTasks() => void
```

В теле вызывает `loadTasks`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `loadTasks`

</details>

## StormApp.onKeyDown

[frontend/src/storm/StormApp.tsx:2206](../../../../../frontend/src/storm/StormApp.tsx#L2206)

```typescript
onKeyDown(e: KeyboardEvent) => void
```

В теле вызывает `Array.from`, `document.querySelectorAll`, `open .reduce`, `open .reduce((top, el) => (parseInt(getComputedStyle(el).zIndex) || 0) >= (parseInt(getComputedStyle(top).zIndex) || 0) ? el : top ) .click`, `setStateRaw`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `KeyboardEvent` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Array.from`
- `document.querySelectorAll`
- `open .reduce`
- `open .reduce((top, el) => (parseInt(getComputedStyle(el).zIndex) || 0) >= (parseInt(getComputedStyle(top).zIndex) || 0) ? el : top ) .click`
- `setStateRaw`

</details>

## StormApp.datesInvalid

[frontend/src/storm/StormApp.tsx:2227](../../../../../frontend/src/storm/StormApp.tsx#L2227)

```typescript
datesInvalid(startISO: string, endISO: string) => boolean
```

The backend rejects this too (422) — checked here so the form says so before submitting.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `startISO` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `endISO` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `boolean`.

## StormApp.emptyProjectDraft

[frontend/src/storm/StormApp.tsx:2230](../../../../../frontend/src/storm/StormApp.tsx#L2230)

```typescript
emptyProjectDraft() => { newName: string; newStart: string; newEnd: string; newNameError: boolean; newAppsec: AppSecFieldsValue; }
```

В теле вызывает `emptyAppsecFields`.

Возвращает: `{ newName: string; newStart: string; newEnd: string; newNameError: boolean; newAppsec: AppSecFieldsValue; }`.

<details>
<summary>Прямые вызовы в теле</summary>

- `emptyAppsecFields`

</details>

## StormApp.openNewProject

[frontend/src/storm/StormApp.tsx:2231](../../../../../frontend/src/storm/StormApp.tsx#L2231)

```typescript
openNewProject() => void
```

В теле вызывает `emptyProjectDraft`, `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `emptyProjectDraft`
- `setState`

</details>

## StormApp.closeNewProject

[frontend/src/storm/StormApp.tsx:2236](../../../../../frontend/src/storm/StormApp.tsx#L2236)

```typescript
closeNewProject() => void
```

В теле вызывает `emptyProjectDraft`, `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `emptyProjectDraft`
- `setState`

</details>

## StormApp.createProject

[frontend/src/storm/StormApp.tsx:2241](../../../../../frontend/src/storm/StormApp.tsx#L2241)

```typescript
async createProject() => Promise<void>
```

В теле вызывает `apiCreateProject`, `datesInvalid`, `emptyProjectDraft`, `getApiErrorMessage`, `pushToast`, `reloadProjects`, `setState`, `state.newName.trim`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiCreateProject`
- `datesInvalid`
- `emptyProjectDraft`
- `getApiErrorMessage`
- `pushToast`
- `reloadProjects`
- `setState`
- `state.newName.trim`
- `t`

</details>

## StormApp.openProjEdit

[frontend/src/storm/StormApp.tsx:2275](../../../../../frontend/src/storm/StormApp.tsx#L2275)

```typescript
openProjEdit(row: ApiProjectRow) => void
```

Открывает редактор с данными выбранного проекта, включая прежний формат полей APPSEC.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `row` | `ApiProjectRow` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeProjEdit

[frontend/src/storm/StormApp.tsx:2286](../../../../../frontend/src/storm/StormApp.tsx#L2286)

```typescript
closeProjEdit() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.saveProjEdit

[frontend/src/storm/StormApp.tsx:2287](../../../../../frontend/src/storm/StormApp.tsx#L2287)

```typescript
async saveProjEdit() => Promise<void>
```

В теле вызывает `Object.keys`, `apiUpdateProject`, `datesInvalid`, `getApiErrorMessage`, `pushToast`, `reloadProjects`, `setState`, `state.projEditName.trim`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Object.keys`
- `apiUpdateProject`
- `datesInvalid`
- `getApiErrorMessage`
- `pushToast`
- `reloadProjects`
- `setState`
- `state.projEditName.trim`
- `t`

</details>

## StormApp.askDeleteProject

[frontend/src/storm/StormApp.tsx:2311](../../../../../frontend/src/storm/StormApp.tsx#L2311)

```typescript
askDeleteProject(row: ApiProjectRow) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `row` | `ApiProjectRow` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openExportModal

[frontend/src/storm/StormApp.tsx:2317](../../../../../frontend/src/storm/StormApp.tsx#L2317)

```typescript
openExportModal() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeExportModal

[frontend/src/storm/StormApp.tsx:2318](../../../../../frontend/src/storm/StormApp.tsx#L2318)

```typescript
closeExportModal() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.downloadText

[frontend/src/storm/StormApp.tsx:2324](../../../../../frontend/src/storm/StormApp.tsx#L2324)

```typescript
downloadText(text: string, filename: string, mime = "text/plain") => void
```

В теле вызывает `URL.createObjectURL`, `URL.revokeObjectURL`, `a.click`, `a.remove`, `document.body.appendChild`, `document.createElement`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `text` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `filename` | `string` | `обязательный` | Имя файла. |
| `mime` | `string` | `"text/plain"` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `URL.createObjectURL`
- `URL.revokeObjectURL`
- `a.click`
- `a.remove`
- `document.body.appendChild`
- `document.createElement`

</details>

## StormApp.slug

[frontend/src/storm/StormApp.tsx:2335](../../../../../frontend/src/storm/StormApp.tsx#L2335)

```typescript
slug(s: string) => string
```

В теле вызывает `(s.replace(/[^\w.-]+/g, "_").replace(/^_+|_+$/g, "") || "export").slice`, `s.replace`, `s.replace(/[^\w.-]+/g, "_").replace`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `s` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(s.replace(/[^\w.-]+/g, "_").replace(/^_+|_+$/g, "") || "export").slice`
- `s.replace`
- `s.replace(/[^\w.-]+/g, "_").replace`

</details>

## StormApp.exportTextLines

[frontend/src/storm/StormApp.tsx:2338](../../../../../frontend/src/storm/StormApp.tsx#L2338)

```typescript
exportTextLines(text: string) => string[]
```

Non-empty, trimmed lines of the editable pane — what actually gets written.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `text` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `text.split`
- `text.split(/\r?\n/).map`
- `text.split(/\r?\n/).map((l) => l.trim()).filter`

</details>

## StormApp.exportLinesFor

[frontend/src/storm/StormApp.tsx:2344](../../../../../frontend/src/storm/StormApp.tsx#L2344)

```typescript
exportLinesFor(scope: ExportScope) => string[]
```

В теле вызывает `endpointGroups.flatMap`, `f.secrets.map`, `hostsList.forEach`, `ipsRows.flatMap`, `jsFiles.filter`, `line.trim`, `out.push`, `rows.flatMap`; полный список ниже.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `scope` | `ExportScope` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `endpointGroups.flatMap`
- `f.secrets.map`
- `hostsList.forEach`
- `ipsRows.flatMap`
- `jsFiles.filter`
- `line.trim`
- `out.push`
- `rows.flatMap`
- `uniq.add`
- `uniq.has`

</details>

## StormApp.exportLinesFor.add

[frontend/src/storm/StormApp.tsx:2378](../../../../../frontend/src/storm/StormApp.tsx#L2378)

```typescript
add(x: Host) => void
```

В теле вызывает `rows.push`, `seen.add`, `seen.has`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `x` | `Host` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `rows.push`
- `seen.add`
- `seen.has`

</details>

## StormApp.endpointLinesToOpenApi

[frontend/src/storm/StormApp.tsx:2393](../../../../../frontend/src/storm/StormApp.tsx#L2393)

```typescript
endpointLinesToOpenApi(lines: string[]) => string
```

Rebuilds the OpenAPI doc from the edited lines, so edits reach the JSON too.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `lines` | `string[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `JSON.stringify`
- `lines.forEach`

</details>

## StormApp.doReconExport

[frontend/src/storm/StormApp.tsx:2423](../../../../../frontend/src/storm/StormApp.tsx#L2423)

```typescript
doReconExport() => void
```

В теле вызывает `closeReconExport`, `downloadText`, `endpointLinesToOpenApi`, `exportTextLines`, `lines.join`, `slug`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `closeReconExport`
- `downloadText`
- `endpointLinesToOpenApi`
- `exportTextLines`
- `lines.join`
- `slug`

</details>

## StormApp.openReconExport

[frontend/src/storm/StormApp.tsx:2440](../../../../../frontend/src/storm/StormApp.tsx#L2440)

```typescript
openReconExport(scope: ExportScope) => void
```

В теле вызывает `exportLinesFor`, `exportLinesFor(scope).join`, `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `scope` | `ExportScope` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `exportLinesFor`
- `exportLinesFor(scope).join`
- `setState`

</details>

## StormApp.closeReconExport

[frontend/src/storm/StormApp.tsx:2442](../../../../../frontend/src/storm/StormApp.tsx#L2442)

```typescript
closeReconExport() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.doExport

[frontend/src/storm/StormApp.tsx:2443](../../../../../frontend/src/storm/StormApp.tsx#L2443)

```typescript
async doExport() => Promise<void>
```

В теле вызывает `URL.createObjectURL`, `URL.revokeObjectURL`, `a.click`, `a.remove`, `apiDownloadAcceptanceReport`, `apiDownloadCertificationReport`, `document.body.appendChild`, `document.createElement`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `URL.createObjectURL`
- `URL.revokeObjectURL`
- `a.click`
- `a.remove`
- `apiDownloadAcceptanceReport`
- `apiDownloadCertificationReport`
- `document.body.appendChild`
- `document.createElement`
- `getApiErrorMessage`
- `pushToast`
- `setState`

</details>

## StormApp.checkProjectForSts

[frontend/src/storm/StormApp.tsx:2470](../../../../../frontend/src/storm/StormApp.tsx#L2470)

```typescript
async checkProjectForSts(projectId: number) => Promise<boolean>
```

Перечитывает метаданные проекта перед STS-экспортом.
При отсутствии тикета, исполнителя или версий показывает список полей
и возвращает false до обращения к интеграции.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `projectId` | `number` | `обязательный` | ID проекта в API. |

Возвращает: `Promise<boolean>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiGetProject`
- `getApiErrorMessage`
- `missing.map`
- `missing.map((field) => t(field)).join`
- `missingStsProjectFields`
- `pushToast`
- `t`

</details>

## StormApp.openTaskTrackerExport

[frontend/src/storm/StormApp.tsx:2487](../../../../../frontend/src/storm/StormApp.tsx#L2487)

```typescript
async openTaskTrackerExport(vulnId: number) => Promise<void>
```

В теле вызывает `apiGetVulnerabilityTaskTrackerLink`, `apiGetVulnerabilityTaskTrackerLink(pid, vulnId) .catch`, `apiGetVulnerabilityTaskTrackerLink(pid, vulnId) .catch(() => null) .then`, `checkProjectForSts`, `d.vulns.find`, `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `vulnId` | `number` | `обязательный` | ID уязвимости в API. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiGetVulnerabilityTaskTrackerLink`
- `apiGetVulnerabilityTaskTrackerLink(pid, vulnId) .catch`
- `apiGetVulnerabilityTaskTrackerLink(pid, vulnId) .catch(() => null) .then`
- `checkProjectForSts`
- `d.vulns.find`
- `setState`

</details>

## StormApp.closeTaskTrackerExport

[frontend/src/storm/StormApp.tsx:2505](../../../../../frontend/src/storm/StormApp.tsx#L2505)

```typescript
closeTaskTrackerExport() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.doTaskTrackerExport

[frontend/src/storm/StormApp.tsx:2506](../../../../../frontend/src/storm/StormApp.tsx#L2506)

```typescript
async doTaskTrackerExport() => Promise<void>
```

В теле вызывает `apiExportVulnerabilityToTaskTracker`, `getApiErrorMessage`, `pushToast`, `reloadVulns`, `setState`, `t`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiExportVulnerabilityToTaskTracker`
- `getApiErrorMessage`
- `pushToast`
- `reloadVulns`
- `setState`
- `t`

</details>

## StormApp.openBulkTaskTracker

[frontend/src/storm/StormApp.tsx:2524](../../../../../frontend/src/storm/StormApp.tsx#L2524)

```typescript
async openBulkTaskTracker() => Promise<void>
```

В теле вызывает `checkProjectForSts`, `setState`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `checkProjectForSts`
- `setState`

</details>

## StormApp.closeBulkTaskTracker

[frontend/src/storm/StormApp.tsx:2540](../../../../../frontend/src/storm/StormApp.tsx#L2540)

```typescript
closeBulkTaskTracker() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.doBulkTaskTrackerExport

[frontend/src/storm/StormApp.tsx:2543](../../../../../frontend/src/storm/StormApp.tsx#L2543)

```typescript
async doBulkTaskTrackerExport() => Promise<void>
```

В теле вызывает `apiExportVulnerabilityToTaskTracker`, `apiGetVulnerabilityTaskTrackerLink`, `apiGetVulnerabilityTaskTrackerLink(pid, id).catch`, `checkProjectForSts`, `pushToast`, `reloadVulns`, `rememberProjectUrl`, `setState`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiExportVulnerabilityToTaskTracker`
- `apiGetVulnerabilityTaskTrackerLink`
- `apiGetVulnerabilityTaskTrackerLink(pid, id).catch`
- `checkProjectForSts`
- `pushToast`
- `reloadVulns`
- `rememberProjectUrl`
- `setState`
- `t`
- `vulns.filter`
- `vulns.filter((finding) => finding.sev !== "unrealized").map`

</details>

## StormApp.doBulkTaskTrackerExport.rememberProjectUrl

[frontend/src/storm/StormApp.tsx:2554](../../../../../frontend/src/storm/StormApp.tsx#L2554)

```typescript
rememberProjectUrl(issueUrl?: string) => void
```

В теле вызывает `issueUrl.match`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `issueUrl` | `string` | `undefined (optional)` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `issueUrl.match`

</details>

## StormApp.toggleHost

[frontend/src/storm/StormApp.tsx:2582](../../../../../frontend/src/storm/StormApp.tsx#L2582)

```typescript
toggleHost(id: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openHostDetail

[frontend/src/storm/StormApp.tsx:2584](../../../../../frontend/src/storm/StormApp.tsx#L2584)

```typescript
openHostDetail(id: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeHostDetail

[frontend/src/storm/StormApp.tsx:2585](../../../../../frontend/src/storm/StormApp.tsx#L2585)

```typescript
closeHostDetail() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openIpDetail

[frontend/src/storm/StormApp.tsx:2586](../../../../../frontend/src/storm/StormApp.tsx#L2586)

```typescript
openIpDetail(ip: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `ip` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeIpDetail

[frontend/src/storm/StormApp.tsx:2587](../../../../../frontend/src/storm/StormApp.tsx#L2587)

```typescript
closeIpDetail() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.toggleReconMenu

[frontend/src/storm/StormApp.tsx:2588](../../../../../frontend/src/storm/StormApp.tsx#L2588)

```typescript
toggleReconMenu() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.toggleEpGroup

[frontend/src/storm/StormApp.tsx:2590](../../../../../frontend/src/storm/StormApp.tsx#L2590)

```typescript
toggleEpGroup(host: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `host` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.toggleJsGroup

[frontend/src/storm/StormApp.tsx:2595](../../../../../frontend/src/storm/StormApp.tsx#L2595)

```typescript
toggleJsGroup(host: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `host` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.deleteJsHost

[frontend/src/storm/StormApp.tsx:2600](../../../../../frontend/src/storm/StormApp.tsx#L2600)

```typescript
deleteJsHost(hostId: number | undefined, label: string) => void
```

Deletes every JS finding of one host, after confirmation.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `hostId` | `number \| undefined` | `обязательный` | ID хоста в API. |
| `label` | `string` | `обязательный` | Текст подписи/сообщения проверки. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setPendingDelete`
- `setState`
- `t`

</details>

## StormApp.submitJsScan

[frontend/src/storm/StormApp.tsx:2617](../../../../../frontend/src/storm/StormApp.tsx#L2617)

```typescript
async submitJsScan() => Promise<void>
```

В теле вызывает ``${t("Scanning")} ${job.targets_total ?? ""} ${t("domains…")}`.replace`, `apiStartJsScan`, `domains.join`, `getApiErrorMessage`, `pushToast`, `setState`, `state.jsScanText.split`, `state.jsScanText.split(/\r?\n/).map`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- ``${t("Scanning")} ${job.targets_total ?? ""} ${t("domains…")}`.replace`
- `apiStartJsScan`
- `domains.join`
- `getApiErrorMessage`
- `pushToast`
- `setState`
- `state.jsScanText.split`
- `state.jsScanText.split(/\r?\n/).map`
- `state.jsScanText.split(/\r?\n/).map((l) => l.trim()).filter`
- `t`

</details>

## StormApp.downloadJsArchive

[frontend/src/storm/StormApp.tsx:2636](../../../../../frontend/src/storm/StormApp.tsx#L2636)

```typescript
async downloadJsArchive(hostId: number | undefined, label: string) => Promise<void>
```

В теле вызывает `(label || "project").replace`, `URL.createObjectURL`, `URL.revokeObjectURL`, `a.click`, `a.remove`, `apiDownloadJsArchive`, `document.body.appendChild`, `document.createElement`; полный список ниже.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `hostId` | `number \| undefined` | `обязательный` | ID хоста в API. |
| `label` | `string` | `обязательный` | Текст подписи/сообщения проверки. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(label || "project").replace`
- `URL.createObjectURL`
- `URL.revokeObjectURL`
- `a.click`
- `a.remove`
- `apiDownloadJsArchive`
- `document.body.appendChild`
- `document.createElement`
- `getApiErrorMessage`
- `pushToast`
- `t`

</details>

## StormApp.formatEndpointRequest

[frontend/src/storm/StormApp.tsx:2658](../../../../../frontend/src/storm/StormApp.tsx#L2658)

```typescript
formatEndpointRequest(endpoint: ApiEndpoint, host: string) => string
```

В теле вызывает `(endpoint.request_headers ?? []).filter`, `(endpoint.request_headers ?? []).filter((header) => !["host", "content-type"].includes(header.name.toLowerCase())).map`, `[`${endpoint.method ?? "GET"} ${target} HTTP/1.1`, `Host: ${urlHostname(host)}`, ...headers, "", endpoint.request_body ?? ""].join`, `[`${endpoint.method ?? "GET"} ${target} HTTP/1.1`, `Host: ${urlHostname(host)}`, ...headers, "", endpoint.request_body ?? ""].join("\n").trimEnd`, `headers.unshift`, `params.append`, `params.toString`, `urlHostname`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `endpoint` | `ApiEndpoint` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `host` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(endpoint.request_headers ?? []).filter`
- `(endpoint.request_headers ?? []).filter((header) => !["host", "content-type"].includes(header.name.toLowerCase())).map`
- `[`${endpoint.method ?? "GET"} ${target} HTTP/1.1`, `Host: ${urlHostname(host)}`, ...headers, "", endpoint.request_body ?? ""].join`
- `[`${endpoint.method ?? "GET"} ${target} HTTP/1.1`, `Host: ${urlHostname(host)}`, ...headers, "", endpoint.request_body ?? ""].join("\n").trimEnd`
- `headers.unshift`
- `params.append`
- `params.toString`
- `urlHostname`

</details>

## StormApp.openEndpoint

[frontend/src/storm/StormApp.tsx:2667](../../../../../frontend/src/storm/StormApp.tsx#L2667)

```typescript
openEndpoint(ep: { method: Method; path: string; host: string; hostId: number; endpointId: number }, projectId = state.openProjectId) => void
```

В теле вызывает `(async () => { try { const list = await apiGetEndpoints(pid, ep.hostId); const stored = list.find((entry) => entry.id === ep.endpointId); const request = stored ? formatEndpointRequest(stored, ep.host) : raw; if (version === endpointRequestVersion.current) setState({ epRequest: request, epRequestOriginal: request }); } catch (error) { if (version === endpointRequestVersion.current) pushToast(getApiErrorMessage(error, t("Couldn't load endpoint request")), "error"); } finally { if (version === endpointRequestVersion.current) setState({ epLoading: false }); } })`, `setState`, `urlHostname`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `ep` | `{ method: Method; path: string; host: string; hostId: number; endpointId: number }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `projectId` | `number \| null` | `state.openProjectId` | ID проекта в API. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(async () => { try { const list = await apiGetEndpoints(pid, ep.hostId); const stored = list.find((entry) => entry.id === ep.endpointId); const request = stored ? formatEndpointRequest(stored, ep.host) : raw; if (version === endpointRequestVersion.current) setState({ epRequest: request, epRequestOriginal: request }); } catch (error) { if (version === endpointRequestVersion.current) pushToast(getApiErrorMessage(error, t("Couldn't load endpoint request")), "error"); } finally { if (version === endpointRequestVersion.current) setState({ epLoading: false }); } })`
- `setState`
- `urlHostname`

</details>

## StormApp.closeEndpoint

[frontend/src/storm/StormApp.tsx:2686](../../../../../frontend/src/storm/StormApp.tsx#L2686)

```typescript
closeEndpoint() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.saveEndpointRequest

[frontend/src/storm/StormApp.tsx:2691](../../../../../frontend/src/storm/StormApp.tsx#L2691)

```typescript
async saveEndpointRequest() => Promise<void>
```

Сохраняет изменённый HTTP-запрос; API извлекает из него метод и путь.
После успеха обновляет список и исходное значение редактора. При ошибке
введённый запрос остаётся доступен для исправления.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiUpdateEndpoint`
- `formatEndpointRequest`
- `getApiErrorMessage`
- `pushToast`
- `reloadHosts`
- `setState`
- `state.epRequest.trim`
- `t`
- `toStormMethod`

</details>

## StormApp.copyText

[frontend/src/storm/StormApp.tsx:2710](../../../../../frontend/src/storm/StormApp.tsx#L2710)

```typescript
async copyText(text: string, what: string) => Promise<void>
```

В теле вызывает `navigator.clipboard.writeText`, `pushToast`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `text` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `what` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

Явные throw в теле:

```typescript
new Error("Clipboard unavailable")
```

<details>
<summary>Прямые вызовы в теле</summary>

- `navigator.clipboard.writeText`
- `pushToast`
- `t`

</details>

## StormApp.copyEndpointCurl

[frontend/src/storm/StormApp.tsx:2717](../../../../../frontend/src/storm/StormApp.tsx#L2717)

```typescript
copyEndpointCurl() => void
```

В теле вызывает `/^(\S+)\s+(\S+)\s+HTTP\/\S+$/.exec`, `/^https?:\/\//i.test`, `body.join`, `copyText`, `head.split`, `headers.filter`, `headers.filter((header) => !/^host\s*:/i.test(header)).map`, `headers.find`; полный список ниже.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `/^(\S+)\s+(\S+)\s+HTTP\/\S+$/.exec`
- `/^https?:\/\//i.test`
- `body.join`
- `copyText`
- `head.split`
- `headers.filter`
- `headers.filter((header) => !/^host\s*:/i.test(header)).map`
- `headers.find`
- `headers.find((header) => /^host\s*:/i.test(header))?.replace`
- `parts.join`
- `parts.push`
- `pushToast`
- `quote`
- `state.epRequest.replace`
- `state.epRequest.replace(/\r\n/g, "\n").split`
- `t`

</details>

## StormApp.copyEndpointCurl.quote

[frontend/src/storm/StormApp.tsx:2723](../../../../../frontend/src/storm/StormApp.tsx#L2723)

```typescript
quote(value: string) => string
```

В теле вызывает `value.replace`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `value` | `string` | `обязательный` | Входное значение преобразования/проверки. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `value.replace`

</details>

## StormApp.toggleCredReveal

[frontend/src/storm/StormApp.tsx:2733](../../../../../frontend/src/storm/StormApp.tsx#L2733)

```typescript
toggleCredReveal(id: number) => void
```

Toggle whether one credential's secret is shown in clear text.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.copyCurl

[frontend/src/storm/StormApp.tsx:2737](../../../../../frontend/src/storm/StormApp.tsx#L2737)

```typescript
copyCurl(ep: { method: Method; path: string; host: string }) => void
```

В теле вызывает `navigator.clipboard?.writeText`, `pushToast`, `t`, `urlHostname`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `ep` | `{ method: Method; path: string; host: string }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `navigator.clipboard?.writeText`
- `pushToast`
- `t`
- `urlHostname`

</details>

## StormApp.deleteEndpoint

[frontend/src/storm/StormApp.tsx:2745](../../../../../frontend/src/storm/StormApp.tsx#L2745)

```typescript
async deleteEndpoint(hostId: number, endpointId: number) => Promise<void>
```

В теле вызывает `apiDeleteEndpoint`, `getApiErrorMessage`, `pushToast`, `reloadHosts`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `hostId` | `number` | `обязательный` | ID хоста в API. |
| `endpointId` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDeleteEndpoint`
- `getApiErrorMessage`
- `pushToast`
- `reloadHosts`
- `t`

</details>

## StormApp.updateForm

[frontend/src/storm/StormApp.tsx:2758](../../../../../frontend/src/storm/StormApp.tsx#L2758)

```typescript
updateForm(k: string, v: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `k` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.setTagDraft

[frontend/src/storm/StormApp.tsx:2759](../../../../../frontend/src/storm/StormApp.tsx#L2759)

```typescript
setTagDraft(k: string, v: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `k` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.addEditorTag

[frontend/src/storm/StormApp.tsx:2760](../../../../../frontend/src/storm/StormApp.tsx#L2760)

```typescript
addEditorTag(k: string, val: string) => void
```

В теле вызывает `setState`, `val.trim`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `k` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `val` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`
- `val.trim`

</details>

## StormApp.removeEditorTag

[frontend/src/storm/StormApp.tsx:2769](../../../../../frontend/src/storm/StormApp.tsx#L2769)

```typescript
removeEditorTag(k: string, idx: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `k` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `idx` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openEditor

[frontend/src/storm/StormApp.tsx:2775](../../../../../frontend/src/storm/StormApp.tsx#L2775)

```typescript
openEditor(type: EditorType, mode: "add" | "edit", index: number, endpointGroup = false) => void
```

В теле вызывает `String`, `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `type` | `EditorType` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `mode` | `"add" \| "edit"` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `index` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `endpointGroup` | `boolean` | `false` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `String`
- `setState`

</details>

## StormApp.closeEditor

[frontend/src/storm/StormApp.tsx:2809](../../../../../frontend/src/storm/StormApp.tsx#L2809)

```typescript
closeEditor() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.normalizeHostToken

[frontend/src/storm/StormApp.tsx:2817](../../../../../frontend/src/storm/StormApp.tsx#L2817)

```typescript
normalizeHostToken(token: string) => string | null
```

В теле вызывает `/^[a-zA-Z][a-zA-Z0-9+.-]*:\/\//.test`, `/^https:/i.test`, `/^https?:\/\//i.test`, `Number`, `String`, `authority.match`, `parseAssetAddress`, `token.replace`; полный список ниже.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `token` | `string` | `обязательный` | Токен операции; формат определяется вызывающим методом. |

Возвращает: `string \| null`.

<details>
<summary>Прямые вызовы в теле</summary>

- `/^[a-zA-Z][a-zA-Z0-9+.-]*:\/\//.test`
- `/^https:/i.test`
- `/^https?:\/\//i.test`
- `Number`
- `String`
- `authority.match`
- `parseAssetAddress`
- `token.replace`
- `token.replace(/^https?:\/\//i, "").split`

</details>

## StormApp.normalizeHostList

[frontend/src/storm/StormApp.tsx:2830](../../../../../frontend/src/storm/StormApp.tsx#L2830)

```typescript
normalizeHostList(raw: string) => string
```

Raw paste → deduped, normalized host list (the "will be imported" preview).

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `raw` | `string` | `обязательный` | Исходное значение до нормализации/разбора. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `l.split`
- `l.startsWith`
- `line.trim`
- `normalizeHostToken`
- `out.join`
- `out.push`
- `raw.split`
- `seen.add`
- `seen.has`
- `tok.trim`

</details>

## StormApp.openHostImport

[frontend/src/storm/StormApp.tsx:2848](../../../../../frontend/src/storm/StormApp.tsx#L2848)

```typescript
openHostImport() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeHostImport

[frontend/src/storm/StormApp.tsx:2849](../../../../../frontend/src/storm/StormApp.tsx#L2849)

```typescript
closeHostImport() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openIpImport

[frontend/src/storm/StormApp.tsx:2850](../../../../../frontend/src/storm/StormApp.tsx#L2850)

```typescript
openIpImport() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeIpImport

[frontend/src/storm/StormApp.tsx:2851](../../../../../frontend/src/storm/StormApp.tsx#L2851)

```typescript
closeIpImport() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.submitAssetImport

[frontend/src/storm/StormApp.tsx:2852](../../../../../frontend/src/storm/StormApp.tsx#L2852)

```typescript
async submitAssetImport(page: "hosts" | "ips") => Promise<void>
```

В теле вызывает `(isIpHostname(url.hostname) ? addresses : domains).push`, `addresses.join`, `apiStartHostFarm`, `apiStartIpFarm`, `closeHostImport`, `closeIpImport`, `domains.join`, `failed.join`; полный список ниже.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `page` | `"hosts" \| "ips"` | `обязательный` | Номер страницы, начиная с 1. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(isIpHostname(url.hostname) ? addresses : domains).push`
- `addresses.join`
- `apiStartHostFarm`
- `apiStartIpFarm`
- `closeHostImport`
- `closeIpImport`
- `domains.join`
- `failed.join`
- `failed.push`
- `getApiErrorMessage`
- `hostFarmDoneToast`
- `invalid.push`
- `ipFarmDoneToast`
- `isFarmJobInFlight`
- `isIpHostname`
- `parseAssetAddress`
- `preview.split`
- `preview.split(/\r?\n/).map`
- `preview.split(/\r?\n/).map((v) => v.trim()).filter`
- `preview.trim`
- `pushToast`
- `reloadHosts`
- `setState`
- `t`

</details>

## StormApp.parseEpLine

[frontend/src/storm/StormApp.tsx:2898](../../../../../frontend/src/storm/StormApp.tsx#L2898)

```typescript
parseEpLine(line: string) => { host: string; method: string; path: string; url: string } | null
```

В теле вызывает `/^[a-z][a-z0-9+.-]*:\/\//i.test`, `EP_METHODS.has`, `["http:", "https:"].includes`, `l.split`, `l.startsWith`, `line.trim`, `parts.slice`, `parts.slice(1).join`; полный список ниже.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `line` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `{ host: string; method: string; path: string; url: string } \| null`.

<details>
<summary>Прямые вызовы в теле</summary>

- `/^[a-z][a-z0-9+.-]*:\/\//i.test`
- `EP_METHODS.has`
- `["http:", "https:"].includes`
- `l.split`
- `l.startsWith`
- `line.trim`
- `parts.slice`
- `parts.slice(1).join`
- `parts.slice(1).join(" ").trim`
- `parts[0].toUpperCase`
- `target.startsWith`
- `u.hostname.toLowerCase`
- `u.hostname.toLowerCase().replace`
- `u.hostname.toLowerCase().replace(/^\[|\]$/g, "").replace`

</details>

## StormApp.normalizeEpList

[frontend/src/storm/StormApp.tsx:2924](../../../../../frontend/src/storm/StormApp.tsx#L2924)

```typescript
normalizeEpList(raw: string) => string
```

В теле вызывает `out.join`, `out.push`, `parseEpLine`, `raw.split`, `seen.add`, `seen.has`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `raw` | `string` | `обязательный` | Исходное значение до нормализации/разбора. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `out.join`
- `out.push`
- `parseEpLine`
- `raw.split`
- `seen.add`
- `seen.has`

</details>

## StormApp.openEpImport

[frontend/src/storm/StormApp.tsx:2938](../../../../../frontend/src/storm/StormApp.tsx#L2938)

```typescript
openEpImport() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeEpImport

[frontend/src/storm/StormApp.tsx:2939](../../../../../frontend/src/storm/StormApp.tsx#L2939)

```typescript
closeEpImport() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.importSwaggerEndpoints

[frontend/src/storm/StormApp.tsx:2943](../../../../../frontend/src/storm/StormApp.tsx#L2943)

```typescript
importSwaggerEndpoints(lines: string[]) => void
```

Объединяет распознанные Swagger-строки с черновиком импорта без дублей.
Открывает предпросмотр Add endpoints; сохранение в БД выполняется отдельно.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `lines` | `string[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.submitEpImport

[frontend/src/storm/StormApp.tsx:2952](../../../../../frontend/src/storm/StormApp.tsx#L2952)

```typescript
async submitEpImport() => Promise<void>
```

Импортирует предпросмотр URL, переиспользуя найденные и созданные хосты.
Новые хосты ручного ввода и Swagger ставятся в защищённую очередь пробивки.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiCreateEndpoint`
- `apiCreateHost`
- `getApiErrorMessage`
- `hosts.filter`
- `hosts.filter((h) => !state.hiddenIps.includes(h.host)).map`
- `importHosts.get`
- `importHosts.set`
- `isIpHostname`
- `pushToast`
- `reloadHosts`
- `setState`
- `state.epImportPreview .split`
- `state.epImportPreview .split(/\r?\n/) .map`
- `state.epImportPreview .split(/\r?\n/) .map(parseEpLine) .filter`
- `t`
- `toStormHost`

</details>

## StormApp.saveHostEditor

[frontend/src/storm/StormApp.tsx:2992](../../../../../frontend/src/storm/StormApp.tsx#L2992)

```typescript
async saveHostEditor() => Promise<void>
```

В теле вызывает `apiUpdateHost`, `fstr`, `getApiErrorMessage`, `hosts.find`, `input.hostname.replace`, `parseHostOrigin`, `pushToast`, `reloadHosts`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiUpdateHost`
- `fstr`
- `getApiErrorMessage`
- `hosts.find`
- `input.hostname.replace`
- `parseHostOrigin`
- `pushToast`
- `reloadHosts`
- `setEndpointGroupHost`
- `setState`
- `t`

</details>

## StormApp.resolveProjectHost

[frontend/src/storm/StormApp.tsx:3019](../../../../../frontend/src/storm/StormApp.tsx#L3019)

```typescript
resolveProjectHost(typed: string) => Host | undefined
```

В теле вызывает `hosts.find`, `typed.trim`, `typed.trim().toLowerCase`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `typed` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Host \| undefined`.

<details>
<summary>Прямые вызовы в теле</summary>

- `hosts.find`
- `typed.trim`
- `typed.trim().toLowerCase`

</details>

## StormApp.saveVulnEditor

[frontend/src/storm/StormApp.tsx:3024](../../../../../frontend/src/storm/StormApp.tsx#L3024)

```typescript
async saveVulnEditor() => Promise<void>
```

В теле вызывает `(fstr(f.title) || "Untitled").trim`, `apiCreateHost`, `apiCreateVulnerability`, `apiUpdateVulnerability`, `fstr`, `fstr(f.host).trim`, `getApiErrorMessage`, `parseEpLine`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(fstr(f.title) || "Untitled").trim`
- `apiCreateHost`
- `apiCreateVulnerability`
- `apiUpdateVulnerability`
- `fstr`
- `fstr(f.host).trim`
- `getApiErrorMessage`
- `parseEpLine`
- `pushToast`
- `relinkVulnHost`
- `reloadHosts`
- `reloadVulns`
- `resolveProjectHost`
- `setState`
- `t`
- `toStormHost`
- `typedHost.toLowerCase`

</details>

## StormApp.relinkVulnHost

[frontend/src/storm/StormApp.tsx:3067](../../../../../frontend/src/storm/StormApp.tsx#L3067)

```typescript
async relinkVulnHost(pid: number, vulnId: number, hostName: string) => Promise<void>
```

В теле вызывает `apiAddVulnerabilityAsset`, `apiDeleteVulnerabilityAsset`, `apiGetVulnerability`, `det.assets.find`, `resolveProjectHost`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `pid` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `vulnId` | `number` | `обязательный` | ID уязвимости в API. |
| `hostName` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiAddVulnerabilityAsset`
- `apiDeleteVulnerabilityAsset`
- `apiGetVulnerability`
- `det.assets.find`
- `resolveProjectHost`

</details>

## StormApp.saveNoteEditorEntity

[frontend/src/storm/StormApp.tsx:3077](../../../../../frontend/src/storm/StormApp.tsx#L3077)

```typescript
async saveNoteEditorEntity() => Promise<void>
```

В теле вызывает `(fstr(f.title) || "Untitled").trim`, `apiCreateProjectNote`, `apiUpdateProjectNote`, `fstr`, `fstr(f.excerpt).trim`, `getApiErrorMessage`, `pushToast`, `reloadNotes`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(fstr(f.title) || "Untitled").trim`
- `apiCreateProjectNote`
- `apiUpdateProjectNote`
- `fstr`
- `fstr(f.excerpt).trim`
- `getApiErrorMessage`
- `pushToast`
- `reloadNotes`
- `setState`

</details>

## StormApp.saveMemberEditor

[frontend/src/storm/StormApp.tsx:3098](../../../../../frontend/src/storm/StormApp.tsx#L3098)

```typescript
async saveMemberEditor() => Promise<void>
```

В теле вызывает `apiAddProjectMember`, `fstr`, `fstr(state.editorForm.userKey).trim`, `getApiErrorMessage`, `pushToast`, `reloadMembers`, `setState`, `state.workspaceUsers.find`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiAddProjectMember`
- `fstr`
- `fstr(state.editorForm.userKey).trim`
- `getApiErrorMessage`
- `pushToast`
- `reloadMembers`
- `setState`
- `state.workspaceUsers.find`

</details>

## StormApp.saveIpEditor

[frontend/src/storm/StormApp.tsx:3125](../../../../../frontend/src/storm/StormApp.tsx#L3125)

```typescript
async saveIpEditor() => Promise<void>
```

Сохраняет IP: изменение заменяет адрес во всём проекте и запускает перепроверку.
Успех обновляет открытую карточку/список и отслеживаемую задачу; ошибка
сохраняет введённое значение и оставляет форму для исправления.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiChangeIpAddress`
- `apiGetHost`
- `apiUpdateHost`
- `current.ip_addresses.map`
- `current.ip_addresses.some`
- `fstr`
- `fstr(f.ip).trim`
- `getApiErrorMessage`
- `hosts.find`
- `pushToast`
- `reloadHosts`
- `setState`
- `t`

</details>

## StormApp.saveEndpointEditor

[frontend/src/storm/StormApp.tsx:3183](../../../../../frontend/src/storm/StormApp.tsx#L3183)

```typescript
async saveEndpointEditor() => Promise<void>
```

В теле вызывает `apiCreateEndpoint`, `fstr`, `fstr(f.path).trim`, `getApiErrorMessage`, `hosts.find`, `pushToast`, `reloadHosts`, `setState`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiCreateEndpoint`
- `fstr`
- `fstr(f.path).trim`
- `getApiErrorMessage`
- `hosts.find`
- `pushToast`
- `reloadHosts`
- `setState`

</details>

## StormApp.saveCredEditor

[frontend/src/storm/StormApp.tsx:3205](../../../../../frontend/src/storm/StormApp.tsx#L3205)

```typescript
async saveCredEditor() => Promise<void>
```

В теле вызывает `apiCreateProjectCredential`, `apiUpdateProjectCredential`, `fstr`, `fstr(f.host).trim`, `fstr(f.username).trim`, `getApiErrorMessage`, `password.trim`, `pushToast`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiCreateProjectCredential`
- `apiUpdateProjectCredential`
- `fstr`
- `fstr(f.host).trim`
- `fstr(f.username).trim`
- `getApiErrorMessage`
- `password.trim`
- `pushToast`
- `reloadCreds`
- `resolveProjectHost`
- `setState`
- `t`

</details>

## StormApp.saveEditor

[frontend/src/storm/StormApp.tsx:3248](../../../../../frontend/src/storm/StormApp.tsx#L3248)

```typescript
async saveEditor() => Promise<void>
```

В теле вызывает `saveCredEditor`, `saveEndpointEditor`, `saveHostEditor`, `saveIpEditor`, `saveMemberEditor`, `saveNoteEditorEntity`, `saveVulnEditor`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `saveCredEditor`
- `saveEndpointEditor`
- `saveHostEditor`
- `saveIpEditor`
- `saveMemberEditor`
- `saveNoteEditorEntity`
- `saveVulnEditor`

</details>

## StormApp.askDelete

[frontend/src/storm/StormApp.tsx:3259](../../../../../frontend/src/storm/StormApp.tsx#L3259)

```typescript
askDelete(type: EditorType, index: number, label: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `type` | `EditorType` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `index` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `label` | `string` | `обязательный` | Текст подписи/сообщения проверки. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeConfirm

[frontend/src/storm/StormApp.tsx:3261](../../../../../frontend/src/storm/StormApp.tsx#L3261)

```typescript
closeConfirm() => void
```

В теле вызывает `setPendingDelete`, `setPendingDeleteLabel`, `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setPendingDelete`
- `setPendingDeleteLabel`
- `setState`

</details>

## StormApp.confirmDelete

[frontend/src/storm/StormApp.tsx:3266](../../../../../frontend/src/storm/StormApp.tsx#L3266)

```typescript
async confirmDelete() => Promise<void>
```

В теле вызывает `action`, `apiDeleteProject`, `apiDeleteUser`, `closeConfirm`, `getApiErrorMessage`, `pushToast`, `reloadProjects`, `reloadUsers`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `action`
- `apiDeleteProject`
- `apiDeleteUser`
- `closeConfirm`
- `getApiErrorMessage`
- `pushToast`
- `reloadProjects`
- `reloadUsers`
- `setState`
- `target.call`
- `target.reload`

</details>

## StormApp.confirmDelete.call

[frontend/src/storm/StormApp.tsx:3303](../../../../../frontend/src/storm/StormApp.tsx#L3303)

```typescript
call(id) => Promise<void>
```

В теле вызывает `apiDeleteHost`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDeleteHost`

</details>

## StormApp.confirmDelete.call

[frontend/src/storm/StormApp.tsx:3307](../../../../../frontend/src/storm/StormApp.tsx#L3307)

```typescript
call() => Promise<void>
```

В теле вызывает `apiHideIp`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiHideIp`

</details>

## StormApp.confirmDelete.call

[frontend/src/storm/StormApp.tsx:3308](../../../../../frontend/src/storm/StormApp.tsx#L3308)

```typescript
call(id) => Promise<void>
```

В теле вызывает `apiDeleteEndpoint`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDeleteEndpoint`

</details>

## StormApp.confirmDelete.call

[frontend/src/storm/StormApp.tsx:3309](../../../../../frontend/src/storm/StormApp.tsx#L3309)

```typescript
call(id) => Promise<void>
```

В теле вызывает `apiDeleteVulnerability`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDeleteVulnerability`

</details>

## StormApp.confirmDelete.call

[frontend/src/storm/StormApp.tsx:3310](../../../../../frontend/src/storm/StormApp.tsx#L3310)

```typescript
call(id) => Promise<void>
```

В теле вызывает `apiDeleteProjectNote`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDeleteProjectNote`

</details>

## StormApp.confirmDelete.call

[frontend/src/storm/StormApp.tsx:3311](../../../../../frontend/src/storm/StormApp.tsx#L3311)

```typescript
call(id) => Promise<void>
```

В теле вызывает `apiDeleteProjectCredential`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDeleteProjectCredential`

</details>

## StormApp.confirmDelete.call

[frontend/src/storm/StormApp.tsx:3314](../../../../../frontend/src/storm/StormApp.tsx#L3314)

```typescript
call(id) => Promise<void>
```

В теле вызывает `apiRemoveProjectMember`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiRemoveProjectMember`

</details>

## StormApp.confirmDelete.reload

[frontend/src/storm/StormApp.tsx:3319](../../../../../frontend/src/storm/StormApp.tsx#L3319)

```typescript
reload() => void
```

В теле вызывает `pushToast`, `reloadMembers`, `reloadProjects`, `selProjects`, `t`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `pushToast`
- `reloadMembers`
- `reloadProjects`
- `selProjects`
- `t`

</details>

## StormApp.openNoteEditor

[frontend/src/storm/StormApp.tsx:3343](../../../../../frontend/src/storm/StormApp.tsx#L3343)

```typescript
openNoteEditor(mode: "add" | "edit", index: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `mode` | `"add" \| "edit"` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `index` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.backToNotesList

[frontend/src/storm/StormApp.tsx:3358](../../../../../frontend/src/storm/StormApp.tsx#L3358)

```typescript
backToNotesList() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openNoteViewer

[frontend/src/storm/StormApp.tsx:3362](../../../../../frontend/src/storm/StormApp.tsx#L3362)

```typescript
openNoteViewer(id: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.updateNoteForm

[frontend/src/storm/StormApp.tsx:3363](../../../../../frontend/src/storm/StormApp.tsx#L3363)

```typescript
updateNoteForm(k: keyof NoteForm, v: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `k` | `keyof NoteForm` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.attachNoteImages

[frontend/src/storm/StormApp.tsx:3367](../../../../../frontend/src/storm/StormApp.tsx#L3367)

```typescript
async attachNoteImages(files: File[]) => Promise<void>
```

Upload screenshots pasted into the note editor and append them as Markdown
images; the editor (TipTap Image) renders them inline right away, and the
note stays plain Markdown (`![name](/api/v1/projects/…/images/…/download)`).

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `files` | `File[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiUploadProjectImage`
- `file.type.startsWith`
- `getApiErrorMessage`
- `pushToast`
- `setState`
- `t`

</details>

## StormApp.saveNote

[frontend/src/storm/StormApp.tsx:3386](../../../../../frontend/src/storm/StormApp.tsx#L3386)

```typescript
async saveNote() => Promise<void>
```

В теле вызывает `(f.excerpt || "").trim`, `(f.title || "Untitled").trim`, `apiCreateProjectNote`, `apiUpdateProjectNote`, `getApiErrorMessage`, `pushToast`, `reloadNotes`, `setState`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(f.excerpt || "").trim`
- `(f.title || "Untitled").trim`
- `apiCreateProjectNote`
- `apiUpdateProjectNote`
- `getApiErrorMessage`
- `pushToast`
- `reloadNotes`
- `setState`
- `t`
- `toStormNote`

</details>

## StormApp.goToOpenVulns

[frontend/src/storm/StormApp.tsx:3417](../../../../../frontend/src/storm/StormApp.tsx#L3417)

```typescript
goToOpenVulns() => void
```

The overview's "open findings" tile — everything still needing work.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.goToMyFindings

[frontend/src/storm/StormApp.tsx:3418](../../../../../frontend/src/storm/StormApp.tsx#L3418)

```typescript
goToMyFindings() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.vulnFormFrom

[frontend/src/storm/StormApp.tsx:3419](../../../../../frontend/src/storm/StormApp.tsx#L3419)

```typescript
vulnFormFrom(v: Vuln) => VulnDetailForm
```

В теле вызывает `Array.isArray`, `v.steps.slice`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `Vuln` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `VulnDetailForm`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Array.isArray`
- `v.steps.slice`

</details>

## StormApp.openVulnDetail

[frontend/src/storm/StormApp.tsx:3436](../../../../../frontend/src/storm/StormApp.tsx#L3436)

```typescript
openVulnDetail(id: number) => void
```

`id` is the real backend id — it goes into the URL, so findings can be deep-linked.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `d.vulns.find`
- `setState`
- `vulnFormFrom`

</details>

## StormApp.closeVulnDetail

[frontend/src/storm/StormApp.tsx:3440](../../../../../frontend/src/storm/StormApp.tsx#L3440)

```typescript
closeVulnDetail() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.uploadVulnFilesFor

[frontend/src/storm/StormApp.tsx:3443](../../../../../frontend/src/storm/StormApp.tsx#L3443)

```typescript
async uploadVulnFilesFor(files: File[]) => Promise<void>
```

В теле вызывает `apiListVulnFiles`, `apiUploadVulnFile`, `getApiErrorMessage`, `pushToast`, `setState`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `files` | `File[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiListVulnFiles`
- `apiUploadVulnFile`
- `getApiErrorMessage`
- `pushToast`
- `setState`
- `t`

</details>

## StormApp.removeVulnFile

[frontend/src/storm/StormApp.tsx:3460](../../../../../frontend/src/storm/StormApp.tsx#L3460)

```typescript
async removeVulnFile(fileId: number) => Promise<void>
```

В теле вызывает `apiDeleteVulnFile`, `getApiErrorMessage`, `pushToast`, `setState`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `fileId` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDeleteVulnFile`
- `getApiErrorMessage`
- `pushToast`
- `setState`
- `t`

</details>

## StormApp.updateVulnDetailForm

[frontend/src/storm/StormApp.tsx:3471](../../../../../frontend/src/storm/StormApp.tsx#L3471)

```typescript
updateVulnDetailForm<K extends keyof VulnDetailForm>(k: K, v: VulnDetailForm[K]) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `k` | `K` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `v` | `VulnDetailForm[K]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.addVdStep

[frontend/src/storm/StormApp.tsx:3473](../../../../../frontend/src/storm/StormApp.tsx#L3473)

```typescript
addVdStep() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.removeVdStep

[frontend/src/storm/StormApp.tsx:3474](../../../../../frontend/src/storm/StormApp.tsx#L3474)

```typescript
removeVdStep(i: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `i` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.updateVdStep

[frontend/src/storm/StormApp.tsx:3485](../../../../../frontend/src/storm/StormApp.tsx#L3485)

```typescript
updateVdStep(i: number, val: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `i` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `val` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.attachVdStepImages

[frontend/src/storm/StormApp.tsx:3495](../../../../../frontend/src/storm/StormApp.tsx#L3495)

```typescript
async attachVdStepImages(i: number, files: File[]) => Promise<void>
```

Upload screenshots pasted into step i as vulnerability files and remember
their ids on the step. Persisted on save via `image_file_ids`, which the
Word report renders inside the reproduction step (the old data-URL thumbs
were client-only and never reached the report).

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `i` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `files` | `File[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiListVulnFiles`
- `apiUploadVulnFile`
- `files.filter`
- `getApiErrorMessage`
- `pushToast`
- `setState`
- `t`

</details>

## StormApp.removeVdStepImage

[frontend/src/storm/StormApp.tsx:3519](../../../../../frontend/src/storm/StormApp.tsx#L3519)

```typescript
removeVdStepImage(i: number, imgIdx: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `i` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `imgIdx` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.saveVulnDetail

[frontend/src/storm/StormApp.tsx:3525](../../../../../frontend/src/storm/StormApp.tsx#L3525)

```typescript
async saveVulnDetail() => Promise<void>
```

В теле вызывает `(f.cwe ?? "").trim`, `(f.stepsList ?? []) .map`, `(f.stepsList ?? []) .map((s, i) => ({ description: s, imageIds: (f.stepImages ?? {})[i] ?? [] })) .filter`, `(f.stepsList ?? []) .map((s, i) => ({ description: s, imageIds: (f.stepImages ?? {})[i] ?? [] })) .filter(({ description, imageIds }) => description.trim() || imageIds.length) .map`, `(f.title ?? current.title).trim`, `(f.vector ?? "").trim`, `apiUpdateVulnerability`, `computeCvss4`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(f.cwe ?? "").trim`
- `(f.stepsList ?? []) .map`
- `(f.stepsList ?? []) .map((s, i) => ({ description: s, imageIds: (f.stepImages ?? {})[i] ?? [] })) .filter`
- `(f.stepsList ?? []) .map((s, i) => ({ description: s, imageIds: (f.stepImages ?? {})[i] ?? [] })) .filter(({ description, imageIds }) => description.trim() || imageIds.length) .map`
- `(f.title ?? current.title).trim`
- `(f.vector ?? "").trim`
- `apiUpdateVulnerability`
- `computeCvss4`
- `d.vulns.find`
- `getApiErrorMessage`
- `pushToast`
- `reloadVulns`
- `setState`

</details>

## StormApp.reloadApiKeys

[frontend/src/storm/StormApp.tsx:3566](../../../../../frontend/src/storm/StormApp.tsx#L3566)

```typescript
reloadApiKeys() => void
```

В теле вызывает `(async () => { try { const rows = await apiListAgentTokens(); setStateRaw((s) => ({ ...s, apiKeys: rows .filter((t) => !t.revoked_at) .map((t) => ({ id: t.id, name: t.name, key: `${t.token_prefix}…`, scopes: t.scopes, created: toDispDate(t.created_at.slice(0, 10)), expires: t.expires_at ? toDispDate(t.expires_at.slice(0, 10)) : null, allProjects: t.all_projects, projectCount: t.project_ids.length, })), })); } catch { // Best-effort: список грузится под текущего пользователя; на ошибке — пусто. setStateRaw((s) => ({ ...s, apiKeys: [] })); } })`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(async () => { try { const rows = await apiListAgentTokens(); setStateRaw((s) => ({ ...s, apiKeys: rows .filter((t) => !t.revoked_at) .map((t) => ({ id: t.id, name: t.name, key: `${t.token_prefix}…`, scopes: t.scopes, created: toDispDate(t.created_at.slice(0, 10)), expires: t.expires_at ? toDispDate(t.expires_at.slice(0, 10)) : null, allProjects: t.all_projects, projectCount: t.project_ids.length, })), })); } catch { // Best-effort: список грузится под текущего пользователя; на ошибке — пусто. setStateRaw((s) => ({ ...s, apiKeys: [] })); } })`

</details>

## StormApp.openApiKeyModal

[frontend/src/storm/StormApp.tsx:3596](../../../../../frontend/src/storm/StormApp.tsx#L3596)

```typescript
openApiKeyModal() => void
```

В теле вызывает `reloadProjects`, `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `reloadProjects`
- `setState`

</details>

## StormApp.closeApiKeyModal

[frontend/src/storm/StormApp.tsx:3600](../../../../../frontend/src/storm/StormApp.tsx#L3600)

```typescript
closeApiKeyModal() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.toggleApiScope

[frontend/src/storm/StormApp.tsx:3601](../../../../../frontend/src/storm/StormApp.tsx#L3601)

```typescript
toggleApiScope(s: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `s` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.toggleApiProject

[frontend/src/storm/StormApp.tsx:3602](../../../../../frontend/src/storm/StormApp.tsx#L3602)

```typescript
toggleApiProject(id: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.createApiKey

[frontend/src/storm/StormApp.tsx:3608](../../../../../frontend/src/storm/StormApp.tsx#L3608)

```typescript
async createApiKey() => Promise<void>
```

В теле вызывает `API_SCOPES.filter`, `apiCreateAgentToken`, `getApiErrorMessage`, `new Date(`${state.apiKeyExpiry}T23:59:59`).toISOString`, `pushToast`, `reloadApiKeys`, `setState`, `state.apiKeyName.trim`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `API_SCOPES.filter`
- `apiCreateAgentToken`
- `getApiErrorMessage`
- `new Date(`${state.apiKeyExpiry}T23:59:59`).toISOString`
- `pushToast`
- `reloadApiKeys`
- `setState`
- `state.apiKeyName.trim`
- `t`

</details>

## StormApp.revokeApiKey

[frontend/src/storm/StormApp.tsx:3639](../../../../../frontend/src/storm/StormApp.tsx#L3639)

```typescript
async revokeApiKey(id: number) => Promise<void>
```

В теле вызывает `apiRevokeAgentToken`, `getApiErrorMessage`, `pushToast`, `reloadApiKeys`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiRevokeAgentToken`
- `getApiErrorMessage`
- `pushToast`
- `reloadApiKeys`

</details>

## StormApp.openWSUserEditor

[frontend/src/storm/StormApp.tsx:3648](../../../../../frontend/src/storm/StormApp.tsx#L3648)

```typescript
openWSUserEditor(mode: "add" | "edit", index: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `mode` | `"add" \| "edit"` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `index` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeWSUserEditor

[frontend/src/storm/StormApp.tsx:3660](../../../../../frontend/src/storm/StormApp.tsx#L3660)

```typescript
closeWSUserEditor() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.saveWSUser

[frontend/src/storm/StormApp.tsx:3663](../../../../../frontend/src/storm/StormApp.tsx#L3663)

```typescript
async saveWSUser() => Promise<void>
```

В теле вызывает `apiCreateInvitation`, `apiUpdateUser`, `getApiErrorMessage`, `navigator.clipboard.writeText`, `pushToast`, `reloadUsers`, `setState`, `state.wsUserEmail.trim`; полный список ниже.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiCreateInvitation`
- `apiUpdateUser`
- `getApiErrorMessage`
- `navigator.clipboard.writeText`
- `pushToast`
- `reloadUsers`
- `setState`
- `state.wsUserEmail.trim`
- `state.wsUserName.trim`
- `t`

</details>

## StormApp.askDeleteWSUser

[frontend/src/storm/StormApp.tsx:3696](../../../../../frontend/src/storm/StormApp.tsx#L3696)

```typescript
askDeleteWSUser(index: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `index` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.reactivateUser

[frontend/src/storm/StormApp.tsx:3702](../../../../../frontend/src/storm/StormApp.tsx#L3702)

```typescript
async reactivateUser(index: number) => Promise<void>
```

В теле вызывает `apiReactivateUser`, `getApiErrorMessage`, `pushToast`, `reloadUsers`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `index` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiReactivateUser`
- `getApiErrorMessage`
- `pushToast`
- `reloadUsers`
- `t`

</details>

## StormApp.resendInvite

[frontend/src/storm/StormApp.tsx:3713](../../../../../frontend/src/storm/StormApp.tsx#L3713)

```typescript
async resendInvite(id: number) => Promise<void>
```

В теле вызывает `apiResendInvitation`, `getApiErrorMessage`, `navigator.clipboard.writeText`, `pushToast`, `reloadUsers`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiResendInvitation`
- `getApiErrorMessage`
- `navigator.clipboard.writeText`
- `pushToast`
- `reloadUsers`
- `t`

</details>

## StormApp.askRevokeInvite

[frontend/src/storm/StormApp.tsx:3728](../../../../../frontend/src/storm/StormApp.tsx#L3728)

```typescript
askRevokeInvite(id: number, email: string) => void
```

В теле вызывает `setPendingDelete`, `setPendingDeleteLabel`, `setState`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `email` | `string` | `обязательный` | Email пользователя/получателя. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setPendingDelete`
- `setPendingDeleteLabel`
- `setState`
- `t`

</details>

## StormApp.revokeInvite

[frontend/src/storm/StormApp.tsx:3733](../../../../../frontend/src/storm/StormApp.tsx#L3733)

```typescript
async revokeInvite(id: number) => Promise<void>
```

В теле вызывает `apiRevokeInvitation`, `getApiErrorMessage`, `pushToast`, `reloadUsers`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiRevokeInvitation`
- `getApiErrorMessage`
- `pushToast`
- `reloadUsers`
- `t`

</details>

## StormApp.startTwoFA

[frontend/src/storm/StormApp.tsx:3743](../../../../../frontend/src/storm/StormApp.tsx#L3743)

```typescript
async startTwoFA() => Promise<void>
```

В теле вызывает `apiSetupTwoFactor`, `getApiErrorMessage`, `pushToast`, `setState`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiSetupTwoFactor`
- `getApiErrorMessage`
- `pushToast`
- `setState`

</details>

## StormApp.cancelTwoFA

[frontend/src/storm/StormApp.tsx:3753](../../../../../frontend/src/storm/StormApp.tsx#L3753)

```typescript
cancelTwoFA() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.confirmTwoFA

[frontend/src/storm/StormApp.tsx:3754](../../../../../frontend/src/storm/StormApp.tsx#L3754)

```typescript
async confirmTwoFA() => Promise<void>
```

В теле вызывает `apiConfirmTwoFactor`, `getApiErrorMessage`, `pushToast`, `refreshUser`, `setState`, `state.twoFACode.trim`, `t`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiConfirmTwoFactor`
- `getApiErrorMessage`
- `pushToast`
- `refreshUser`
- `setState`
- `state.twoFACode.trim`
- `t`

</details>

## StormApp.openDisableTwoFA

[frontend/src/storm/StormApp.tsx:3767](../../../../../frontend/src/storm/StormApp.tsx#L3767)

```typescript
openDisableTwoFA() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.cancelDisableTwoFA

[frontend/src/storm/StormApp.tsx:3768](../../../../../frontend/src/storm/StormApp.tsx#L3768)

```typescript
cancelDisableTwoFA() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.disableTwoFA

[frontend/src/storm/StormApp.tsx:3769](../../../../../frontend/src/storm/StormApp.tsx#L3769)

```typescript
async disableTwoFA() => Promise<void>
```

В теле вызывает `apiDisableTwoFactor`, `getApiErrorMessage`, `pushToast`, `refreshUser`, `setState`, `t`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiDisableTwoFactor`
- `getApiErrorMessage`
- `pushToast`
- `refreshUser`
- `setState`
- `t`

</details>

## StormApp.submitPasswordChange

[frontend/src/storm/StormApp.tsx:3785](../../../../../frontend/src/storm/StormApp.tsx#L3785)

```typescript
async submitPasswordChange() => Promise<void>
```

В теле вызывает `apiChangeMyPassword`, `getApiErrorMessage`, `pushToast`, `refreshUser`, `setState`, `t`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiChangeMyPassword`
- `getApiErrorMessage`
- `pushToast`
- `refreshUser`
- `setState`
- `t`

</details>

## StormApp.goToNotif

[frontend/src/storm/StormApp.tsx:3811](../../../../../frontend/src/storm/StormApp.tsx#L3811)

```typescript
goToNotif(n: ApiNotification) => void
```

В теле вызывает `apiMarkNotificationRead`, `apiMarkNotificationRead(n.id).catch`, `openEndpoint`, `pushToast`, `setStateRaw`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `n` | `ApiNotification` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiMarkNotificationRead`
- `apiMarkNotificationRead(n.id).catch`
- `openEndpoint`
- `pushToast`
- `setStateRaw`
- `t`

</details>

## StormApp.markAllNotifsRead

[frontend/src/storm/StormApp.tsx:3847](../../../../../frontend/src/storm/StormApp.tsx#L3847)

```typescript
markAllNotifsRead() => void
```

В теле вызывает `apiMarkAllNotificationsRead`, `apiMarkAllNotificationsRead().catch`, `setStateRaw`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `apiMarkAllNotificationsRead`
- `apiMarkAllNotificationsRead().catch`
- `setStateRaw`

</details>

## StormApp.isArchivedStatus

[frontend/src/storm/StormApp.tsx:3857](../../../../../frontend/src/storm/StormApp.tsx#L3857)

```typescript
isArchivedStatus(s: ProjectStatus) => boolean
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `s` | `ProjectStatus` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `boolean`.

## StormApp.parseAll

[frontend/src/storm/StormApp.tsx:3877](../../../../../frontend/src/storm/StormApp.tsx#L3877)

```typescript
parseAll(arr: (string | undefined)[]) => number[]
```

В теле вызывает `arr.map`, `arr.map((s) => Date.parse(s ?? "")).filter`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `arr` | `(string \| undefined)[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `number[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `arr.map`
- `arr.map((s) => Date.parse(s ?? "")).filter`

</details>

## StormApp.projWindow

[frontend/src/storm/StormApp.tsx:3879](../../../../../frontend/src/storm/StormApp.tsx#L3879)

```typescript
projWindow(rows: ApiProjectRow[]) => [number, number]
```

Combined [start, end] window across a set of projects — the sparkline's X axis.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `rows` | `ApiProjectRow[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `[number, number]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Math.max`
- `Math.min`
- `parseAll`
- `rows.map`

</details>

## StormApp.projCreatedTimes

[frontend/src/storm/StormApp.tsx:3884](../../../../../frontend/src/storm/StormApp.tsx#L3884)

```typescript
projCreatedTimes(rows: ApiProjectRow[]) => string[]
```

В теле вызывает `rows.map`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `rows` | `ApiProjectRow[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `rows.map`

</details>

## StormApp.aggHostTimes

[frontend/src/storm/StormApp.tsx:3885](../../../../../frontend/src/storm/StormApp.tsx#L3885)

```typescript
aggHostTimes(rows: ApiProjectRow[]) => string[]
```

В теле вызывает `rows.flatMap`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `rows` | `ApiProjectRow[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `rows.flatMap`

</details>

## StormApp.aggOpenVulnTimes

[frontend/src/storm/StormApp.tsx:3886](../../../../../frontend/src/storm/StormApp.tsx#L3886)

```typescript
aggOpenVulnTimes(rows: ApiProjectRow[]) => string[]
```

В теле вызывает `rows.flatMap`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `rows` | `ApiProjectRow[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `rows.flatMap`

</details>

## StormApp.navBg

[frontend/src/storm/StormApp.tsx:3890](../../../../../frontend/src/storm/StormApp.tsx#L3890)

```typescript
navBg(id: NavId) => "var(--st-accent-soft)" | undefined
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `NavId` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `"var(--st-accent-soft)" \| undefined`.

## StormApp.navColor

[frontend/src/storm/StormApp.tsx:3891](../../../../../frontend/src/storm/StormApp.tsx#L3891)

```typescript
navColor(id: NavId) => "var(--st-accent)" | "var(--st-text-2)"
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `NavId` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `"var(--st-accent)" \| "var(--st-text-2)"`.

## StormApp.onClick

[frontend/src/storm/StormApp.tsx:3945](../../../../../frontend/src/storm/StormApp.tsx#L3945)

```typescript
onClick() => void
```

В теле вызывает `goToNotif`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `goToNotif`

</details>

## StormApp.secStyle

[frontend/src/storm/StormApp.tsx:3955](../../../../../frontend/src/storm/StormApp.tsx#L3955)

```typescript
secStyle(k: SectionId) => { active: boolean; color: string; badgeColor: string; badgeBg: string; }
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `k` | `SectionId` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `{ active: boolean; color: string; badgeColor: string; badgeBg: string; }`.

## StormApp.portPillsOf

[frontend/src/storm/StormApp.tsx:3966](../../../../../frontend/src/storm/StormApp.tsx#L3966)

```typescript
portPillsOf(ports: Host["ports"]) => { bg: string; color: string; label: string; http: number | null; }[]
```

В теле вызывает `ports.map`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `ports` | `Host["ports"]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `{ bg: string; color: string; label: string; http: number \| null; }[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `ports.map`

</details>

## StormApp.httpStatusColor

[frontend/src/storm/StormApp.tsx:3968](../../../../../frontend/src/storm/StormApp.tsx#L3968)

```typescript
httpStatusColor(code: number) => string
```

Colour for an HTTP status code next to a port: 2xx green, 3xx amber, else red.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `code` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

## StormApp.isNestedSubdomain

[frontend/src/storm/StormApp.tsx:3973](../../../../../frontend/src/storm/StormApp.tsx#L3973)

```typescript
isNestedSubdomain(h: Host) => boolean
```

A host that is a subdomain of another host in the project (shown nested, not top-level).

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `h` | `Host` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `boolean`.

<details>
<summary>Прямые вызовы в теле</summary>

- `hostIndex.nestedIds.has`

</details>

## StormApp.isIpFarmRow

[frontend/src/storm/StormApp.tsx:3979](../../../../../frontend/src/storm/StormApp.tsx#L3979)

```typescript
isIpFarmRow(h: Host) => boolean
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `h` | `Host` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `boolean`.

## StormApp.matchesStatusFilters

[frontend/src/storm/StormApp.tsx:3983](../../../../../frontend/src/storm/StormApp.tsx#L3983)

```typescript
matchesStatusFilters(ports: Host["ports"], status: Host["status"], filters: string[]) => boolean
```

В теле вызывает `filters.some`, `ports.map`, `ports.map((p) => p.http).filter`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `ports` | `Host["ports"]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `status` | `Host["status"]` | `обязательный` | Статус операции/ресурса; допустимые значения задаёт Enum или схема. |
| `filters` | `string[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `boolean`.

<details>
<summary>Прямые вызовы в теле</summary>

- `filters.some`
- `ports.map`
- `ports.map((p) => p.http).filter`

</details>

## StormApp.hostMatchesFilters

[frontend/src/storm/StormApp.tsx:3995](../../../../../frontend/src/storm/StormApp.tsx#L3995)

```typescript
hostMatchesFilters(h: Host) => boolean
```

В теле вызывает `matchesStatusFilters`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `h` | `Host` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `boolean`.

<details>
<summary>Прямые вызовы в теле</summary>

- `matchesStatusFilters`

</details>

## StormApp.visibleSubdomainsOf

[frontend/src/storm/StormApp.tsx:4000](../../../../../frontend/src/storm/StormApp.tsx#L4000)

```typescript
visibleSubdomainsOf(h: Host) => Host[]
```

Subdomains of a host, filtered by the active pills (empty = all).

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `h` | `Host` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Host[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `subdomainsOf`
- `subdomainsOf(h).filter`

</details>

## StormApp.onClick

[frontend/src/storm/StormApp.tsx:4023](../../../../../frontend/src/storm/StormApp.tsx#L4023)

```typescript
onClick() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.onOpen

[frontend/src/storm/StormApp.tsx:4062](../../../../../frontend/src/storm/StormApp.tsx#L4062)

```typescript
onOpen() => void
```

В теле вызывает `openVulnDetail`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `openVulnDetail`

</details>

## StormApp.onEdit

[frontend/src/storm/StormApp.tsx:4063](../../../../../frontend/src/storm/StormApp.tsx#L4063)

```typescript
onEdit(e: ReactMouseEvent) => void
```

В теле вызывает `e.stopPropagation`, `openEditor`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ReactMouseEvent` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `e.stopPropagation`
- `openEditor`

</details>

## StormApp.onDelete

[frontend/src/storm/StormApp.tsx:4067](../../../../../frontend/src/storm/StormApp.tsx#L4067)

```typescript
onDelete(e: ReactMouseEvent) => void
```

В теле вызывает `askDelete`, `e.stopPropagation`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ReactMouseEvent` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `askDelete`
- `e.stopPropagation`

</details>

## StormApp.vfPill

[frontend/src/storm/StormApp.tsx:4074](../../../../../frontend/src/storm/StormApp.tsx#L4074)

```typescript
vfPill(on: boolean) => CSSProperties
```

Pill styling for a multi-select filter; `on` also covers the "All" pill (empty selection).

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `on` | `boolean` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `CSSProperties`.

## StormApp.mergeBucket

[frontend/src/storm/StormApp.tsx:4094](../../../../../frontend/src/storm/StormApp.tsx#L4094)

```typescript
mergeBucket(into: IpBucket | null, h: IpBucket) => IpBucket
```

В теле вызывает `h.ports.filter`, `into.ports.map`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `into` | `IpBucket \| null` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `h` | `IpBucket` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `IpBucket`.

<details>
<summary>Прямые вызовы в теле</summary>

- `h.ports.filter`
- `into.ports.map`

</details>

## StormApp.onEdit

[frontend/src/storm/StormApp.tsx:4162](../../../../../frontend/src/storm/StormApp.tsx#L4162)

```typescript
onEdit(e: ReactMouseEvent) => void
```

В теле вызывает `e.stopPropagation`, `openEditor`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ReactMouseEvent` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `e.stopPropagation`
- `openEditor`

</details>

## StormApp.onDelete

[frontend/src/storm/StormApp.tsx:4166](../../../../../frontend/src/storm/StormApp.tsx#L4166)

```typescript
onDelete(e: ReactMouseEvent) => void
```

В теле вызывает `askDelete`, `e.stopPropagation`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ReactMouseEvent` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `askDelete`
- `e.stopPropagation`

</details>

## StormApp.askDeleteEndpoints

[frontend/src/storm/StormApp.tsx:4194](../../../../../frontend/src/storm/StormApp.tsx#L4194)

```typescript
askDeleteEndpoints(group: typeof endpointGroups[number]) => void
```

В теле вызывает `deletingEndpointHosts.includes`, `group.endpoints.map`, `setPendingDelete`, `setState`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `group` | `typeof endpointGroups[number]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `deletingEndpointHosts.includes`
- `group.endpoints.map`
- `setPendingDelete`
- `setState`
- `t`

</details>

## StormApp.fileBase

[frontend/src/storm/StormApp.tsx:4243](../../../../../frontend/src/storm/StormApp.tsx#L4243)

```typescript
fileBase(url: string) => string
```

File-name tail of a JS URL, and a compact byte size — shared by the JS views.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `url` | `string` | `обязательный` | URL обрабатываемого ресурса. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `url.split`
- `url.split("/").pop`

</details>

## StormApp.kb

[frontend/src/storm/StormApp.tsx:4244](../../../../../frontend/src/storm/StormApp.tsx#L4244)

```typescript
kb(n: number | null) => string
```

В теле вызывает `Math.round`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `n` | `number \| null` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Math.round`

</details>

## StormApp.openJsFile

[frontend/src/storm/StormApp.tsx:4247](../../../../../frontend/src/storm/StormApp.tsx#L4247)

```typescript
openJsFile(id: number) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `id` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeJsFile

[frontend/src/storm/StormApp.tsx:4248](../../../../../frontend/src/storm/StormApp.tsx#L4248)

```typescript
closeJsFile() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.openJsHostDetail

[frontend/src/storm/StormApp.tsx:4251](../../../../../frontend/src/storm/StormApp.tsx#L4251)

```typescript
openJsHostDetail(host: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `host` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.closeJsHostDetail

[frontend/src/storm/StormApp.tsx:4252](../../../../../frontend/src/storm/StormApp.tsx#L4252)

```typescript
closeJsHostDetail() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.jsScanDomains

[frontend/src/storm/StormApp.tsx:4258](../../../../../frontend/src/storm/StormApp.tsx#L4258)

```typescript
jsScanDomains() => string[]
```

В теле вызывает `h.host.trim`, `h.host.trim().toLowerCase`, `hostsList.forEach`, `isIpHostname`, `out.push`, `uniq.add`, `uniq.has`.

Возвращает: `string[]`.

<details>
<summary>Прямые вызовы в теле</summary>

- `h.host.trim`
- `h.host.trim().toLowerCase`
- `hostsList.forEach`
- `isIpHostname`
- `out.push`
- `uniq.add`
- `uniq.has`

</details>

## StormApp.jsScanDomains.add

[frontend/src/storm/StormApp.tsx:4261](../../../../../frontend/src/storm/StormApp.tsx#L4261)

```typescript
add(x: Host) => void
```

В теле вызывает `rows.push`, `seen.add`, `seen.has`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `x` | `Host` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `rows.push`
- `seen.add`
- `seen.has`

</details>

## StormApp.openJsScanSetup

[frontend/src/storm/StormApp.tsx:4280](../../../../../frontend/src/storm/StormApp.tsx#L4280)

```typescript
openJsScanSetup() => void
```

В теле вызывает `jsScanDomains`, `jsScanDomains().join`, `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `jsScanDomains`
- `jsScanDomains().join`
- `setState`

</details>

## StormApp.closeJsScanSetup

[frontend/src/storm/StormApp.tsx:4281](../../../../../frontend/src/storm/StormApp.tsx#L4281)

```typescript
closeJsScanSetup() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.pick

[frontend/src/storm/StormApp.tsx:4413](../../../../../frontend/src/storm/StormApp.tsx#L4413)

```typescript
pick(v: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.onInput

[frontend/src/storm/StormApp.tsx:4424](../../../../../frontend/src/storm/StormApp.tsx#L4424)

```typescript
onInput(e: ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => void
```

В теле вызывает `updateForm`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ChangeEvent<HTMLInputElement \| HTMLTextAreaElement \| HTMLSelectElement>` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `updateForm`

</details>

## StormApp.onTagDraft

[frontend/src/storm/StormApp.tsx:4426](../../../../../frontend/src/storm/StormApp.tsx#L4426)

```typescript
onTagDraft(e: ChangeEvent<HTMLInputElement>) => void
```

В теле вызывает `setTagDraft`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ChangeEvent<HTMLInputElement>` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setTagDraft`

</details>

## StormApp.onTagKeyDown

[frontend/src/storm/StormApp.tsx:4427](../../../../../frontend/src/storm/StormApp.tsx#L4427)

```typescript
onTagKeyDown(e: ReactKeyboardEvent<HTMLInputElement>) => void
```

В теле вызывает `addEditorTag`, `e.preventDefault`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ReactKeyboardEvent<HTMLInputElement>` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `addEditorTag`
- `e.preventDefault`

</details>

## StormApp.onRemove

[frontend/src/storm/StormApp.tsx:4433](../../../../../frontend/src/storm/StormApp.tsx#L4433)

```typescript
onRemove() => void
```

В теле вызывает `removeEditorTag`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `removeEditorTag`

</details>

## StormApp.onPick

[frontend/src/storm/StormApp.tsx:4436](../../../../../frontend/src/storm/StormApp.tsx#L4436)

```typescript
onPick() => void
```

В теле вызывает `pick`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `pick`

</details>

## StormApp.onComboInput

[frontend/src/storm/StormApp.tsx:4438](../../../../../frontend/src/storm/StormApp.tsx#L4438)

```typescript
onComboInput(e: ChangeEvent<HTMLInputElement>) => void
```

В теле вызывает `setState`, `updateForm`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ChangeEvent<HTMLInputElement>` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`
- `updateForm`

</details>

## StormApp.onComboFocus

[frontend/src/storm/StormApp.tsx:4442](../../../../../frontend/src/storm/StormApp.tsx#L4442)

```typescript
onComboFocus() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.onComboBlur

[frontend/src/storm/StormApp.tsx:4443](../../../../../frontend/src/storm/StormApp.tsx#L4443)

```typescript
onComboBlur() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.onComboKeyDown

[frontend/src/storm/StormApp.tsx:4444](../../../../../frontend/src/storm/StormApp.tsx#L4444)

```typescript
onComboKeyDown(e: ReactKeyboardEvent<HTMLInputElement>) => void
```

В теле вызывает `e.preventDefault`, `pick`, `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `e` | `ReactKeyboardEvent<HTMLInputElement>` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `e.preventDefault`
- `pick`
- `setState`

</details>

## StormApp.pfNav

[frontend/src/storm/StormApp.tsx:4479](../../../../../frontend/src/storm/StormApp.tsx#L4479)

```typescript
pfNav(tab: ProfileTab) => CSSProperties
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `tab` | `ProfileTab` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `CSSProperties`.

## StormApp.capNote

[frontend/src/storm/StormApp.tsx:4485](../../../../../frontend/src/storm/StormApp.tsx#L4485)

```typescript
capNote(total: number, shown: number) => ReactNode
```

В теле вызывает `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `total` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `shown` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `ReactNode`.

<details>
<summary>Прямые вызовы в теле</summary>

- `t`

</details>

## StormApp.eyebrow

[frontend/src/storm/StormApp.tsx:4492](../../../../../frontend/src/storm/StormApp.tsx#L4492)

```typescript
eyebrow(crumbs: { label: string; onClick?: () => void; muted?: boolean }[]) => ReactNode
```

В теле вызывает `crumbs.map`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `crumbs` | `{ label: string; onClick?: () => void; muted?: boolean }[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `ReactNode`.

<details>
<summary>Прямые вызовы в теле</summary>

- `crumbs.map`

</details>

## StormApp.renderProjects

[frontend/src/storm/StormApp.tsx:4511](../../../../../frontend/src/storm/StormApp.tsx#L4511)

```typescript
renderProjects() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `String`, `[ { icon: "trend-up" as const, iconColor: "var(--st-accent-2)", label: "Active", value: String(activeCount), spark: cumulativeSpark(projCreatedTimes(activeRows), ...projWindow(activeRows)), stroke: "var(--st-accent-2)", w: 111 }, { icon: "archive" as const, iconColor: "var(--st-text-3)", label: "Archived", value: String(archivedCount), spark: cumulativeSpark(projCreatedTimes(archivedRows), ...projWindow(archivedRows)), stroke: "var(--st-text-faint)", w: 111 }, { icon: "clock" as const, iconColor: "var(--st-danger)", label: "Open issues", value: String(tabProjects.reduce((s, p) => s + p.openFindings, 0)), spark: cumulativeSpark(aggOpenVulnTimes(tabProjects), ...projWindow(tabProjects)), stroke: "var(--st-danger)", w: 111 }, { icon: "star" as const, iconColor: "var(--st-accent-2)", label: "Projects", value: String(tabProjects.length), spark: cumulativeSpark(projCreatedTimes(tabProjects), ...projWindow(tabProjects)), stroke: "var(--st-accent-muted)", w: 111 }, { icon: "server" as const, iconColor: "var(--st-success)", label: "Hosts", value: String(tabProjects.reduce((s, p) => s + p.hostsCount, 0)), spark: cumulativeSpark(aggHostTimes(tabProjects), ...projWindow(tabProjects)), stroke: "var(--st-success)", w: 111 }, ].map`, `aggHostTimes`, `aggOpenVulnTimes`, `cumulativeSpark`, `projCreatedTimes`, `projRows.map`, `projWindow`; полный список ниже.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `String`
- `[ { icon: "trend-up" as const, iconColor: "var(--st-accent-2)", label: "Active", value: String(activeCount), spark: cumulativeSpark(projCreatedTimes(activeRows), ...projWindow(activeRows)), stroke: "var(--st-accent-2)", w: 111 }, { icon: "archive" as const, iconColor: "var(--st-text-3)", label: "Archived", value: String(archivedCount), spark: cumulativeSpark(projCreatedTimes(archivedRows), ...projWindow(archivedRows)), stroke: "var(--st-text-faint)", w: 111 }, { icon: "clock" as const, iconColor: "var(--st-danger)", label: "Open issues", value: String(tabProjects.reduce((s, p) => s + p.openFindings, 0)), spark: cumulativeSpark(aggOpenVulnTimes(tabProjects), ...projWindow(tabProjects)), stroke: "var(--st-danger)", w: 111 }, { icon: "star" as const, iconColor: "var(--st-accent-2)", label: "Projects", value: String(tabProjects.length), spark: cumulativeSpark(projCreatedTimes(tabProjects), ...projWindow(tabProjects)), stroke: "var(--st-accent-muted)", w: 111 }, { icon: "server" as const, iconColor: "var(--st-success)", label: "Hosts", value: String(tabProjects.reduce((s, p) => s + p.hostsCount, 0)), spark: cumulativeSpark(aggHostTimes(tabProjects), ...projWindow(tabProjects)), stroke: "var(--st-success)", w: 111 }, ].map`
- `aggHostTimes`
- `aggOpenVulnTimes`
- `cumulativeSpark`
- `projCreatedTimes`
- `projRows.map`
- `projWindow`
- `t`
- `tabProjects.reduce`

</details>

## StormApp.taskStatusVs

[frontend/src/storm/StormApp.tsx:4637](../../../../../frontend/src/storm/StormApp.tsx#L4637)

```typescript
taskStatusVs(raw: string) => VStatus | null
```

В теле вызывает `(VSTATUS_ORDER as string[]).includes`, `(raw || "").trim`, `(raw || "").trim().toLowerCase`, `(raw || "").trim().toLowerCase().replace`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `raw` | `string` | `обязательный` | Исходное значение до нормализации/разбора. |

Возвращает: `VStatus \| null`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(VSTATUS_ORDER as string[]).includes`
- `(raw || "").trim`
- `(raw || "").trim().toLowerCase`
- `(raw || "").trim().toLowerCase().replace`

</details>

## StormApp.createProjectFromTask

[frontend/src/storm/StormApp.tsx:4647](../../../../../frontend/src/storm/StormApp.tsx#L4647)

```typescript
async createProjectFromTask(task: TaskTrackerTask) => Promise<void>
```

Загружает полную карточку APPSEC и открывает чистый черновик проекта.
Переносит логин исполнителя и все версии. Поздние ответы после навигации
игнорируются; ошибка оставляет форму закрытой и показывает уведомление.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `task` | `TaskTrackerTask` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `Promise<void>`.

Явные throw в теле:

```typescript
new Error(t("Couldn't load this task"))
```

<details>
<summary>Прямые вызовы в теле</summary>

- `apiGetTask`
- `appsecMetadataFromTask`
- `detail.summary.slice`
- `emptyAppsecFields`
- `emptyProjectDraft`
- `getApiErrorMessage`
- `pushToast`
- `reloadTasks`
- `setState`
- `t`

</details>

## StormApp.renderTasks

[frontend/src/storm/StormApp.tsx:4676](../../../../../frontend/src/storm/StormApp.tsx#L4676)

```typescript
renderTasks() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `Math.max`, `Math.min`, `eyebrow`, `filtered.map`, `renderTaskDetail`, `rows.filter`, `rows.some`, `searchBox`; полный список ниже.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Math.max`
- `Math.min`
- `eyebrow`
- `filtered.map`
- `renderTaskDetail`
- `rows.filter`
- `rows.some`
- `searchBox`
- `t`

</details>

## StormApp.renderTasks.isDone

[frontend/src/storm/StormApp.tsx:4679](../../../../../frontend/src/storm/StormApp.tsx#L4679)

```typescript
isDone(task: TaskTrackerTask) => boolean
```

В теле вызывает `["paused", "на паузе"].includes`, `task.status.trim`, `task.status.trim().toLowerCase`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `task` | `TaskTrackerTask` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `boolean`.

<details>
<summary>Прямые вызовы в теле</summary>

- `["paused", "на паузе"].includes`
- `task.status.trim`
- `task.status.trim().toLowerCase`

</details>

## StormApp.renderTaskDetail

[frontend/src/storm/StormApp.tsx:4772](../../../../../frontend/src/storm/StormApp.tsx#L4772)

```typescript
renderTaskDetail() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `(d.description || "").trim`, `d.affected_versions!.map`, `eyebrow`, `fmtDateTime`, `sideRow`, `t`, `taskStatusVs`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(d.description || "").trim`
- `d.affected_versions!.map`
- `eyebrow`
- `fmtDateTime`
- `sideRow`
- `t`
- `taskStatusVs`

</details>

## StormApp.renderTaskDetail.sideRow

[frontend/src/storm/StormApp.tsx:4779](../../../../../frontend/src/storm/StormApp.tsx#L4779)

```typescript
sideRow(label: string, value: ReactNode) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `label` | `string` | `обязательный` | Текст подписи/сообщения проверки. |
| `value` | `ReactNode` | `обязательный` | Входное значение преобразования/проверки. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

## StormApp.renderTaskDetail.backToTasks

[frontend/src/storm/StormApp.tsx:4785](../../../../../frontend/src/storm/StormApp.tsx#L4785)

```typescript
backToTasks() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.renderWorkspaceMembers

[frontend/src/storm/StormApp.tsx:4837](../../../../../frontend/src/storm/StormApp.tsx#L4837)

```typescript
renderWorkspaceMembers() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `(() => { const wq = state.wsMemberQuery.trim().toLowerCase(); const filtered = state.workspaceUsers .map((u, idx) => ({ u, idx })) .filter( ({ u }) => // Вкладка: активные = не заблокированные, архив = деактивированные. (state.wsUserTab === "archived" ? u.locked : !u.locked) && (state.wsMemberRoles.length === 0 || state.wsMemberRoles.includes(u.role)) && (state.wsMemberProjectRoles.length === 0 || state.wsMemberProjectRoles.includes(u.projectRole)) && (!wq || u.name.toLowerCase().includes(wq)) ); if (filtered.length === 0) return ( <div style={{ padding: 44, textAlign: "center", color: "var(--st-text-faint)", fontSize: 14 }}> {state.wsUserTab === "archived" ? t("No deactivated members.") : t("No members match.")} </div> ); return ( <> {/* Column headers only make sense with rows — hide them when empty. */} <div style={{ display: "grid", gridTemplateColumns: "1.2fr 1.4fr 168px 72px", padding: "13px 20px", borderBottom: "1px solid var(--st-divider)", font: "700 11px Inter,sans-serif", letterSpacing: ".6px", color: "var(--st-text-faint)", textTransform: "uppercase" }}> <div>{t("Name")}</div> <div>{t("Email")}</div> <div>{t("Role")}</div> <div style={{ textAlign: "right" }}>{t("Actions")}</div> </div> {filtered.map(({ u, idx }) => ( <div key={u.key + idx} className="prow" style={{ display: "grid", gridTemplateColumns: "1.2fr 1.4fr 168px 72px", alignItems: "center", padding: "14px 20px", borderBottom: "1px solid var(--st-divider)" }}> <div style={{ display: "flex", alignItems: "center", gap: 11, minWidth: 0 }}> <UserAvatar name={u.name} src={u.id === authUser?.id ? authUser.avatar_url : u.avatarUrl} initials={avatarLetter(u.name)} size={32} fontSize={13} background={u.locked ? "var(--st-text-faint)" : "var(--st-accent)"} /> <span style={{ font: "600 13.5px Inter,sans-serif", color: "var(--st-text)" }}>{u.name}</span> </div> <div className="mono" style={{ fontSize: 12.5, color: "var(--st-text-2)", overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>{u.email}</div> <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}> <span style={{ font: "700 10px Inter,sans-serif", textTransform: "uppercase", letterSpacing: ".5px", borderRadius: 6, padding: "3px 9px", background: WS_ROLE[u.role].bg, color: WS_ROLE[u.role].color }}>{t(WS_ROLE_LABEL[u.role])}</span> <span style={{ font: "700 10px Inter,sans-serif", textTransform: "uppercase", letterSpacing: ".5px", borderRadius: 6, padding: "3px 9px", background: ROLE[u.projectRole].bg, color: ROLE[u.projectRole].color }}>{u.projectRole}</span> </div> <div style={{ display: "flex", justifyContent: "flex-end", gap: 2 }}> <Tip label={t("Edit")}><div className="actbtn" onClick={() => openWSUserEditor("edit", idx)}><Icon name="edit" size={15} /></div></Tip> {u.locked ? ( <Tip label={t("Reactivate user")}><div className="actbtn" title={t("Reactivate user")} onClick={() => reactivateUser(idx)}><Icon name="unlock" size={15} /></div></Tip> ) : ( <Tip label={t("Block user")}><div className="actbtn del" title={t("Block user")} onClick={() => askDeleteWSUser(idx)}><Icon name="trash" size={15} /></div></Tip> )} </div> </div> ))} </> ); })`, `([{ label: "Admin", v: "admin" as const }, { label: "User", v: "user" as const }]).map`, `([{ label: "Lead", v: "lead" as const }, { label: "Pentester", v: "pentester" as const }]).map`, `eyebrow`, `state.pendingInvites.map`, `state.workspaceUsers.filter`, `t`, `vfPill`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(() => { const wq = state.wsMemberQuery.trim().toLowerCase(); const filtered = state.workspaceUsers .map((u, idx) => ({ u, idx })) .filter( ({ u }) => // Вкладка: активные = не заблокированные, архив = деактивированные. (state.wsUserTab === "archived" ? u.locked : !u.locked) && (state.wsMemberRoles.length === 0 || state.wsMemberRoles.includes(u.role)) && (state.wsMemberProjectRoles.length === 0 || state.wsMemberProjectRoles.includes(u.projectRole)) && (!wq || u.name.toLowerCase().includes(wq)) ); if (filtered.length === 0) return ( <div style={{ padding: 44, textAlign: "center", color: "var(--st-text-faint)", fontSize: 14 }}> {state.wsUserTab === "archived" ? t("No deactivated members.") : t("No members match.")} </div> ); return ( <> {/* Column headers only make sense with rows — hide them when empty. */} <div style={{ display: "grid", gridTemplateColumns: "1.2fr 1.4fr 168px 72px", padding: "13px 20px", borderBottom: "1px solid var(--st-divider)", font: "700 11px Inter,sans-serif", letterSpacing: ".6px", color: "var(--st-text-faint)", textTransform: "uppercase" }}> <div>{t("Name")}</div> <div>{t("Email")}</div> <div>{t("Role")}</div> <div style={{ textAlign: "right" }}>{t("Actions")}</div> </div> {filtered.map(({ u, idx }) => ( <div key={u.key + idx} className="prow" style={{ display: "grid", gridTemplateColumns: "1.2fr 1.4fr 168px 72px", alignItems: "center", padding: "14px 20px", borderBottom: "1px solid var(--st-divider)" }}> <div style={{ display: "flex", alignItems: "center", gap: 11, minWidth: 0 }}> <UserAvatar name={u.name} src={u.id === authUser?.id ? authUser.avatar_url : u.avatarUrl} initials={avatarLetter(u.name)} size={32} fontSize={13} background={u.locked ? "var(--st-text-faint)" : "var(--st-accent)"} /> <span style={{ font: "600 13.5px Inter,sans-serif", color: "var(--st-text)" }}>{u.name}</span> </div> <div className="mono" style={{ fontSize: 12.5, color: "var(--st-text-2)", overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>{u.email}</div> <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}> <span style={{ font: "700 10px Inter,sans-serif", textTransform: "uppercase", letterSpacing: ".5px", borderRadius: 6, padding: "3px 9px", background: WS_ROLE[u.role].bg, color: WS_ROLE[u.role].color }}>{t(WS_ROLE_LABEL[u.role])}</span> <span style={{ font: "700 10px Inter,sans-serif", textTransform: "uppercase", letterSpacing: ".5px", borderRadius: 6, padding: "3px 9px", background: ROLE[u.projectRole].bg, color: ROLE[u.projectRole].color }}>{u.projectRole}</span> </div> <div style={{ display: "flex", justifyContent: "flex-end", gap: 2 }}> <Tip label={t("Edit")}><div className="actbtn" onClick={() => openWSUserEditor("edit", idx)}><Icon name="edit" size={15} /></div></Tip> {u.locked ? ( <Tip label={t("Reactivate user")}><div className="actbtn" title={t("Reactivate user")} onClick={() => reactivateUser(idx)}><Icon name="unlock" size={15} /></div></Tip> ) : ( <Tip label={t("Block user")}><div className="actbtn del" title={t("Block user")} onClick={() => askDeleteWSUser(idx)}><Icon name="trash" size={15} /></div></Tip> )} </div> </div> ))} </> ); })`
- `([{ label: "Admin", v: "admin" as const }, { label: "User", v: "user" as const }]).map`
- `([{ label: "Lead", v: "lead" as const }, { label: "Pentester", v: "pentester" as const }]).map`
- `eyebrow`
- `state.pendingInvites.map`
- `state.workspaceUsers.filter`
- `t`
- `vfPill`

</details>

## StormApp.tabItem

[frontend/src/storm/StormApp.tsx:4968](../../../../../frontend/src/storm/StormApp.tsx#L4968)

```typescript
tabItem(label: string, icon: Parameters<typeof Icon>[0]["name"], st: { active: boolean }, onClick: () => void, badge?: { text: string; color: string; bg: string }, extra?: ReactNode) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `label` | `string` | `обязательный` | Текст подписи/сообщения проверки. |
| `icon` | `Parameters<typeof Icon>[0]["name"]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `st` | `{ active: boolean }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `onClick` | `() => void` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `badge` | `{ text: string; color: string; bg: string }` | `undefined (optional)` | Определяется именем/типом и контрактом вызывающего кода. |
| `extra` | `ReactNode` | `undefined (optional)` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

## StormApp.renderDetail

[frontend/src/storm/StormApp.tsx:4977](../../../../../frontend/src/storm/StormApp.tsx#L4977)

```typescript
renderDetail() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `([ { v: "hosts" as const, icon: "server" as const, label: "Hosts", count: hosts.length }, { v: "ips" as const, icon: "card" as const, label: "IPs", count: ipsRows.length }, { v: "endpoints" as const, icon: "link" as const, label: "Endpoints", count: endpointTotal }, { v: "js" as const, icon: "doc" as const, label: "JS", count: jsFiles.length }, ]).map`, `String`, `canExportFinding`, `crumbLeaf.split`, `crumbLeaf.split(" / ").map`, `d.vulns.find`, `findingExportHint`, `isFarmJobInFlight`; полный список ниже.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `([ { v: "hosts" as const, icon: "server" as const, label: "Hosts", count: hosts.length }, { v: "ips" as const, icon: "card" as const, label: "IPs", count: ipsRows.length }, { v: "endpoints" as const, icon: "link" as const, label: "Endpoints", count: endpointTotal }, { v: "js" as const, icon: "doc" as const, label: "JS", count: jsFiles.length }, ]).map`
- `String`
- `canExportFinding`
- `crumbLeaf.split`
- `crumbLeaf.split(" / ").map`
- `d.vulns.find`
- `findingExportHint`
- `isFarmJobInFlight`
- `renderActivity`
- `renderCreds`
- `renderMembers`
- `renderNoAccessPage`
- `renderNoteEditor`
- `renderNoteViewer`
- `renderNotes`
- `renderOverview`
- `renderRecon`
- `renderVulns`
- `t`
- `tabItem`

</details>

## StormApp.renderNoAccess

[frontend/src/storm/StormApp.tsx:5186](../../../../../frontend/src/storm/StormApp.tsx#L5186)

```typescript
renderNoAccess(message: string) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `message` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `t`

</details>

## StormApp.renderNoAccessPage

[frontend/src/storm/StormApp.tsx:5201](../../../../../frontend/src/storm/StormApp.tsx#L5201)

```typescript
renderNoAccessPage(message: string = NO_ACCESS_PROJECT) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `message` | `string` | `NO_ACCESS_PROJECT` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `t`

</details>

## StormApp.renderOverview

[frontend/src/storm/StormApp.tsx:5220](../../../../../frontend/src/storm/StormApp.tsx#L5220)

```typescript
renderOverview() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `(() => { // Cumulative sparklines over the engagement window — each add pushes the // line up. Open vulns / my findings chart the creation time of the very // findings that make up the shown count, so the curve lands on that total. const wStart = Date.parse(projRow?.startISO ?? ""); const wEnd = Date.parse(projRow?.endISO ?? ""); const openVulns = d.vulns.filter((v) => (VSTATUS_OPEN as readonly string[]).includes(v.status)); const myVulns = d.vulns.filter((v) => v.author === me); return [ { icon: "globe" as const, color: "var(--st-accent-2)", label: "Hosts", value: hosts.length, spark: cumulativeSpark(hosts.map((h) => h.created), wStart, wEnd), stroke: "var(--st-accent-2)", onClick: () => setSection("hosts") }, { icon: "alert-triangle" as const, color: "var(--st-danger)", label: "Open vulns", value: openVulnCount, spark: cumulativeSpark(openVulns.map((v) => v.created), wStart, wEnd), stroke: "var(--st-danger)", onClick: goToOpenVulns }, { icon: "star" as const, color: "var(--st-purple)", label: "My findings", value: myFindingsCount, spark: cumulativeSpark(myVulns.map((v) => v.created), wStart, wEnd), stroke: "var(--st-purple)", onClick: goToMyFindings }, ]; })`, `(() => { // Cumulative sparklines over the engagement window — each add pushes the // line up. Open vulns / my findings chart the creation time of the very // findings that make up the shown count, so the curve lands on that total. const wStart = Date.parse(projRow?.startISO ?? ""); const wEnd = Date.parse(projRow?.endISO ?? ""); const openVulns = d.vulns.filter((v) => (VSTATUS_OPEN as readonly string[]).includes(v.status)); const myVulns = d.vulns.filter((v) => v.author === me); return [ { icon: "globe" as const, color: "var(--st-accent-2)", label: "Hosts", value: hosts.length, spark: cumulativeSpark(hosts.map((h) => h.created), wStart, wEnd), stroke: "var(--st-accent-2)", onClick: () => setSection("hosts") }, { icon: "alert-triangle" as const, color: "var(--st-danger)", label: "Open vulns", value: openVulnCount, spark: cumulativeSpark(openVulns.map((v) => v.created), wStart, wEnd), stroke: "var(--st-danger)", onClick: goToOpenVulns }, { icon: "star" as const, color: "var(--st-purple)", label: "My findings", value: myFindingsCount, spark: cumulativeSpark(myVulns.map((v) => v.created), wStart, wEnd), stroke: "var(--st-purple)", onClick: goToMyFindings }, ]; })().map`, `d.members.map`, `sevBars.map`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(() => { // Cumulative sparklines over the engagement window — each add pushes the // line up. Open vulns / my findings chart the creation time of the very // findings that make up the shown count, so the curve lands on that total. const wStart = Date.parse(projRow?.startISO ?? ""); const wEnd = Date.parse(projRow?.endISO ?? ""); const openVulns = d.vulns.filter((v) => (VSTATUS_OPEN as readonly string[]).includes(v.status)); const myVulns = d.vulns.filter((v) => v.author === me); return [ { icon: "globe" as const, color: "var(--st-accent-2)", label: "Hosts", value: hosts.length, spark: cumulativeSpark(hosts.map((h) => h.created), wStart, wEnd), stroke: "var(--st-accent-2)", onClick: () => setSection("hosts") }, { icon: "alert-triangle" as const, color: "var(--st-danger)", label: "Open vulns", value: openVulnCount, spark: cumulativeSpark(openVulns.map((v) => v.created), wStart, wEnd), stroke: "var(--st-danger)", onClick: goToOpenVulns }, { icon: "star" as const, color: "var(--st-purple)", label: "My findings", value: myFindingsCount, spark: cumulativeSpark(myVulns.map((v) => v.created), wStart, wEnd), stroke: "var(--st-purple)", onClick: goToMyFindings }, ]; })`
- `(() => { // Cumulative sparklines over the engagement window — each add pushes the // line up. Open vulns / my findings chart the creation time of the very // findings that make up the shown count, so the curve lands on that total. const wStart = Date.parse(projRow?.startISO ?? ""); const wEnd = Date.parse(projRow?.endISO ?? ""); const openVulns = d.vulns.filter((v) => (VSTATUS_OPEN as readonly string[]).includes(v.status)); const myVulns = d.vulns.filter((v) => v.author === me); return [ { icon: "globe" as const, color: "var(--st-accent-2)", label: "Hosts", value: hosts.length, spark: cumulativeSpark(hosts.map((h) => h.created), wStart, wEnd), stroke: "var(--st-accent-2)", onClick: () => setSection("hosts") }, { icon: "alert-triangle" as const, color: "var(--st-danger)", label: "Open vulns", value: openVulnCount, spark: cumulativeSpark(openVulns.map((v) => v.created), wStart, wEnd), stroke: "var(--st-danger)", onClick: goToOpenVulns }, { icon: "star" as const, color: "var(--st-purple)", label: "My findings", value: myFindingsCount, spark: cumulativeSpark(myVulns.map((v) => v.created), wStart, wEnd), stroke: "var(--st-purple)", onClick: goToMyFindings }, ]; })().map`
- `d.members.map`
- `sevBars.map`
- `t`

</details>

## StormApp.renderOverview.onClick

[frontend/src/storm/StormApp.tsx:5247](../../../../../frontend/src/storm/StormApp.tsx#L5247)

```typescript
onClick() => void
```

В теле вызывает `setSection`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setSection`

</details>

## StormApp.portPills

[frontend/src/storm/StormApp.tsx:5307](../../../../../frontend/src/storm/StormApp.tsx#L5307)

```typescript
portPills(ports: Host["ports"], hostDown = false) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `portPillsOf`, `portPillsOf(ports).map`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `ports` | `Host["ports"]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `hostDown` | `boolean` | `false` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `portPillsOf`
- `portPillsOf(ports).map`
- `t`

</details>

## StormApp.hostnamePills

[frontend/src/storm/StormApp.tsx:5335](../../../../../frontend/src/storm/StormApp.tsx#L5335)

```typescript
hostnamePills(names: { hostname: string; source: string; confirmed: boolean }[]) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `names.map`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `names` | `{ hostname: string; source: string; confirmed: boolean }[]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `names.map`

</details>

## StormApp.renderImportPage

[frontend/src/storm/StormApp.tsx:5368](../../../../../frontend/src/storm/StormApp.tsx#L5368)

```typescript
renderImportPage(cfg: { title: string; backLabel: string; pasteLabel: string; placeholder: string; previewPlaceholder: string; raw: string; preview: string; busy: boolean; submitLabel?: string; busyLabel?: string; onRaw: (v: string) => void; onPreview: (v: string) => void; onCancel: () => void; onSubmit: () => void; }) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `cfg.preview.split`, `cfg.preview.split(/\r?\n/).filter`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `cfg` | `{ title: string; backLabel: string; pasteLabel: string; placeholder: string; previewPlaceholder: string; raw: string; preview: string; busy: boolean; submitLabel?: string; busyLabel?: string; onRaw: (v: string) => void; onPreview: (v: string) => void; onCancel: () => void; onSubmit: () => void; }` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `cfg.preview.split`
- `cfg.preview.split(/\r?\n/).filter`
- `t`

</details>

## StormApp.renderHostImport

[frontend/src/storm/StormApp.tsx:5414](../../../../../frontend/src/storm/StormApp.tsx#L5414)

```typescript
renderHostImport() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `renderImportPage`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `renderImportPage`
- `t`

</details>

## StormApp.renderHostImport.onRaw

[frontend/src/storm/StormApp.tsx:5424](../../../../../frontend/src/storm/StormApp.tsx#L5424)

```typescript
onRaw(v) => void
```

В теле вызывает `normalizeHostList`, `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `normalizeHostList`
- `setState`

</details>

## StormApp.renderHostImport.onPreview

[frontend/src/storm/StormApp.tsx:5425](../../../../../frontend/src/storm/StormApp.tsx#L5425)

```typescript
onPreview(v) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.renderHostImport.onSubmit

[frontend/src/storm/StormApp.tsx:5427](../../../../../frontend/src/storm/StormApp.tsx#L5427)

```typescript
onSubmit() => Promise<void>
```

В теле вызывает `submitAssetImport`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `submitAssetImport`

</details>

## StormApp.renderIpImport

[frontend/src/storm/StormApp.tsx:5430](../../../../../frontend/src/storm/StormApp.tsx#L5430)

```typescript
renderIpImport() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `renderImportPage`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `renderImportPage`
- `t`

</details>

## StormApp.renderIpImport.onRaw

[frontend/src/storm/StormApp.tsx:5440](../../../../../frontend/src/storm/StormApp.tsx#L5440)

```typescript
onRaw(v) => void
```

В теле вызывает `normalizeHostList`, `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `normalizeHostList`
- `setState`

</details>

## StormApp.renderIpImport.onPreview

[frontend/src/storm/StormApp.tsx:5441](../../../../../frontend/src/storm/StormApp.tsx#L5441)

```typescript
onPreview(v) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.renderIpImport.onSubmit

[frontend/src/storm/StormApp.tsx:5443](../../../../../frontend/src/storm/StormApp.tsx#L5443)

```typescript
onSubmit() => Promise<void>
```

В теле вызывает `submitAssetImport`.

Возвращает: `Promise<void>`.

<details>
<summary>Прямые вызовы в теле</summary>

- `submitAssetImport`

</details>

## StormApp.renderEpImport

[frontend/src/storm/StormApp.tsx:5446](../../../../../frontend/src/storm/StormApp.tsx#L5446)

```typescript
renderEpImport() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `renderImportPage`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `renderImportPage`
- `t`

</details>

## StormApp.renderEpImport.onRaw

[frontend/src/storm/StormApp.tsx:5458](../../../../../frontend/src/storm/StormApp.tsx#L5458)

```typescript
onRaw(v) => void
```

В теле вызывает `normalizeEpList`, `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `normalizeEpList`
- `setState`

</details>

## StormApp.renderEpImport.onPreview

[frontend/src/storm/StormApp.tsx:5459](../../../../../frontend/src/storm/StormApp.tsx#L5459)

```typescript
onPreview(v) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.searchBox

[frontend/src/storm/StormApp.tsx:5464](../../../../../frontend/src/storm/StormApp.tsx#L5464)

```typescript
searchBox(placeholder: string, value: string, onChange: (v: string) => void, width: number | string = 280) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `placeholder` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `value` | `string` | `обязательный` | Входное значение преобразования/проверки. |
| `onChange` | `(v: string) => void` | `обязательный` | Callback изменения значения редактора/контрола. |
| `width` | `number \| string` | `280` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

## StormApp.filterPill

[frontend/src/storm/StormApp.tsx:5471](../../../../../frontend/src/storm/StormApp.tsx#L5471)

```typescript
filterPill(label: string, on: boolean, onClick: () => void) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `vfPill`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `label` | `string` | `обязательный` | Текст подписи/сообщения проверки. |
| `on` | `boolean` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `onClick` | `() => void` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `vfPill`

</details>

## StormApp.reconFilterRow

[frontend/src/storm/StormApp.tsx:5478](../../../../../frontend/src/storm/StormApp.tsx#L5478)

```typescript
reconFilterRow(view: ReconView) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `STATUS_FILTER_KEYS.map`, `STORM_METHODS.map`, `filterPill`, `searchBox`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `view` | `ReconView` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `STATUS_FILTER_KEYS.map`
- `STORM_METHODS.map`
- `filterPill`
- `searchBox`
- `t`

</details>

## StormApp.renderExport

[frontend/src/storm/StormApp.tsx:5544](../../../../../frontend/src/storm/StormApp.tsx#L5544)

```typescript
renderExport() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `exportLinesFor`, `exportLinesFor(scope).filter`, `exportTextLines`, `filterPill`, `left.join`, `reconFilterRow`, `scope.startsWith`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `exportLinesFor`
- `exportLinesFor(scope).filter`
- `exportTextLines`
- `filterPill`
- `left.join`
- `reconFilterRow`
- `scope.startsWith`
- `t`

</details>

## StormApp.renderJsScanSetup

[frontend/src/storm/StormApp.tsx:5606](../../../../../frontend/src/storm/StormApp.tsx#L5606)

```typescript
renderJsScanSetup() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `exportTextLines`, `found.join`, `jsScanDomains`, `jsScanDomains().filter`, `reconFilterRow`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `exportTextLines`
- `found.join`
- `jsScanDomains`
- `jsScanDomains().filter`
- `reconFilterRow`
- `t`

</details>

## StormApp.renderJsHostDetail

[frontend/src/storm/StormApp.tsx:5651](../../../../../frontend/src/storm/StormApp.tsx#L5651)

```typescript
renderJsHostDetail(host: string) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

"All files of one host" page — aggregates its files, secrets and paths.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `host` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `[...new Set(files.flatMap((f) => f.endpoints))].sort`
- `allPaths.map`
- `allSecrets.map`
- `files.flatMap`
- `files.map`
- `files.reduce`
- `jsFiles.filter`
- `kb`
- `t`

</details>

## StormApp.renderJsFileDetail

[frontend/src/storm/StormApp.tsx:5740](../../../../../frontend/src/storm/StormApp.tsx#L5740)

```typescript
renderJsFileDetail(f: JsFileEntry) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

One JS file's card — its secrets table and paths list, with Export.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `f` | `JsFileEntry` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `f.endpoints.map`
- `f.secrets.map`
- `fileBase`
- `kb`
- `t`

</details>

## StormApp.renderRecon

[frontend/src/storm/StormApp.tsx:5804](../../../../../frontend/src/storm/StormApp.tsx#L5804)

```typescript
renderRecon() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `Math.min`, `capNote`, `endpointGroups.slice`, `endpointGroups.slice(0, LIST_CAP).map`, `hostsList.slice`, `hostsList.slice(0, LIST_CAP).map`, `ipsRows.slice`, `ipsRows.slice(0, LIST_CAP).map`; полный список ниже.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `Math.min`
- `capNote`
- `endpointGroups.slice`
- `endpointGroups.slice(0, LIST_CAP).map`
- `hostsList.slice`
- `hostsList.slice(0, LIST_CAP).map`
- `ipsRows.slice`
- `ipsRows.slice(0, LIST_CAP).map`
- `jsGroups.slice`
- `jsGroups.slice(0, LIST_CAP).map`
- `reconFilterRow`
- `renderEpImport`
- `renderExport`
- `renderHostDetail`
- `renderHostImport`
- `renderIpDetail`
- `renderIpImport`
- `renderJsFileDetail`
- `renderJsHostDetail`
- `renderJsScanSetup`
- `t`

</details>

## StormApp.renderHostDetail

[frontend/src/storm/StormApp.tsx:6036](../../../../../frontend/src/storm/StormApp.tsx#L6036)

```typescript
renderHostDetail(h: Host) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `h.endpoints.slice`, `h.endpoints.slice(0, EP_GROUP_CAP).map`, `h.ips.map`, `h.ports.map`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `h` | `Host` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `h.endpoints.slice`
- `h.endpoints.slice(0, EP_GROUP_CAP).map`
- `h.ips.map`
- `h.ports.map`
- `t`

</details>

## StormApp.renderIpDetail

[frontend/src/storm/StormApp.tsx:6116](../../../../../frontend/src/storm/StormApp.tsx#L6116)

```typescript
renderIpDetail(row: (typeof ipsRows)[number]) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `hostnamePills`, `row.names.map`, `row.names.map((n) => n.hostname).join`, `row.ports.map`, `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `row` | `(typeof ipsRows)[number]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `hostnamePills`
- `row.names.map`
- `row.names.map((n) => n.hostname).join`
- `row.ports.map`
- `t`

</details>

## StormApp.renderVulns

[frontend/src/storm/StormApp.tsx:6171](../../../../../frontend/src/storm/StormApp.tsx#L6171)

```typescript
renderVulns() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `(["critical", "high", "medium", "low", "info", "unrealized"] as Severity[]).map`, `Math.min`, `VSTATUS_FILTER.map`, `capNote`, `filterPill`, `renderVulnDetail`, `searchBox`, `t`; полный список ниже.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(["critical", "high", "medium", "low", "info", "unrealized"] as Severity[]).map`
- `Math.min`
- `VSTATUS_FILTER.map`
- `capNote`
- `filterPill`
- `renderVulnDetail`
- `searchBox`
- `t`
- `vulns.slice`
- `vulns.slice(0, LIST_CAP).map`

</details>

## StormApp.renderVulnDetail

[frontend/src/storm/StormApp.tsx:6233](../../../../../frontend/src/storm/StormApp.tsx#L6233)

```typescript
renderVulnDetail() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `(vd.host || "").trim`, `(vd.host || "").trim().toLowerCase`, `(vd.stepsList ?? []).map`, `Math.max`, `Math.min`, `VSTATUS_ORDER.map`, `d.vulns.find`, `hosts .map`; полный список ниже.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `(vd.host || "").trim`
- `(vd.host || "").trim().toLowerCase`
- `(vd.stepsList ?? []).map`
- `Math.max`
- `Math.min`
- `VSTATUS_ORDER.map`
- `d.vulns.find`
- `hosts .map`
- `hosts .map((h) => h.host) .flatMap`
- `hosts .map((h) => h.host) .flatMap((hn) => { if (!vdHostQ) return [{ v: hn, rank: 0 }]; if (hn.toLowerCase().startsWith(vdHostQ)) return [{ v: hn, rank: 0 }]; if (hn.toLowerCase().includes(vdHostQ)) return [{ v: hn, rank: 1 }]; return [] as { v: string; rank: number }[]; }) .sort`
- `hosts .map((h) => h.host) .flatMap((hn) => { if (!vdHostQ) return [{ v: hn, rank: 0 }]; if (hn.toLowerCase().startsWith(vdHostQ)) return [{ v: hn, rank: 0 }]; if (hn.toLowerCase().includes(vdHostQ)) return [{ v: hn, rank: 1 }]; return [] as { v: string; rank: number }[]; }) .sort((a, b) => a.rank - b.rank) .slice`
- `hosts .map((h) => h.host) .flatMap((hn) => { if (!vdHostQ) return [{ v: hn, rank: 0 }]; if (hn.toLowerCase().startsWith(vdHostQ)) return [{ v: hn, rank: 0 }]; if (hn.toLowerCase().includes(vdHostQ)) return [{ v: hn, rank: 1 }]; return [] as { v: string; rank: number }[]; }) .sort((a, b) => a.rank - b.rank) .slice(0, COMBO_MAX) .map`
- `relTime`
- `state.vulnFiles.map`
- `t`
- `vdHostSuggestions.map`

</details>

## StormApp.renderVulnDetail.vdHostPick

[frontend/src/storm/StormApp.tsx:6251](../../../../../frontend/src/storm/StormApp.tsx#L6251)

```typescript
vdHostPick(v: string) => void
```

В теле вызывает `setState`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `v` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.notePreview

[frontend/src/storm/StormApp.tsx:6433](../../../../../frontend/src/storm/StormApp.tsx#L6433)

```typescript
notePreview(md: string) => string
```

First non-empty line of the body, with Markdown syntax stripped — the card preview.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `md` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string`.

<details>
<summary>Прямые вызовы в теле</summary>

- `line .replace`
- `line .replace(/^#{1,6}\s+/, "") .replace`
- `line .replace(/^#{1,6}\s+/, "") .replace(/^\s*[-*]\s+/, "") .replace`
- `line .replace(/^#{1,6}\s+/, "") .replace(/^\s*[-*]\s+/, "") .replace(/\*\*([^*]+)\*\*/g, "$1") .replace`
- `line .replace(/^#{1,6}\s+/, "") .replace(/^\s*[-*]\s+/, "") .replace(/\*\*([^*]+)\*\*/g, "$1") .replace(/\*([^*]+)\*/g, "$1") .replace`
- `line .replace(/^#{1,6}\s+/, "") .replace(/^\s*[-*]\s+/, "") .replace(/\*\*([^*]+)\*\*/g, "$1") .replace(/\*([^*]+)\*/g, "$1") .replace(/`([^`]+)`/g, "$1") .replace`
- `md.replace`
- `md.replace(/\r/g, "").split`
- `md.replace(/\r/g, "").split("\n").map`
- `md.replace(/\r/g, "").split("\n").map((l) => l.trim()).find`

</details>

## StormApp.renderCreds

[frontend/src/storm/StormApp.tsx:6455](../../../../../frontend/src/storm/StormApp.tsx#L6455)

```typescript
renderCreds() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `d.creds.map`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `d.creds.map`
- `t`

</details>

## StormApp.renderNotes

[frontend/src/storm/StormApp.tsx:6515](../../../../../frontend/src/storm/StormApp.tsx#L6515)

```typescript
renderNotes() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `d.notes.map`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `d.notes.map`
- `t`

</details>

## StormApp.renderNoteViewer

[frontend/src/storm/StormApp.tsx:6543](../../../../../frontend/src/storm/StormApp.tsx#L6543)

```typescript
renderNoteViewer() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `d.notes.findIndex`, `renderMarkdown`, `renderNoAccess`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `d.notes.findIndex`
- `renderMarkdown`
- `renderNoAccess`
- `t`

</details>

## StormApp.renderNoteEditor

[frontend/src/storm/StormApp.tsx:6589](../../../../../frontend/src/storm/StormApp.tsx#L6589)

```typescript
renderNoteEditor() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `d.notes.find`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `d.notes.find`
- `t`

</details>

## StormApp.renderMembers

[frontend/src/storm/StormApp.tsx:6631](../../../../../frontend/src/storm/StormApp.tsx#L6631)

```typescript
renderMembers() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `([{ label: "Lead", v: "lead" as const }, { label: "Pentester", v: "pentester" as const }]).map`, `d.members .map`, `d.members .map((m, idx) => ({ m, idx })) .filter`, `filtered.map`, `state.memberQuery.trim`, `state.memberQuery.trim().toLowerCase`, `t`, `vfPill`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `([{ label: "Lead", v: "lead" as const }, { label: "Pentester", v: "pentester" as const }]).map`
- `d.members .map`
- `d.members .map((m, idx) => ({ m, idx })) .filter`
- `filtered.map`
- `state.memberQuery.trim`
- `state.memberQuery.trim().toLowerCase`
- `t`
- `vfPill`

</details>

## StormApp.resolveActivityName

[frontend/src/storm/StormApp.tsx:6678](../../../../../frontend/src/storm/StormApp.tsx#L6678)

```typescript
resolveActivityName(type, id) => string | null
```

В теле вызывает `d.notes.find`, `d.vulns.find`, `h.endpoints.find`, `hosts.find`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `type` | `string \| null` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `id` | `number \| null` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `string \| null`.

<details>
<summary>Прямые вызовы в теле</summary>

- `d.notes.find`
- `d.vulns.find`
- `h.endpoints.find`
- `hosts.find`

</details>

## StormApp.activityLineRow

[frontend/src/storm/StormApp.tsx:6699](../../../../../frontend/src/storm/StormApp.tsx#L6699)

```typescript
activityLineRow(l: ActivityLine, tone: ActTone) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

One line of the dark event panel: + text [SEVERITY].

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `l` | `ActivityLine` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `tone` | `ActTone` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

## StormApp.renderActivity

[frontend/src/storm/StormApp.tsx:6721](../../../../../frontend/src/storm/StormApp.tsx#L6721)

```typescript
renderActivity() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `groups.map`, `renderNoAccess`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `groups.map`
- `renderNoAccess`
- `t`

</details>

## StormApp.renderProfile

[frontend/src/storm/StormApp.tsx:6782](../../../../../frontend/src/storm/StormApp.tsx#L6782)

```typescript
renderProfile() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `eyebrow`, `meAvatar`, `pfNav`, `renderProfileAccount`, `renderProfileApi`, `renderProfileCustomizing`, `renderProfileSecurity`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `eyebrow`
- `meAvatar`
- `pfNav`
- `renderProfileAccount`
- `renderProfileApi`
- `renderProfileCustomizing`
- `renderProfileSecurity`
- `t`

</details>

## StormApp.cardHeader

[frontend/src/storm/StormApp.tsx:6818](../../../../../frontend/src/storm/StormApp.tsx#L6818)

```typescript
cardHeader(icon: Parameters<typeof Icon>[0]["name"], title: string, sub: string, right?: ReactNode) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `icon` | `Parameters<typeof Icon>[0]["name"]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `title` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `sub` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `right` | `ReactNode` | `undefined (optional)` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `t`

</details>

## StormApp.renderProfileAccount

[frontend/src/storm/StormApp.tsx:6828](../../../../../frontend/src/storm/StormApp.tsx#L6828)

```typescript
renderProfileAccount() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `String`, `[ { label: "Username", value: me, mono: true, color: "var(--st-text)" }, { label: "Email", value: meEmail, mono: true, color: "var(--st-text)", small: true }, { label: "Role", value: meRoleLabel, mono: false, color: "var(--st-accent)" }, { label: "User ID", value: String(meId), mono: true, color: "var(--st-accent-2)", last: true }, ].map`, `cardHeader`, `meAvatar`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `String`
- `[ { label: "Username", value: me, mono: true, color: "var(--st-text)" }, { label: "Email", value: meEmail, mono: true, color: "var(--st-text)", small: true }, { label: "Role", value: meRoleLabel, mono: false, color: "var(--st-accent)" }, { label: "User ID", value: String(meId), mono: true, color: "var(--st-accent-2)", last: true }, ].map`
- `cardHeader`
- `meAvatar`
- `t`

</details>

## StormApp.renderProfileCustomizing

[frontend/src/storm/StormApp.tsx:6876](../../../../../frontend/src/storm/StormApp.tsx#L6876)

```typescript
renderProfileCustomizing() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `cardHeader`, `t`, `tile`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `cardHeader`
- `t`
- `tile`

</details>

## StormApp.renderProfileCustomizing.tile

[frontend/src/storm/StormApp.tsx:6878](../../../../../frontend/src/storm/StormApp.tsx#L6878)

```typescript
tile(key: string, active: boolean, onClick: () => void, icon: Parameters<typeof Icon>[0]["name"], title: string, desc: string) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `key` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `active` | `boolean` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `onClick` | `() => void` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `icon` | `Parameters<typeof Icon>[0]["name"]` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `title` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `desc` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

## StormApp.renderProfileSecurity

[frontend/src/storm/StormApp.tsx:6930](../../../../../frontend/src/storm/StormApp.tsx#L6930)

```typescript
renderProfileSecurity() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `cardHeader`, `state.twoFACode.trim`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `cardHeader`
- `state.twoFACode.trim`
- `t`

</details>

## StormApp.renderProfileApi

[frontend/src/storm/StormApp.tsx:7003](../../../../../frontend/src/storm/StormApp.tsx#L7003)

```typescript
renderProfileApi() => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `state.apiKeys.map`, `t`.

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `state.apiKeys.map`
- `t`

</details>

## StormApp.modalShell

[frontend/src/storm/StormApp.tsx:7034](../../../../../frontend/src/storm/StormApp.tsx#L7034)

```typescript
modalShell(open: boolean, onClose: () => void, zIndex: number, width: number, children: ReactNode, layoutClass = "") => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

Преобразование/вычисление в теле функции; тип результата и параметры приведены ниже, точное выражение доступно по ссылке на исходник.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `open` | `boolean` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `onClose` | `() => void` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `zIndex` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `width` | `number` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `children` | `ReactNode` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `layoutClass` | `string` | `""` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

## StormApp.modalFooter

[frontend/src/storm/StormApp.tsx:7042](../../../../../frontend/src/storm/StormApp.tsx#L7042)

```typescript
modalFooter(onCancel: () => void, onSave: () => void, saveLabel: string, saveBg = "var(--st-accent-2)", disabled = false) => import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element
```

В теле вызывает `t`.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `onCancel` | `() => void` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `onSave` | `() => void` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `saveLabel` | `string` | `обязательный` | Определяется именем/типом и контрактом вызывающего кода. |
| `saveBg` | `string` | `"var(--st-accent-2)"` | Определяется именем/типом и контрактом вызывающего кода. |
| `disabled` | `boolean` | `false` | Определяется именем/типом и контрактом вызывающего кода. |

Возвращает: `import("/Users/nkolomiika/Cursor Projects/SberPCF/frontend/node_modules/@types/react/index").JSX.Element`.

<details>
<summary>Прямые вызовы в теле</summary>

- `t`

</details>

## StormApp.onClick

[frontend/src/storm/StormApp.tsx:7102](../../../../../frontend/src/storm/StormApp.tsx#L7102)

```typescript
onClick() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.onClick

[frontend/src/storm/StormApp.tsx:7103](../../../../../frontend/src/storm/StormApp.tsx#L7103)

```typescript
onClick() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>

## StormApp.close

[frontend/src/storm/StormApp.tsx:7323](../../../../../frontend/src/storm/StormApp.tsx#L7323)

```typescript
close() => void
```

В теле вызывает `setState`.

Возвращает: `void`.

<details>
<summary>Прямые вызовы в теле</summary>

- `setState`

</details>
