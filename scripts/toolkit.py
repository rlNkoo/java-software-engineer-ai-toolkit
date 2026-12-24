"""Shared source inventory and deterministic rendering. No network or tool execution."""
import hashlib
import re
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROVIDERS = {"copilot": ".github", "codex": ".agents", "claude": ".claude"}
PROFILES = ("default", "legacy-java", "modern-java", "enterprise", "cloud-native")
STYLES = {"caveman", "i-have-adhd"}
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
    require(len(SKILLS) == len(LOCK["skills"]) <= 20, "Duplicate or excessive skills")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8").strip()


def skill_bytes(path):
    data = (ROOT / path).read_bytes()
    if path == "skills/i-have-adhd/SKILL.md":
        data = data.replace(b"Shape output for a reader with ADHD", b"Use an action-first style")
        data = data.replace(
            b"The reader has ADHD. Output is not just brief. It is shaped so an ADHD brain can act on it.",
            b"The reader requested action-first formatting. Make no medical assumptions.",
        )
        data = re.sub(rb"## What ADHD changes.*?## Rules", b"## Rules", data, flags=re.S)
    return data


def render(provider, names):
    names = sorted(names)
    require(names and len(set(names)) == len(names) and set(names) <= SKILLS.keys(),
            "Choose distinct catalog skills")
    require(not STYLES.issubset(names), "Choose one communication mode")
    agents = list(PROVIDERS) if provider == "all" else [provider]
    folder = PROVIDERS["codex" if provider == "all" else provider]
    files = {}
    sources = {"awesome-copilot", "archive"}
    for n in names:
        item = SKILLS[n]
        sources.add(item["source"])
        for rel in ["SKILL.md", *item["required"]]:
            path = f"skills/{n}/{rel}"
            require(path in LOCK["sha256"], f"Missing lock entry: {path}")
            files[f"{folder}/{path}"] = skill_bytes(path)
    for path in LOCK["sha256"]:
        if path.startswith("licenses/") and path.split("/")[1] in sources:
            files[".java-ai-toolkit/" + path] = (ROOT / path).read_bytes()

    core = read("instructions/core.md")
    java = read("instructions/java.md") + "\n\nFor Spring applications only\n\n" + read("instructions/springboot.md") + "\n"
    review = (read("instructions/code-review-generic.md") + "\n").encode()
    for agent in agents:
        root = read(f"templates/{agent}/root.md").format(core=core) + "\n"
        if agent == "copilot":
            root += "\nFor reviews consult [review criteria](../.java-ai-toolkit/review.md).\n"
            files[".github/copilot-instructions.md"] = root.encode()
            files[".github/instructions/java.instructions.md"] = (
                "---\napplyTo: '**/*.java'\n---\n" + java).encode()
            for path in LOCK["imports"]:
                if path.startswith("prompts/"):
                    body = read(path).split("\n---\n", 1)[1]
                    files[".github/" + path] = body.encode() + b"\n"
        elif agent == "codex":
            files["AGENTS.md"] = root.encode()
            files[".java-ai-toolkit/java.md"] = java.encode()
        else:
            if provider == "all":
                root += ("\nOn request read only the matching .agents/skills/<name>/SKILL.md"
                         " and needed references. Available names include " + ", ".join(names) + ".\n")
            files["CLAUDE.md"] = root.encode()
            files[".claude/rules/java.md"] = ("---\npaths:\n  - '**/*.java'\n---\n" + java).encode()
    files[".java-ai-toolkit/review.md"] = review
    return files
