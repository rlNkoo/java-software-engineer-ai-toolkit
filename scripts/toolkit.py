"""Shared source inventory and deterministic rendering. No network or tool execution."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROVIDERS = {"copilot": ".github", "codex": ".agents", "claude": ".claude"}
PROFILES = ("default", "legacy-java", "modern-java")
MANDATORY = {"ponytail", "caveman", "i-have-adhd"}
LOCK = json.loads((ROOT / "skills-lock.yaml").read_bytes())
SKILLS = {s["name"]: s for s in LOCK["skills"]}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def profile(name):
    require(name in PROFILES, "Unknown profile")
    return json.loads((ROOT / "profiles" / (name + ".yaml")).read_bytes())


def inventory():
    files = {}
    for folder in ("skills", "instructions", "prompts", "licenses"):
        for p in (ROOT / folder).rglob("*"):
            require(not p.is_symlink(), f"Linked source: {p}")
            if p.is_file():
                files[p.relative_to(ROOT).as_posix()] = digest(p.read_bytes())
    # Core is maintained here, separate from pinned excerpts.
    del files["instructions/core.md"]
    changes = set(files.items()) ^ set(LOCK["sha256"].items())
    require(not changes, f"Unreviewed or missing files: {sorted({p for p, _ in changes})}")
    require(len(SKILLS) == len(LOCK["skills"]) == 18, "Expected 18 unique skills")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8").strip()


def render(provider, names):
    names = sorted(names)
    require(MANDATORY <= set(names) and len(set(names)) == len(names) and set(names) <= SKILLS.keys(),
            "Expected unique catalog skills including all three behavioral skills")
    folder = PROVIDERS[provider]
    files = {}
    sources = {"awesome-copilot", "archive"}
    for n in names:
        item = SKILLS[n]
        sources.add(item["source"])
        for rel in ["SKILL.md", *item["required"]]:
            path = f"skills/{n}/{rel}"
            require(path in LOCK["sha256"], f"Missing lock entry: {path}")
            files[f"{folder}/{path}"] = (ROOT / path).read_bytes()
    for path in LOCK["sha256"]:
        if path.startswith("licenses/") and path.split("/")[1] in sources:
            files[f"{folder}/toolkit/{path}"] = (ROOT / path).read_bytes()

    core = read("instructions/core.md")
    java = read("instructions/java.md") + "\n\nFor Spring applications only\n\n" + read("instructions/springboot.md") + "\n"
    review = (read("instructions/code-review-generic.md") + "\n").encode()
    root = read(f"templates/{provider}/root.md").format(core=core) + "\n"
    if provider == "copilot":
        files[".github/copilot-instructions.md"] = root.encode()
        files[".github/instructions/java.instructions.md"] = (
            "---\napplyTo: '**/*.java'\n---\n" + java).encode()
        for path in LOCK["imports"]:
            if path.startswith("prompts/"):
                body = read(path).split("\n---\n", 1)[1]
                files[".github/" + path] = body.encode() + b"\n"
    elif provider == "codex":
        files["AGENTS.md"] = root.encode()
        files[".agents/toolkit/java.md"] = java.encode()
    else:
        files["CLAUDE.md"] = root.encode()
        files[".claude/rules/java.md"] = ("---\npaths:\n  - '**/*.java'\n---\n" + java).encode()
    files[f"{folder}/toolkit/review.md"] = review
    return files
