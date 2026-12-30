"""Replace a clean, tracked package with a newer complete Moje PCM ZIP."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import build


def main(filename):
    package = build.PACKAGE
    status = subprocess.check_output(
        ["git", "status", "--porcelain", "--ignored", "--", "package/"], cwd=build.ROOT)
    build.check(not status, "Commit or move local package changes before importing")
    current = json.loads((package / "metadata.json").read_bytes())
    version = current["versions"][0]["version"]
    with tempfile.TemporaryDirectory(dir=build.ROOT) as temp:
        staging = Path(temp) / "new"
        with ZipFile(filename) as archive:
            new = json.loads(archive.read("metadata.json"))
            build.check(new["identifier"] == current["identifier"] and new["type"] == "library",
                        "Unexpected package identifier or type")
            info, = new["versions"]
            number = info["version"]
            build.check(re.fullmatch(r"[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,6}", number)
                        and tuple(map(int, number.split("."))) > tuple(map(int, version.split("."))),
                        f"Expected a version newer than {version}")
            seen = set()
            for item in archive.infolist():
                name = item.filename.rstrip("/")
                parts = name.split("/")
                build.check(name == "metadata.json" or parts[0] in
                            {"3dmodels", "footprints", "symbols", "resources"}, name)
                build.check(all(p and not p.startswith(".") and not p.endswith((" ", "."))
                                and chr(92) not in p and ":" not in p for p in parts)
                            and name.casefold() not in seen, name)
                seen.add(name.casefold())
                if item.is_dir():
                    continue
                target = staging.joinpath(*parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(item) as src, target.open("xb") as dst:
                    shutil.copyfileobj(src, dst)
        build.PACKAGE = staging
        try:
            build.inventory()
        finally:
            build.PACKAGE = package
        # The previous tracked tree remains recoverable through Git.
        backup = build.ROOT / ".previous-package"
        build.check(not backup.exists(), "Move .previous-package before importing")
        package.rename(backup)
        try:
            staging.rename(package)
        except BaseException:
            backup.rename(package)
            raise
        shutil.rmtree(backup)
    print(f"Imported {version} -> {number}. Review git status and git diff before committing.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python tools/import_zip.py PATH_TO_NEW_PCM_ZIP")
    main(sys.argv[1])
