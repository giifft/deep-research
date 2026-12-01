"""Build the WorkBuddy and Agent Skills archives from the shared research rules."""
import json
from io import BytesIO
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / "cross-platform"
PACKAGES = {"skill": "tianji-my-skill", "expert": "tianji-my-expert"}


def files(kind):
    shared = ["orchestrator.md", "evolution_log.md", "ATTRIBUTION.md"]
    for directory in ["agents", "references"]:
        shared.extend(p.relative_to(RULES).as_posix() for p in (RULES / directory).glob("*.md"))
    entries = {name: RULES / name for name in shared}
    for name in ["compile.js", "package.json", "package-lock.json", "LICENSE"]:
        entries[name] = ROOT / name
    if kind == "skill":
        entries["SKILL.md"] = RULES / "SKILL.md"
    else:
        assets = ROOT / "packaging/workbuddy"
        for path in assets.rglob("*"):
            if path.is_file() and path.name != ".DS_Store":
                entries[path.relative_to(assets).as_posix()] = path
        # WorkBuddy opens this manifest-selected entry as the chief's instructions.
        entries["README.md"] = RULES / "orchestrator.md"
    for path in (ROOT / "examples/annual-report").rglob("*"):
        if path.is_file() and path.suffix in {".js", ".md", ".json", ".pptx"}:
            entries[path.relative_to(ROOT).as_posix()] = path
    return entries


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def contents(kind):
    data = {name: source.read_bytes() for name, source in files(kind).items()}
    package = json.loads(data["package.json"])
    package["scripts"] = {"example": "node compile.js"}
    data["package.json"] = encode(package)
    if kind == "expert":
        settings = json.loads(data["settings.json"])
        key = ".codebuddy-plugin/plugin.json"
        manifest = json.loads(data[key])
        lead = settings["defaultAgent"]
        settings["agent"] = lead
        data["settings.json"] = encode(settings)
        roles = settings["agents"]
        manifest.update(version=package["version"], agentName=lead,
                        teamInfo={"leadAgent": lead, "memberAgents": [r for r in roles if r != lead]},
                        agents=["./" + role["filePath"] for role in roles.values()], members=[])
        for slug, role in roles.items():
            file = role["filePath"]
            member, profession = data[file].decode().splitlines()[0].lstrip("# ").split(" — ", 1)
            identity = {"id": slug, "displayName": {"zh": member}, "profession": {"zh": profession},
                        "avatar": role["avatar"], "role": "lead" if slug == lead else "member"}
            manifest["members"].append(identity)
            # JSON-quoted scalars are valid YAML and preserve non-ASCII role names.
            header = (f"---\nname: {slug}\ndescription: {json.dumps(role['description'], ensure_ascii=False)}\n"
                      f"displayName:\n  zh: {member}\nprofession:\n  zh: {profession}\n---\n\n")
            data[file] = header.encode() + data[file]
            if slug == lead:
                data[file] += b"\n" + data.pop("team-runtime.md")
        data[key] = encode(manifest)
    return data


def archive(kind):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as bundle:
        for name, content in sorted(contents(kind).items()):
            info = ZipInfo(f"{PACKAGES[kind]}/{name}", (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, content, compress_type=ZIP_DEFLATED)
    return buffer.getvalue()


if __name__ == "__main__":
    for kind, name in PACKAGES.items():
        dest = ROOT / kind / f"{name}.zip"
        data = archive(kind)
        with NamedTemporaryFile(dir=dest.parent, delete=False) as handle:
            handle.write(data)
        temp = Path(handle.name)
        temp.chmod(0o644)
        temp.replace(dest)
        print(dest.relative_to(ROOT))
