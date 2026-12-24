"""Install one project configuration. Refuse collisions before writing."""
import argparse
import re
from pathlib import Path
from toolkit import PROVIDERS, PROFILES, SKILLS, inventory, profile, render, require

def checked(root, path):
    p = root
    for part in path.split("/"):
        require(part not in ("", ".", "..") and not set("\\:") & set(part), f"Invalid path {path}")
        require(not p.exists() or p.is_dir(), f"Not a directory: {p}")
        p /= part
        require(not p.is_symlink() and not getattr(p, "is_junction", lambda: False)()
                and p.resolve().is_relative_to(root), f"Linked path {p}")
    return p


def check_discovery(root, provider, names):
    for folder in PROVIDERS.values():
        directory = checked(root, folder + "/skills")
        if not directory.is_dir():
            continue
        for child in directory.iterdir():
            checked(root, f"{folder}/skills/{child.name}")
            if not child.is_dir():
                continue
            p = checked(root, f"{folder}/skills/{child.name}/SKILL.md")
            if not p.is_file():
                continue
            header = p.read_text("utf-8-sig").split("\n---", 1)[0]
            existing = {child.name.lower()}
            existing.update(re.findall(r"(?m)^name:\s*['\"]?([\w-]+)", header))
            if folder == PROVIDERS[provider]:
                existing.discard(child.name)
            require(not existing.intersection(names), f"Duplicate skill in {child}")


def install(target, provider, names, dry=False, keep=False):
    inventory()
    root = Path(target).expanduser().resolve()
    require(root != Path.home().resolve() and root != Path(root.anchor), "Use a project directory")
    files = render(provider, names)
    check_discovery(root, provider, names)
    writes = []
    for path, data in files.items():
        p = checked(root, path)
        if p.exists():
            require(p.is_file(), f"Expected a file: {path}")
            if p.read_bytes() == data:
                continue
            if keep and path in ("AGENTS.md", "CLAUDE.md", ".github/copilot-instructions.md",
                                 ".github/instructions/java.instructions.md", ".claude/rules/java.md"):
                print("PRESERVE (merge guidance manually)", path)
                continue
            raise ValueError(f"Conflict: {p} differs. Compare and merge manually.")
        writes.append((p, data))
    for p, data in writes:
        print("CREATE", p.relative_to(root))
        if not dry:
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open("xb") as out:
                out.write(data)
            require(p.read_bytes() == data, f"Verification failed: {p}")
    print("Preview" if dry else "Installed", provider, len(names), "skills,", len(writes), "new files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True)
    parser.add_argument("--provider", choices=PROVIDERS, required=True)
    parser.add_argument("--profile", choices=PROFILES, help="Optional subset. Omit for all 18 skills.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--keep-existing", action="store_true", help="Skip conflicting project instructions")
    args = parser.parse_args()
    try:
        selected = profile(args.profile) if args.profile else list(SKILLS)
        install(args.target, args.provider, selected, args.dry_run, args.keep_existing)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
