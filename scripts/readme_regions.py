"""Replace the generated regions of README.md, and nothing else.

A region is the text between <!-- BEGIN:name --> and <!-- END:name -->. Both are
HTML comments, so GitHub renders neither, and everything outside them stays
hand-written. A missing region is an error rather than a silent no-op: a script
that thinks it updated the profile when it did not is how a README starts lying.
"""

from __future__ import annotations

import re
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"


class MissingRegion(LookupError):
    pass


def pattern(name: str) -> re.Pattern[str]:
    return re.compile(rf"(<!-- BEGIN:{name} -->\n)(.*?)(<!-- END:{name} -->)", re.S)


def read_region(text: str, name: str) -> str:
    match = pattern(name).search(text)
    if match is None:
        raise MissingRegion(name)
    return match.group(2)


def replace(text: str, name: str, body: str) -> str:
    if not pattern(name).search(text):
        raise MissingRegion(name)
    body = body.rstrip("\n") + "\n"
    return pattern(name).sub(lambda m: m.group(1) + body + m.group(3), text, count=1)


def write_if_changed(path: Path, text: str) -> bool:
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True
