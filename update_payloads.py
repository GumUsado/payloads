"""Update payloads_v2.json and README.md from each payload's latest GitHub release.

Entries always link to the author's own release; no binaries are stored here.
Use --readme to only regenerate the README table.
"""
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

CATALOG = Path("payloads_v2.json")
README = Path("README.md")
KEYS = ["id", "name", "filename", "url", "source", "source_direct", "asset_pattern",
        "description", "last_update", "version", "category", "checksum", "icon_key"]


def fetch(url, api=False):
    headers = {"User-Agent": "payloads-updater"}
    token = os.environ.get("GITHUB_TOKEN")
    if api and token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as r:
        return r.read()


def latest_release(source):
    match = re.match(r"https://github\.com/([^/]+)/([^/]+)", source)
    if not match:
        raise ValueError(f"unsupported source: {source}")
    api = "https://api.github.com/repos/{}/{}/releases".format(*match.groups())
    try:
        return json.loads(fetch(f"{api}/latest", api=True))
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    # /latest ignores pre-releases: use the newest one when the author publishes nothing else
    releases = [r for r in json.loads(fetch(f"{api}?per_page=10", api=True)) if not r["draft"]]
    if not releases:
        raise ValueError("no releases found")
    return max(releases, key=lambda r: r["published_at"])


def pick_asset(assets, pattern):
    found = [a for a in assets if a["name"].lower().endswith((".elf", ".bin"))
             and (not pattern or re.search(pattern, a["name"], re.IGNORECASE))]
    if len(found) != 1:
        raise ValueError(f"expected exactly one matching asset, got {[a['name'] for a in found]}; set asset_pattern")
    return found[0]


def update(item):
    """Refresh one entry in place. It is left untouched if anything fails."""
    release = latest_release(item["source"])
    asset = pick_asset(release["assets"], item.get("asset_pattern"))
    version = release["tag_name"]
    ext = asset["name"].rsplit(".", 1)[1].lower()
    filename = re.sub(r"[^A-Za-z0-9._-]", "-", f"{item['id']}_{version}.{ext}")
    url = asset["browser_download_url"]
    digest = (asset.get("digest") or "").removeprefix("sha256:")
    if item.get("url") == url and (not digest or digest == item.get("checksum")):
        return False

    data = fetch(url)
    checksum = hashlib.sha256(data).hexdigest()
    if digest and digest != checksum:
        raise ValueError("checksum does not match the one published by GitHub")
    if ext == "elf" and not data.startswith(b"\x7fELF"):
        raise ValueError("downloaded file is not an ELF")
    item.update(filename=filename, url=url, source_direct=url,
                last_update=release["published_at"][:10], version=version, checksum=checksum)
    return True


def write_readme(payloads):
    rows = ["| Payload | Versión | Descripción | Actualizado | Fuente | Descarga |",
            "| --- | --- | --- | --- | --- | --- |"]
    for p in payloads:
        if p.get("url"):
            rows.append(f"| **{p['name']}** | `{p['version']}` | {p['description']} | `{p['last_update']}` "
                        f"| [Fuente]({p['source']}) | [Descargar]({p['url']}) |")
    start, end = "<!-- PAYLOADS_START -->", "<!-- PAYLOADS_END -->"
    text = README.read_text(encoding="utf-8")
    head, rest = text.split(start, 1)
    tail = rest.split(end, 1)[1]
    README.write_text("\n".join([head + start, *rows, end + tail]), encoding="utf-8")


def main():
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    payloads = catalog["payloads"]
    ids = [p["id"] for p in payloads]
    if len(ids) != len(set(ids)):
        sys.exit("Duplicate payload ids")
    if "--readme" not in sys.argv:
        for item in payloads:
            try:
                print(f"{item['id']}: {'updated' if update(item) else 'up to date'} ({item['version']})")
            except Exception as e:  # one broken source must not block the others
                print(f"::warning::{item['id']}: {e}")
        payloads.sort(key=lambda p: p.get("last_update", ""), reverse=True)
        catalog["payloads"] = [{k: p[k] for k in [*KEYS, *(k for k in p if k not in KEYS)] if k in p}
                               for p in payloads]
        CATALOG.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_readme(catalog["payloads"])


if __name__ == "__main__":
    main()
