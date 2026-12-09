#!/usr/bin/env python3
"""Fill the README's Nix module, featured projects and contact line from the hub.

The module used to be typed by hand, and it drifted from v1cferr.dev the moment
either one changed. Now the hand-written part lives in templates/module.nix, the
facts come from the hub's content, and this fills the @placeholders@ the way
Nix's substituteAll does. Edit the template for the shape, the hub for the facts,
and never the generated region in README.md.

meta.lastModified is left as the README has it: update_last_modified.py owns it,
because it comes from this repository's git history, not from the hub.

Usage: sync_from_hub.py <hub content dir>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hub as hubmod  # noqa: E402
import readme_regions  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "module.nix"
LAST_MODIFIED = re.compile(r'lastModified\s*=\s*"(\d{4}-\d{2}-\d{2})"')


def nix_string(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"').replace("${", "\\${") + '"'


def attrs(pairs: list[tuple[str, str]], indent: int) -> str:
    """Aligned `key = "value";` lines, the way the rest of the module is written."""
    width = max(len(k) for k, _ in pairs)
    pad = " " * indent
    return "\n".join(f"{pad}{k.ljust(width)} = {nix_string(v)};" for k, v in pairs)


def nix_list(items: list[str], prefix: str) -> str:
    """Inline when it fits a GitHub code block without scrolling, wrapped otherwise."""
    words = [nix_string(i) for i in items]
    inline = "[ " + " ".join(words) + " ]"
    if len(prefix) + len(inline) <= 92:
        return inline
    rows, row = [], "   "
    for word in words:
        if len(row) + 1 + len(word) > 88 and row.strip():
            rows.append(row)
            row = "   "
        row += " " + word
    rows.append(row)
    return "[\n" + "\n".join(rows) + "\n  ]"


def module(h: hubmod.Hub, last_modified: str) -> str:
    identity = [("name", h.name), ("handle", h.handle), ("role", h.role)]
    if h.organization:
        identity.append(("at", h.organization))
    identity.append(("location", h.location))

    email = h.links.get("Email", "").removeprefix("mailto:")
    meta = [
        ("homepage", hubmod.SITE),
        ("setup", f"{hubmod.SITE}/{hubmod.LOCALE}/setup"),
        ("linkedin", h.links.get("LinkedIn", "")),
        ("cv", h.cv),
        ("email", email),
    ]
    # lastModified sits in the same block, so it takes part in the alignment.
    width = max(len(k) for k, _ in meta + [("lastModified", "")])
    meta_lines = "\n".join(f"    {k.ljust(width)} = {nix_string(v)};" for k, v in meta)

    filled = {
        "identity": attrs(identity, 4),
        "focus": nix_list(h.specialties, "  focus    = "),
        "projects": nix_list([p.id for p in h.projects], "  projects = "),
        "now": "\n".join(f"    {nix_string(i)}" for i in h.now) or "    # nothing logged",
        "next": "\n".join(f"    {nix_string(i)}" for i in h.next) or "    # nothing planned",
        "meta": meta_lines,
        "lastModified": last_modified,
    }
    text = TEMPLATE.read_text(encoding="utf-8")
    text = text.replace('    lastModified = "@lastModified@"',
                        f'    {"lastModified".ljust(width)} = "@lastModified@"')
    for key, value in filled.items():
        text = text.replace(f"@{key}@", value)
    leftover = re.findall(r"@[a-zA-Z]+@", text)
    if leftover:
        raise ValueError(f"template has unfilled placeholders: {', '.join(leftover)}")
    return f"```nix\n{text.rstrip()}\n```"


def projects(h: hubmod.Hub) -> str:
    lines = ["### Featured work", ""]
    for p in h.projects:
        state = "" if p.state == "active" else f" · *{p.state}*"
        lines.append(f"- **[{p.title}]({p.url})**{state}: {p.hook}")
        if p.proof:
            lines.append(f"  <sub>{p.proof}</sub>")
    lines += ["", f"Every project, with its case study: [v1cferr.dev/projects]({hubmod.SITE}/{hubmod.LOCALE}/projects)"]
    return "\n".join(lines)


def contact(h: hubmod.Hub) -> str:
    email = h.links.get("Email", "").removeprefix("mailto:")
    parts = [
        f"[v1cferr.dev]({hubmod.SITE})",
        f"[setup]({hubmod.SITE}/{hubmod.LOCALE}/setup)",
        f"[LinkedIn]({h.links.get('LinkedIn', '')})",
        f"[CV]({h.cv})",
        f"[{email}](mailto:{email})",
    ]
    return " · ".join(parts)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    h = hubmod.read(Path(sys.argv[1]))
    text = readme_regions.README.read_text(encoding="utf-8")
    found = LAST_MODIFIED.search(text)
    last_modified = found.group(1) if found else "1970-01-01"
    try:
        updated = readme_regions.replace(text, "module", module(h, last_modified))
        updated = readme_regions.replace(updated, "projects", projects(h))
        updated = readme_regions.replace(updated, "contact", contact(h))
    except readme_regions.MissingRegion as missing:
        print(f"error: README has no {missing} region", file=sys.stderr)
        return 1
    changed = readme_regions.write_if_changed(readme_regions.README, updated)
    print("hub: README updated" if changed else "hub: nothing to do")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
