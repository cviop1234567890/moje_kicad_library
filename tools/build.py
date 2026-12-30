"""Build a KiCad PCM release from the unpacked package directory."""
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import time
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

import sexpdata

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "package"
DIST = ROOT / "dist"
REPO = os.environ.get("GITHUB_REPOSITORY", "cviop1234567890/moje_kicad_library")
MODEL_BASE = chr(36) + "{KICAD10_3RD_PARTY}/3dmodels/local_moje_passives/"


def check(ok, error):
    if not ok:
        raise ValueError(error)


def children(node, name):
    return [v for v in node if isinstance(v, list) and str(v[0]) == name]


def parse(path):
    return sexpdata.loads(path.read_text(encoding="utf-8-sig"), nil=None, true=None)


def inventory():
    footprints, symbols, models = {}, {}, set()
    for path in PACKAGE.glob("footprints/*.pretty/*.kicad_mod"):
        module = parse(path)
        key = f"PCM_{path.parent.stem}:{path.stem}"
        pads = {p[1] for p in children(module, "pad") if p[1]}
        check(pads, f"{key} lacks numbered pads")
        footprints[key] = pads
        refs = children(module, "model")
        check(refs, f"Missing model in {key}")
        for _, name, *_ in refs:
            check(name.startswith(MODEL_BASE), f"Invalid model prefix in {key}")
            model = PACKAGE / "3dmodels" / name.removeprefix(MODEL_BASE)
            check(model.resolve().is_relative_to(PACKAGE / "3dmodels")
                  and model.is_file() and model.stat().st_size, f"Missing STEP {model}")
            models.add(model)
    for path in PACKAGE.glob("symbols/*.kicad_sym"):
        for symbol in children(parse(path), "symbol"):
            key = (path.stem, symbol[1])
            props = {p[1]: p[2] for p in children(symbol, "property")}
            fp = props["Footprint"]
            pins = {children(pin, "number")[0][1] for unit in children(symbol, "symbol")
                    for pin in children(unit, "pin")}
            check(key not in symbols, f"Duplicate symbol {key}")
            check(fp in footprints and pins == footprints[fp], f"Pin/pad mismatch {key} {fp}")
            symbols[key] = fp
    with (PACKAGE / "resources/parts.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    html = (PACKAGE / "resources/catalog.html").read_text(encoding="utf-8")
    catalog = json.JSONDecoder().raw_decode(html.split("const data=", 1)[1].lstrip())[0]
    for data in (rows, catalog):
        table = {(r["Library"], r["Symbol"]): r["Footprint"] for r in data}
        check(symbols and len(data) == len(symbols) and table == symbols,
              "Update resources/parts.csv and resources/catalog.html to match the symbols")
    print(f"{len(symbols)} symbols / {len(footprints)} footprints / {len(models)} models")


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def write_json(name, data):
    path = DIST / name
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")
    return path


def build():
    meta = json.loads((PACKAGE / "metadata.json").read_bytes())
    check(meta["identifier"] == "local.moje.passives" and meta["type"] == "library",
          "PCM identifier must match the installed 3D directory")
    version, = meta["versions"]
    number = version["version"]
    check(re.fullmatch(r"[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,6}", number), "Invalid version")
    inventory()
    DIST.mkdir(exist_ok=True)
    tag = "v" + number
    base = f"https://github.com/{REPO}/releases/download/{tag}"
    archive = DIST / f"Moje_KiCad_{number}.zip"
    size = 0
    with ZipFile(archive, "w") as out:
        for path in sorted(PACKAGE.rglob("*")):
            check(not path.is_symlink(), f"Symlink {path}")
            if not path.is_file():
                continue
            name = path.relative_to(PACKAGE).as_posix()
            check(name == "metadata.json" or name.startswith(
                ("3dmodels/", "footprints/", "symbols/", "resources/")), name)
            blob = path.read_bytes()
            info = ZipInfo(name, (2020, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, blob, compress_type=ZIP_DEFLATED, compresslevel=6)
            size += len(blob)
    with ZipFile(archive) as verify:
        check(verify.testzip() is None, "ZIP verification failed")
    version.update(download_url=f"{base}/{archive.name}", download_sha256=digest(archive),
                   download_size=archive.stat().st_size, install_size=size)
    packages = write_json("packages.json", {"packages": [meta]})
    stamp = int(os.environ.get("SOURCE_DATE_EPOCH", time.time()))
    write_json("repository.json", {
        "name": "Moje KiCad Library",
        "packages": {"url": f"{base}/packages.json", "sha256": digest(packages),
                     "update_timestamp": stamp,
                     "update_time_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(stamp))}
    })
    print(archive.name, version["download_sha256"])
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
            print(f"tag={tag}", f"archive={archive.name}", sep="\n", file=out)


if __name__ == "__main__":
    build()
