"""Stage the checked release archives, example deck and SHA-256 manifest."""
import hashlib
import json
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

from package import PACKAGES, ROOT, contents


def stage_release():
    version = json.loads((ROOT / "package.json").read_text())["version"]
    notes = ROOT / "docs" / f"release-{version}.md"
    if not notes.is_file():
        raise SystemExit(f"Missing release notes: {notes}")
    sources = {
        "china-mobile-2024-example.pptx": ROOT / "examples/annual-report/presentation.pptx",
    }
    for kind, name in PACKAGES.items():
        source = ROOT / kind / f"{name}.zip"
        with ZipFile(source) as bundle:
            expected = {f"{name}/{path}": body for path, body in contents(kind).items()}
            if sorted(bundle.namelist()) != sorted(expected) or any(
                bundle.read(path) != body for path, body in expected.items()
            ):
                raise SystemExit(f"Stale release archive: {source}. Run npm run package.")
        sources[source.name] = source

    destination = ROOT / "output/release" / f"v{version}"
    destination.mkdir(parents=True, exist_ok=True)
    checksums = []
    for name, source in sorted(sources.items()):
        asset = Path(copyfile(source, destination / name))
        checksums.append(f"{hashlib.sha256(asset.read_bytes()).hexdigest()}  {name}")
    (destination / "SHA256SUMS.txt").write_text("\n".join(checksums) + "\n", encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    stage_release()
