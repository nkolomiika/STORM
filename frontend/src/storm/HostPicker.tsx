import { useId, useState } from "react";
import { t } from "./i18n";

/** Выбор адреса проекта с поиском и свободным вводом нового хоста или IP. */
export function HostPicker({ value, onChange, hosts, label, autoFocus = false }: {
  value: string; onChange: (value: string) => void; hosts: string[]; label: string; autoFocus?: boolean;
}) {
  const id = useId();
  const [open, setOpen] = useState(false);
  const [filter, setFilter] = useState("");
  const [active, setActive] = useState(-1);
  const matches = hosts.filter((host) => host.toLowerCase().includes(filter.toLowerCase())).slice(0, 8);
  const visible = open && matches.length > 0;
  const pick = (name: string) => { onChange(name); setOpen(false); setActive(-1); };
  return <div>
    <input className="finp" role="combobox" aria-label={label} aria-autocomplete="list"
      aria-expanded={visible} aria-controls={visible ? id : undefined}
      aria-activedescendant={visible && matches[active] ? id + "-" + active : undefined}
      autoFocus={autoFocus} autoComplete="off" placeholder={t("Start typing a hostname…")} value={value}
      onFocus={() => { setFilter(""); setOpen(true); setActive(-1); }}
      onChange={(event) => { onChange(event.target.value); setFilter(event.target.value.trim()); setActive(-1); setOpen(true); }}
      onBlur={(event) => {
        const dialog = event.currentTarget.closest("[role=dialog], .modalcard");
        if (!dialog?.contains(event.relatedTarget)) setOpen(false);
      }}
      onKeyDown={(event) => {
        if (event.key === "Escape" && visible) { event.stopPropagation(); setOpen(false); }
        else if (event.key === "Enter" && visible && matches[active]) { event.preventDefault(); pick(matches[active]); }
        else if (["ArrowDown", "ArrowUp"].includes(event.key) && matches.length) {
          event.preventDefault(); setOpen(true);
          setActive(event.key === "ArrowDown" ? (active + 1) % matches.length : (active <= 0 ? matches.length - 1 : active - 1));
        }
      }} />
    {visible && <div role="listbox" id={id} className="host-picker-options">
      {matches.map((name, i) => <div key={name} id={id + "-" + i} role="option" aria-selected={i === active}
        className="nav clk" onMouseDown={(event) => event.preventDefault()} onClick={() => pick(name)}>{name}</div>)}
    </div>}
  </div>;
}
