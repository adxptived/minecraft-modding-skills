"""Validate the skill catalog and internal resource links."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"\]\(([^()\s]+)\)")
SKILL_REFERENCE = re.compile(r"`(minecraft-mod-[a-z0-9-]+)`")


def validate_frontmatter(entry):
    lines = entry.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("expected a delimited YAML header")
    end = lines.index("---", 1)
    if not any(line.strip() for line in lines[end + 1:]):
        raise ValueError("expected a YAML header followed by instructions")
    metadata = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(metadata, dict):
        raise ValueError("frontmatter must be a mapping")
    name = metadata.get("name")
    if name != entry.parent.name or len(name) > 64 or not SKILL_NAME.fullmatch(name):
        raise ValueError("name must match the skill directory")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("description must be nonempty and at most 1024 characters")


def validate_document(doc, skills):
    errors = []
    text = doc.read_text(encoding="utf-8")
    for raw_link in LINK.findall(text):
        link = urlsplit(raw_link)
        if link.scheme in ("http", "https") or not link.path:
            continue
        target = (doc.parent / unquote(link.path)).resolve()
        if link.scheme or link.netloc or not target.is_relative_to(ROOT) or not target.exists():
            errors.append(f"invalid local link {raw_link}")
    for name in sorted(set(SKILL_REFERENCE.findall(text)) - skills):
        errors.append(f"unknown skill reference {name}")
    return errors


def main():
    folders = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    if not folders:
        print("No skill directories found", file=sys.stderr)
        return 1

    errors = []
    for folder in folders:
        entry = folder / "SKILL.md"
        try:
            validate_frontmatter(entry)
        except (OSError, ValueError, yaml.YAMLError) as error:
            errors.append(f"{entry.relative_to(ROOT)}: {error}")

    skill_names = {path.name for path in folders}
    for doc in [ROOT / "README.md", *(ROOT / "skills").rglob("*.md")]:
        errors.extend(f"{doc.relative_to(ROOT)}: {error}" for error in validate_document(doc, skill_names))
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1

    print(f"Validated {len(folders)} skills and their internal links.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
