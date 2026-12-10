#!/usr/bin/env python3
"""Draw one card per featured project, and lay them out in the README.

A list rendered the hub's proof line as a tiny <sub> glued to the end of the
hook. A card gives every part its own place: title, state, the hook, the proof
on its own line, and the stack at the bottom, in the hero's visual language.

Links inside an SVG are dead in a README (GitHub serves it as an <img>), so
each card is its own image inside its own <a>, pointing at the project's page
on the hub. assets/projects/ mirrors the featured list: a project that stops
being featured loses its card files.

A thin bar along each card's bottom edge shows the repository's languages,
the same data and colours the hub draws under its cards (ADR 0017 there).
Only public repositories get one, as on the hub. If GitHub cannot be reached,
no card is touched: a card without its bar for a day would be a false change.

Under the featured row, a second tier lists the rest of the live work
(active, experimental, maintained) as compact cards.

Usage: GITHUB_TOKEN=... render_projects.py <hub content dir>
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hub as hubmod  # noqa: E402
import readme_regions  # noqa: E402
from render_hero import MONO, MONO_EM, SANS, THEMES  # noqa: E402

ASSETS = Path(__file__).resolve().parent.parent / "assets" / "projects"

WIDTH = 290
PAD = 20
INNER = WIDTH - 2 * PAD
# Proportional text cannot be measured without a browser. 0.5em is about the
# average glyph of the system sans fonts on this kind of prose; the 20px padding
# absorbs a line that runs slightly long.
SANS_EM = 0.5
HOOK_SIZE, HOOK_LEAD, HOOK_LINES = 13, 19, 4
PROOF_SIZE, PROOF_LEAD, PROOF_LINES = 11, 16, 3
CHIP_SIZE = 10.5
STATE_COLOR = {"dark": "#3fb950", "light": "#1a7f37"}
BAR = 5
# The compact tier gives up one hook line and one proof line for height.
COMPACT = {"hook_lines": 3, "proof_lines": 2, "title": 15}
FULL = {"hook_lines": HOOK_LINES, "proof_lines": PROOF_LINES, "title": 17}

Languages = list[tuple[str, float, str]]

QUERY = """
query($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) {
    isPrivate
    languages(first: 20, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } }
  }
}
"""


def fetch_languages(repository: str, token: str) -> Languages:
    """Shares of a public repository's languages; under 1% folds into Other, as on the hub."""
    owner, name = repository.split("/", 1)
    body = json.dumps({"query": QUERY, "variables": {"owner": owner, "name": name}}).encode()
    request = urllib.request.Request(
        "https://api.github.com/graphql", data=body,
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-readme-refresh"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    repo = (payload.get("data") or {}).get("repository")
    if repo is None:
        if payload.get("errors"):
            # A repository that went away is not a failure; anything else is.
            if all(e.get("type") == "NOT_FOUND" for e in payload["errors"]):
                return []
            raise RuntimeError(payload["errors"][0].get("message", "GraphQL error"))
        return []
    if repo["isPrivate"]:
        return []
    edges = repo["languages"]["edges"]
    total = sum(e["size"] for e in edges)
    if not total:
        return []
    shares = [(e["node"]["name"], e["size"] / total, e["node"]["color"] or "#8b949e") for e in edges]
    kept = [x for x in shares if x[1] >= 0.01]
    rest = sum(x[1] for x in shares if x[1] < 0.01)
    if rest:
        kept.append(("Other", rest, "#8b949e"))
    # Whole percentages: bytes move with every commit, and exact shares would redraw
    # every card daily for changes nobody can see.
    rounded = [(n, round(share * 100) / 100, color) for n, share, color in kept]
    return [x for x in rounded if x[1] > 0]


def wrap(text: str, width: float, em: float, size: float, limit: int) -> list[str]:
    """Greedy word wrap by estimated width, with an ellipsis past the line limit."""
    per_line = max(1, int(width / (size * em)))
    # A separator stays at the end of its line, never opening the next one.
    words: list[str] = []
    for word in text.split():
        if word == "·" and words:
            words[-1] += " ·"
        else:
            words.append(word)
    lines: list[str] = []
    line = ""
    for word in words:
        candidate = f"{line} {word}".strip()
        if len(candidate) <= per_line:
            line = candidate
            continue
        lines.append(line)
        line = word
    if line:
        lines.append(line)
    if len(lines) > limit:
        lines = lines[:limit]
        last = lines[-1]
        while len(last) + 1 > per_line and " " in last:
            last = last.rsplit(" ", 1)[0]
        lines[-1] = last.rstrip(".,;:") + "…"
    return lines


CHIP_H, CHIP_GAP, CHIP_ROWS = 22, 6, 2


def chip_width(label: str) -> float:
    return len(label) * CHIP_SIZE * MONO_EM + 16


def chips(p: hubmod.Project) -> list[list[str]]:
    """The technologies in up to two rows, in the hub's order; what still does not fit
    becomes "+N" at the end. The full list is in the card's title and alt text.

    A project without technologies gets no chips: its category is already on the
    line under the title, and repeating it would only fill space."""

    def pack(labels: list[str]) -> list[list[str]]:
        rows: list[list[str]] = [[]]
        used = 0.0
        for label in labels:
            w = chip_width(label)
            if rows[-1] and used + CHIP_GAP + w > INNER:
                rows.append([])
                used = 0.0
            used += (CHIP_GAP if rows[-1] else 0) + w
            rows[-1].append(label)
        return rows

    labels = list(p.technologies)
    for count in range(len(labels), 0, -1):
        shown = labels[:count] + ([f"+{len(labels) - count}"] if count < len(labels) else [])
        rows = pack(shown)
        if len(rows) <= CHIP_ROWS:
            return rows
    return []


def layout(p: hubmod.Project, mode: dict) -> tuple[list[str], list[str]]:
    hook = wrap(p.hook, INNER, SANS_EM, HOOK_SIZE, mode["hook_lines"])
    proof = wrap(p.proof, INNER, MONO_EM, PROOF_SIZE, mode["proof_lines"]) if p.proof else []
    return hook, proof


def chip_block(p: hubmod.Project) -> int:
    rows = len(chips(p))
    return rows * CHIP_H + max(0, rows - 1) * CHIP_GAP


def body_height(p: hubmod.Project, mode: dict) -> int:
    hook, proof = layout(p, mode)
    return 74 + HOOK_LEAD * len(hook) + (8 + PROOF_LEAD * len(proof) if proof else 0)


def describe(p: hubmod.Project, langs: Languages | None = None) -> str:
    parts = [f"{p.title} ({p.state}, {p.category}): {p.hook}"]
    if p.proof:
        parts.append(p.proof + ".")
    if p.technologies:
        parts.append("Built with " + ", ".join(p.technologies) + ".")
    if langs:
        parts.append("Languages: " + ", ".join(f"{n} {share * 100:.0f}%" for n, share, _ in langs) + ".")
    return " ".join(parts)


def svg(p: hubmod.Project, theme: str, height: int, langs: Languages, mode: dict) -> str:
    c = THEMES[theme]
    hook, proof = layout(p, mode)
    title_size = mode["title"] if len(p.title) * mode["title"] * 0.6 <= INNER else mode["title"] - 2

    out = []
    y = 74
    for line in hook:
        y += HOOK_LEAD
        out.append(f'  <text class="sans" x="{PAD}" y="{y - 6}" font-size="{HOOK_SIZE}" fill="{c["fg"]}">{escape(line)}</text>')
    if proof:
        y += 8
        for line in proof:
            y += PROOF_LEAD
            out.append(f'  <text class="mono" x="{PAD}" y="{y - 5}" font-size="{PROOF_SIZE}" fill="{c["nix"]}">{escape(line)}</text>')

    rows = chips(p)
    chip_y = height - PAD - (BAR if langs else 0) - chip_block(p)
    for r, row in enumerate(rows):
        x = float(PAD)
        y = chip_y + r * (CHIP_H + CHIP_GAP)
        for label in row:
            w = chip_width(label)
            out.append(
                f'  <rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{CHIP_H}" rx="11" fill="{c["chip"]}" stroke="{c["edge"]}"/>\n'
                f'  <text class="mono" x="{x + w / 2:.1f}" y="{y + 15}" font-size="{CHIP_SIZE}" text-anchor="middle" fill="{c["dim"]}">{escape(label)}</text>'
            )
            x += w + CHIP_GAP

    bar = ""
    if langs:
        segments, x = [], 0.0
        for _, share, color in langs:
            w = WIDTH * share
            segments.append(f'    <rect x="{x:.2f}" y="{height - BAR}" width="{w + 0.5:.2f}" height="{BAR}" fill="{color}"/>')
            x += w
        bar = (
            f'  <clipPath id="card-{p.id}"><rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="12"/></clipPath>\n'
            f'  <g clip-path="url(#card-{p.id})">\n' + "\n".join(segments) + "\n  </g>"
        )

    state_color = STATE_COLOR[theme] if p.state == "active" else c["dim"]
    label = escape(describe(p, langs), {'"': "&quot;"})
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" height="{height}" role="img"
     aria-label="{label}">
  <!-- Generated by scripts/render_projects.py from the hub's content. Edit the hub, not this file. -->
  <title>{escape(p.title)}</title>
  <desc>{escape(describe(p, langs))}</desc>
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
  </style>

  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="12" fill="{c["panel"]}" stroke="{c["edge"]}"/>
  <text class="sans" x="{PAD}" y="38" font-size="{title_size}" font-weight="700" fill="{c["fg"]}">{escape(p.title)}</text>
  <circle cx="{PAD + 4}" cy="54" r="4" fill="{state_color}"/>
  <text class="mono" x="{PAD + 14}" y="58" font-size="11" fill="{c["dim"]}">{escape(p.state)} · {escape(p.category)}</text>
{chr(10).join(out)}
{bar}
</svg>
"""


def row(projects: list[hubmod.Project], langs: dict[str, Languages]) -> str:
    cards = []
    for p in projects:
        alt = escape(describe(p, langs.get(p.id)), {'"': "&quot;"})
        # The native tooltip on hover: every technology, since the chips may fold into "+N".
        stack = ", ".join(p.technologies) if p.technologies else p.category
        tip = escape(f"{p.title}: {stack}", {'"': "&quot;"})
        cards.append(
            f'<a href="{p.url}"><picture>'
            f'<source media="(prefers-color-scheme: dark)" srcset="assets/projects/{p.id}-dark.svg">'
            f'<img src="assets/projects/{p.id}-light.svg" width="32%" alt="{alt}" title="{tip}">'
            "</picture></a>"
        )
    return "\n".join(cards)


def readme_block(h: hubmod.Hub, langs: dict[str, Languages]) -> str:
    parts = ["### Featured work", "", row(h.projects, langs)]
    if h.others:
        parts += ["", "### More projects", "", row(h.others, langs)]
    parts += ["", f"Every project, with its case study: [v1cferr.dev/projects]({hubmod.SITE}/{hubmod.LOCALE}/projects)"]
    return "\n".join(parts)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    h = hubmod.read(Path(sys.argv[1]))
    token = os.environ.get("GITHUB_TOKEN", "")
    if not token:
        print("warning: no GITHUB_TOKEN; project cards left as they were", file=sys.stderr)
        return 0
    langs: dict[str, Languages] = {}
    try:
        for p in h.projects + h.others:
            langs[p.id] = fetch_languages(p.repository, token) if p.repository else []
    except Exception as exc:  # noqa: BLE001 - any failure means "keep the cards we have"
        print(f"warning: GitHub API unavailable ({exc}); project cards left as they were", file=sys.stderr)
        return 0

    ASSETS.mkdir(parents=True, exist_ok=True)
    touched, wanted = [], set()
    for tier, mode in ((h.projects, FULL), (h.others, COMPACT)):
        # Every card in a row gets the same height, so the row reads as one band.
        height = max((body_height(p, mode) + chip_block(p) for p in tier), default=0) + 14 + PAD + BAR
        for p in tier:
            for theme in THEMES:
                path = ASSETS / f"{p.id}-{theme}.svg"
                wanted.add(path.name)
                if readme_regions.write_if_changed(path, svg(p, theme, height, langs[p.id], mode)):
                    touched.append(path.name)
    for stale in sorted(ASSETS.glob("*.svg")):
        if stale.name not in wanted:
            stale.unlink()
            touched.append(f"-{stale.name}")

    text = readme_regions.README.read_text(encoding="utf-8")
    try:
        updated = readme_regions.replace(text, "projects", readme_block(h, langs))
    except readme_regions.MissingRegion:
        print("error: README has no projects region", file=sys.stderr)
        return 1
    if readme_regions.write_if_changed(readme_regions.README, updated):
        touched.append("README.md")
    print(f"projects: updated {', '.join(touched)}" if touched else "projects: nothing to do")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
