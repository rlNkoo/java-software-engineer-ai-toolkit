"""Offline repository checks. Use --generate for verified default provider bundles."""
import argparse
from contextlib import redirect_stdout
from io import StringIO
import posixpath
import re
import yaml
from install import install, STATE
from toolkit import (ROOT, PROVIDERS, PROFILES, LOCK, STYLES, SKILLS, inventory,
                     profile, require, render, read)


def front(data):
    start, body, rest = data.split("---", 2)
    require(not start and rest.strip(), "Missing frontmatter or body")
    return yaml.safe_load(body)


def links(files):
    for name in files:
        if not name.endswith(".md"):
            continue
        data = files[name].decode()
        targets = re.findall(r"\]\(([^)#\s]+)", data)
        if name.endswith("/SKILL.md"):
            targets.extend(re.findall(r"\b(references/[\w.-]+\.md)", data))
        for ref in targets:
            if re.match(r"https?://|mailto:", ref):
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), ref))
            require(target in files, f"Broken reference {name}: {ref}")


def validate():
    inventory()
    commands = yaml.safe_load(read(".gitlab-ci.yml"))["validate"]["script"]
    require(commands and all(isinstance(cmd, str) for cmd in commands), "Invalid CI commands")
    require(set((ROOT / "skills").rglob("SKILL.md")) ==
            {ROOT / "skills" / n / "SKILL.md" for n in SKILLS},
            "Catalog and skill directories disagree")
    for doc in ROOT.glob("*.md"):
        for ref in re.findall(r"\]\(([^)#\s]+)", read(doc)):
            if not ref.startswith(("https://", "http://")):
                require((ROOT / ref).exists(), f"Broken link in {doc.name}: {ref}")
    for path in ROOT.glob("skills/*/agents/*.yaml"):
        metadata = yaml.safe_load(read(path))
        require(metadata["policy"]["allow_implicit_invocation"] is False, path)
    for key, source in LOCK["sources"].items():
        require(re.fullmatch(r"https://github.com/[\w.-]+/[\w.-]+", source["repository"])
                and re.fullmatch("[0-9a-f]{40}", source["commit"])
                and source["maintainer"] and source["license"] in {"MIT", "Apache-2.0"},
                f"Bad source {key}")
        license_text = read(f"licenses/{key}/LICENSE")
        require("Permission is hereby granted" in license_text if source["license"] == "MIT"
                else "Apache License" in license_text and read(f"licenses/{key}/NOTICE"),
                f"Missing license {key}")
    for n, item in SKILLS.items():
        path = ROOT / "skills" / n
        info = front(read(path / "SKILL.md"))
        require(re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", n) and len(n) <= 64
                and info["name"] == n and 0 < len(info["description"].strip()) <= 1024
                and not (set(info) & {"hooks", "allowed-tools", "context", "agent"}), n)
        require(item["source"] in LOCK["sources"] and item["directory"] == "skills/" + n
                and set(item["providers"]) == PROVIDERS.keys()
                and all(item[k] for k in ("category", "limitations", "review", "rationale"))
                and item["default"] == (n in profile("default")), f"Bad metadata {n}")
        actual = sorted(p.relative_to(path).as_posix() for p in path.rglob("*")
                        if p.is_file() and p.name != "SKILL.md")
        require(actual == item["required"], f"Check resources for {n}")
    for path, entry in LOCK["imports"].items():
        require(entry["source"] in LOCK["sources"] and entry["path"] and read(path), path)
        if path.startswith("prompts/"):
            require(front(read(path))["description"], path)
    require(set(PROFILES) == {p.stem for p in (ROOT / "profiles").glob("*.yaml")}, "Profiles")
    for name in PROFILES:
        selected = profile(name)
        require(selected and set(selected) <= SKILLS.keys() - STYLES
                and len(set(selected)) == len(selected), name)
    require(10 <= len(profile("default")) <= 15, "Default profile size")
    for provider in [*PROVIDERS, "all"]:
        files = render(provider, SKILLS.keys() - {"caveman"})
        links(files)
        links(render(provider, ["caveman"]))
        if provider in ("copilot", "all"):
            require(front(files[".github/instructions/java.instructions.md"].decode())
                    == {"applyTo": "**/*.java"}, "Copilot scope")
            require(sum(p.endswith(".prompt.md") for p in files) == len(list((ROOT / "prompts").glob("*.prompt.md"))), "Prompts")
        if provider in ("claude", "all"):
            require(front(files[".claude/rules/java.md"].decode())
                    == {"paths": ["**/*.java"]}, "Claude scope")
    print(f"Validated {len(SKILLS)} skills, {len(LOCK['sha256'])} pinned files, {len(PROFILES)} profiles")


def generate():
    for provider in PROVIDERS:
        dest = ROOT / "dist" / provider
        require(not dest.is_symlink() and dest.resolve().is_relative_to(ROOT / "dist"), "Linked dist")
        names = profile("default")
        with redirect_stdout(StringIO()):
            install(dest, provider, names, sync=True)
        actual = {p.relative_to(dest).as_posix(): p.read_bytes() for p in dest.rglob("*") if p.is_file()}
        actual.pop(STATE)
        require(actual == render(provider, names), f"Unexpected output: {provider}")
        links(actual)
        print(provider, len(actual), "verified files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    validate()
    if args.generate:
        generate()
