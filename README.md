# Moje KiCad Library

KiCad 10 symbols, footprints, STEP models and a searchable [catalog](package/resources/catalog.html). Open the downloaded catalog locally. See [library notes](package/resources/README.md) for ratings, stock codes, clearances and limitations.

## 2.4.2

Adds controller_moje and 12 catalog entries. [Supplier table](package/resources/controller_moje.csv) · [Package notes](package/resources/README.md). Check current stock and PCB fit before ordering.

## Install from the update feed

After the first successful [release workflow](https://github.com/cviop1234567890/moje_kicad_library/actions/workflows/release.yml), open **Plugin and Content Manager → Repository → Manage → +**. Paste this URL.

```text
https://github.com/cviop1234567890/moje_kicad_library/releases/latest/download/repository.json
```

Select **Moje KiCad Library**, install **Moje | Electronics and connectors** and apply pending changes. Keep the default `PCM_` prefix and automatic library registration. Version 2.4.2 retains its original testing status. Back up local edits before switching from a local ZIP installation. If KiCad keeps the old installation associated with a local file, remove it in PCM and reinstall from the feed. Keep the identifier `local.moje.passives` unchanged so existing model paths resolve.

Enable package update checks at startup. When an update appears, choose **Update → Apply Pending Changes**. Review changes before refreshing symbols or footprints already placed in designs.

## Release changes

1. Edit the unpacked content in `package/` on a branch. Keep symbols, footprints, models, the CSV tables and offline catalog synchronized. Update the version in the single entry in `package/metadata.json` and update the release notes.
2. With Python 3.11 or later, install the parser and run the local checks. The ZIP and both feed JSON files are written to `dist/`.

   ```sh
   python -m pip install -r tools/requirements.txt
   python tools/build.py
   ```

3. Review the diff and submit a pull request. The workflow checks the PCM paths, pin and pad numbers, model references and catalog entries. Review pin functions and physical fit separately in KiCad.
4. After a merge to `main`, the workflow creates a GitHub Release for the new version. It uploads the ZIP and both JSON files. The feed points to version-specific assets with SHA-256 checksums. Existing versions are skipped. Keep the latest release reserved for PCM. GitHub Actions must be enabled and permitted to write repository contents.

To import a future **complete** ZIP instead of editing individual files, start with a clean package directory, install the parser above and run the following from the repository root. This replaces the whole tracked package after checking its version and references. Review deletions before committing.

```sh
git switch -c update-2.4.3
python tools/import_zip.py ../Moje_KiCad_2.4.3.zip
python tools/build.py
git add -A package
git diff --cached --stat
git commit -m "Update Moje to 2.4.3"
git push -u origin update-2.4.3
```

Use the actual next version in place of 2.4.3. Open a pull request into main. Do not commit generated ZIPs.

## Attribution and publication

Before public distribution, confirm redistribution rights for the [manufacturer CAD files](package/resources/neutrik-sources.csv), especially Neutrik assets. See the [package license](package/resources/LICENSE.md), [source notes](package/resources/README.md#validation-and-sources) and [XT credits](package/resources/XT-NOTICE.md). The KiCad license does not grant rights to third-party manufacturer material.

