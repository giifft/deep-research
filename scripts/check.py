"""Verify repository links, distributable archives and the annual-report example."""
import json
import math
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from package import PACKAGES, ROOT, contents

CASE = ROOT / "examples/annual-report"
NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
    "r": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def check_links(root, documents):
    for path in documents:
        content = path.read_text(encoding="utf-8")
        assert "file://" not in content, f"Local file URL in {path}"
        prose = re.sub(r"```.*?```", "", content, flags=re.S)
        for href in re.findall(r"\]\(([^)\s]+)\)", prose):
            target = urlsplit(href)
            if target.scheme or not target.path:
                continue
            dest = (path.parent / unquote(target.path)).resolve()
            assert root.resolve() in dest.parents and dest.is_file(), f"{path} → {href}"


def check_package(kind, name, temporary):
    with ZipFile(ROOT / kind / f"{name}.zip") as bundle:
        expected = {f"{name}/{p}": v for p, v in contents(kind).items()}
        assert sorted(bundle.namelist()) == sorted(expected), f"Stale file list in {name}"
        for member, content in expected.items():
            assert bundle.read(member) == content, f"Run npm run package to refresh {member}"
        bundle.extractall(temporary)
    folder = temporary / name
    check_links(folder, folder.rglob("*.md"))
    version = json.loads((ROOT / "package.json").read_text())["version"]
    if kind == "skill":
        entry = (folder / "SKILL.md").read_text()
        assert f"name: {name}\n" in entry and f'version: "{version}"' in entry
        return
    manifest = json.loads((folder / ".codebuddy-plugin/plugin.json").read_text())
    expert = manifest["contributes"]["expert"]
    settings = json.loads((folder / expert["settings"]).read_text())
    assert (folder / expert["instruction"]).is_file()
    assert manifest["version"] == version
    assert manifest["agentName"] == settings["defaultAgent"] == settings["agent"] == manifest["teamInfo"]["leadAgent"]
    assert manifest["profession"] == manifest["displayName"]
    assert len(manifest["tags"]) == len(manifest["quickPrompts"]) == 3
    assert manifest["quickPrompts"][0] == manifest["defaultInitPrompt"]
    roles = settings["agents"]
    assert len(roles) == 12 and set(roles) == {m["id"] for m in manifest["members"]}
    assert set(manifest["teamInfo"]["memberAgents"]) == set(roles) - {manifest["agentName"]}
    for role, spec in roles.items():
        path = folder / spec["filePath"]
        assert f"./{spec['filePath']}" in manifest["agents"] and (folder / spec["avatar"]).is_file()
        assert f"name: {role}\n" in path.read_text().split("---", 2)[1]


def check_presentation(path, evidence, report):
    metrics = evidence["metrics"]
    changes = [m["values"]["2024"] / m["values"]["2023"] - 1 for m in metrics]
    with ZipFile(path) as deck:
        names = deck.namelist()
        slides = sorted(n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
        assert len(slides) == 3
        page_text = []
        for slide in slides:
            xml = ET.fromstring(deck.read(slide))
            text = "\n".join(node.text or "" for node in xml.findall(".//a:t", NS))
            assert not re.search(r"此处填写|placeholder|lorem ipsum", text, re.I)
            page_text.append(text)
            relations = "ppt/slides/_rels/" + Path(slide).name + ".rels"
            links = ET.fromstring(deck.read(relations))
            assert evidence["sources"]["annual"]["url"] in {r.get("Target") for r in links}
        for metric, growth in zip(metrics, changes):
            amount = f'{metric["values"]["2024"] / 100:,.2f}'
            assert metric["id"] in page_text[1] and amount in page_text[1]
            assert amount in report and f"{growth:.2%}" in report
        gap = f"{(changes[1] - changes[0]) * 100:.2f}"
        assert gap in page_text[2] and gap in report
        chart = ET.fromstring(deck.read("ppt/charts/chart1.xml"))
        points = chart.findall(".//c:val/c:numRef/c:numCache/c:pt/c:v", NS)
        assert len(points) == len(changes)
        for point, expected in zip(points, changes):
            assert math.isclose(float(point.text), expected)
        assert any(n.startswith("ppt/embeddings/") and n.endswith(".xlsx") for n in names)


if __name__ == "__main__":
    check_links(ROOT, [ROOT / "README.md", *(ROOT / "cross-platform").rglob("*.md"), *(ROOT / "docs").glob("*.md"), CASE / "report.md"])
    evidence = json.loads((CASE / "evidence.json").read_text())
    report = (CASE / "report.md").read_text()
    with TemporaryDirectory() as temp:
        directory = Path(temp)
        for kind, name in PACKAGES.items():
            check_package(kind, name, directory)
        result = directory / "rebuilt.pptx"
        subprocess.run(["node", str(ROOT / "compile.js"), str(CASE / "slides"), str(result)], check=True)
        check_presentation(result, evidence, report)
        check_presentation(CASE / "presentation.pptx", evidence, report)
    print("Verified links, both release packages, three slides, source references and editable chart data.")
