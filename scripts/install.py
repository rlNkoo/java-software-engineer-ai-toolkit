"""Install one project configuration. Refuse collisions before writing."""
import argparse
import json
import re
from pathlib import Path
from toolkit import PROVIDERS, PROFILES, SKILLS, STYLES, digest, inventory, profile, render, require

STATE = ".java-ai-toolkit/managed.json"
MANAGED = re.compile(
    r"AGENTS\.md|CLAUDE\.md|\.github/copilot-instructions\.md|"
    r"\.github/instructions/java\.instructions\.md|\.claude/rules/java\.md|"
    r"\.github/prompts/[\w-]+\.prompt\.md|\.java-ai-toolkit/(?:java|review)\.md|"
    r"\.java-ai-toolkit/licenses/[\w-]+/(?:LICENSE(?:-MIT)?|NOTICE)|"
    r"\.(?:agents|github|claude)/skills/[a-z0-9-]+/(?:references/|agents/)?[\w-]+\.(?:md|yaml)"
)


def checked(root, path):
    p = root
    for part in path.split("/"):
        require(part not in ("", ".", "..") and not set("\\:") & set(part), f"Invalid path {path}")
        require(not p.exists() or p.is_dir(), f"Not a directory: {p}")
        p /= part
        require(not p.is_symlink() and not getattr(p, "is_junction", lambda: False)()
                and p.resolve().is_relative_to(root), f"Linked path {p}")
    return p


def check_discovery(root, names, old):
    for folder in PROVIDERS.values():
        directory = checked(root, folder + "/skills")
        for child in directory.iterdir() if directory.exists() else ():
            path = f"{folder}/skills/{child.name}/SKILL.md"
            p = checked(root, path)
            if path in old or (child.is_dir() and not any(child.iterdir())):
                continue
            existing = {child.name.lower()}
            if p.is_file():
                existing.update(re.findall(r"(?m)^name:\s*['\"]?([\w-]+)", p.read_text("utf-8")))
            require(not (existing & names or existing & STYLES and names & STYLES),
                    f"Existing skill conflicts: {child}")


def install(target, provider, names, dry=False, sync=False, keep=False):
    inventory()
    root = Path(target).expanduser().resolve()
    require(root != Path.home().resolve() and root != Path(root.anchor), "Use a project directory")
    require(not root.exists() or root.is_dir(), "Target is not a directory")
    files = render(provider, names)
    state = checked(root, STATE)
    old = json.loads(state.read_bytes()) if state.exists() else {}
    require(isinstance(old, dict), "Invalid ownership record")
    for path, sha in old.items():
        require(MANAGED.fullmatch(path), f"Invalid managed path: {path}")
        p = checked(root, path)
        require(not p.exists() or digest(p.read_bytes()) == sha, f"Edited managed file: {path}")
    check_discovery(root, set(names), old)
    writes = []
    skipped = []
    for path, data in list(files.items()):
        p = checked(root, path)
        require(MANAGED.fullmatch(path), f"Unsupported file: {path}")
        if p.exists():
            require(p.is_file(), f"Expected a file: {path}")
            if path not in old:
                if keep and path in ("AGENTS.md", "CLAUDE.md", ".github/copilot-instructions.md",
                                     ".github/instructions/java.instructions.md", ".claude/rules/java.md"):
                    skipped.append(path)
                    del files[path]
                    continue
                raise ValueError(f"Unmanaged file: {path}")
            if digest(data) == old[path]:
                continue
        writes.append(path)
    stale = sorted(old.keys() - files.keys())
    changes = [p for p in writes if p in old and (root / p).exists()]
    if stale or changes:
        require(sync or dry, f"Preview with --dry-run then approve with --sync: {stale + changes}")
    for path in skipped:
        print("PRESERVE (merge guidance manually)", path)
    for path in stale:
        print("REMOVE", path)
    for path in writes:
        print("UPDATE" if path in old else "CREATE", path)
    hashes = {p: digest(data) for p, data in files.items()}
    if not dry:
        for path in writes:
            p = root / path
            p.parent.mkdir(parents=True, exist_ok=True)
            if p.exists() and path in old:
                replace(p, files[path])
            else:
                with p.open("xb") as out:
                    out.write(files[path])
        for path in stale:
            (root / path).unlink(missing_ok=True)
        for path, sha in hashes.items():
            require(digest((root / path).read_bytes()) == sha, f"Verification failed: {path}")
        if hashes != old:
            state.parent.mkdir(parents=True, exist_ok=True)
            replace(state, (json.dumps(hashes, indent=2, sort_keys=True) + "\n").encode())
    print("Preview" if dry else "Verified", provider, len(names), "skills,", len(files), "files")


def replace(p, data):
    from tempfile import NamedTemporaryFile
    with NamedTemporaryFile(dir=p.parent, delete=False) as out:
        out.write(data)
    Path(out.name).replace(p)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True)
    parser.add_argument("--provider", choices=[*PROVIDERS, "all"], required=True)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--profile", choices=PROFILES, default="default")
    choice.add_argument("--skill", choices=sorted(SKILLS), action="append")
    parser.add_argument("--communication", choices=sorted(STYLES))
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--sync", action="store_true", help="Replace changed and prune obsolete managed files")
    parser.add_argument("--keep-existing", action="store_true", help="Skip conflicting project instructions")
    args = parser.parse_args()
    selected = args.skill or profile(args.profile)
    if args.communication:
        selected.append(args.communication)
    try:
        install(args.target, args.provider, selected, args.dry_run, args.sync, args.keep_existing)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
