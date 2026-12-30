"""Update payloads_v2.json and README.md from each payload's latest GitHub release.

New binaries are written to payloads/ for the workflow to upload to this
repository's release. Use --readme to only regenerate the README table.
"""
import hashlib
import io
import json
import os
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

CATALOG = Path("payloads_v2.json")
README = Path("README.md")
OUT_DIR = Path("payloads")
REPO = os.environ.get("GITHUB_REPOSITORY", "GumUsado/payloads")
MIRROR = f"https://github.com/{REPO}/releases/download/payloads-mirror"
KEYS = ["id", "name", "filename", "url", "source", "source_direct", "asset_pattern",
        "extract_file", "description", "last_update", "version", "category", "checksum", "icon_key"]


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
    return json.loads(fetch("https://api.github.com/repos/{}/{}/releases/latest".format(*match.groups()), api=True))


def pick_asset(assets, pattern, extensions):
    found = [a for a in assets if a["name"].lower().endswith(extensions)
             and (not pattern or re.search(pattern, a["name"], re.IGNORECASE))]
    if len(found) != 1:
        raise ValueError(f"expected exactly one matching asset, got {[a['name'] for a in found]}; set asset_pattern")
    return found[0]


def extract(data, pattern):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        found = [n for n in z.namelist() if re.search(pattern, n)]
        if len(found) != 1:
            raise ValueError(f"extract_file must match exactly one file in the zip, got {found}")
        return z.read(found[0])


def update(item):
    """Refresh one entry in place. It is left untouched if anything fails."""
    release = latest_release(item["source"])
    inner = item.get("extract_file")
    asset = pick_asset(release["assets"], item.get("asset_pattern"), (".zip",) if inner else (".elf", ".bin"))
    version = release["tag_name"]
    ext = "elf" if inner else asset["name"].rsplit(".", 1)[1].lower()
    filename = re.sub(r"[^A-Za-z0-9._-]", "-", f"{item['id']}_{version}.{ext}")
    url = f"{MIRROR}/{filename}"
    digest = (asset.get("digest") or "").removeprefix("sha256:")
    if item.get("url") == url and (inner or not digest or digest == item.get("checksum")):
        return False

    data = fetch(asset["browser_download_url"])
    if digest and digest != hashlib.sha256(data).hexdigest():
        raise ValueError("checksum does not match the one published by GitHub")
    if inner:
        data = extract(data, inner)
    checksum = hashlib.sha256(data).hexdigest()
    if ext == "elf" and not data.startswith(b"\x7fELF"):
        raise ValueError("downloaded file is not an ELF")
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / filename).write_bytes(data)
    item.update(filename=filename, url=url, source_direct=asset["browser_download_url"],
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
