/** Разбирает домен, IP или HTTP(S)-адрес без сетевых обращений. */
export function parseAssetAddress(value: string): URL | null {
  const text = value.trim();
  if (!text || /[\s\\]/.test(text) || text.startsWith("/")) return null;
  // URL принимает IPv6 в квадратных скобках, в таблице адрес записан без них.
  const target = /^[\da-f:.]+$/i.test(text) ? urlHostname(text) : text;
  try {
    const url = new URL(/^[a-z][a-z\d+.-]*:\/\//i.test(target) ? target : `https://${target}`);
    if (!["https:", "http:"].includes(url.protocol) || url.username || url.password || url.port === "0") return null;
    const name = url.hostname.replace(/\.$/, "");
    if (!name.startsWith("[") && (name.length > 253 || !name.split(".").every((label) => /^[a-z\d](?:[a-z\d-]{0,61}[a-z\d])?$/i.test(label)))) return null;
    url.hostname = name;
    return url;
  } catch { return null; }
}

/** В поле выбора принимается только адрес сервера, в том числе с портом. */
export function parseHostOrigin(value: string): URL | null {
  const url = parseAssetAddress(value);
  return url && url.pathname === "/" && !url.search && !url.hash ? url : null;
}

export function isIpHostname(name: string) {
  return name.includes(":") || /^\d+\.\d+\.\d+\.\d+$/.test(name);
}

/** В URL и заголовке Host IPv6-литерал записывается в квадратных скобках. */
export function urlHostname(name: string): string {
  return name.indexOf(":") !== name.lastIndexOf(":") && !name.startsWith("[") ? `[${name}]` : name;
}
