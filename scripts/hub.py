"""Read the personal hub's content, the one place this profile takes its facts from.

The hub (v1cferr/portfolio-weblog) keeps the career, the projects and the "now" log
as versioned YAML. This module reads that content the way the site does, so the
README and v1cferr.dev cannot disagree: change a fact there, and both follow.

Only en-us text is read. The profile is public and meant for people who do not
speak Portuguese.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

LOCALE = "en-us"
SITE = "https://v1cferr.dev"


def text(value: Any) -> str:
    """A localized field ({en-us: ..., pt-br: ...}) or a plain string, as en-us."""
    if isinstance(value, dict):
        value = value.get(LOCALE, "")
    return " ".join(str(value).split())


def load(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


@dataclass(frozen=True)
class Project:
    id: str
    title: str
    state: str
    hook: str
    proof: str
    repository: str | None
    category: str = ""
    technologies: tuple[str, ...] = ()
    featured: bool = False

    @property
    def url(self) -> str:
        # The hub page, not the repository: it exists for private repos too, and it
        # carries the case study the repository does not.
        return f"{SITE}/{LOCALE}/projects/{self.id}"


@dataclass(frozen=True)
class Hub:
    name: str
    handle: str
    aliases: list[str]
    location: str
    role: str
    organization: str
    summary: str
    specialties: list[str]
    # (label, items) per group, as the hub shows them since it grouped its focus (#173).
    specialty_groups: list[tuple[str, list[str]]]
    stack: list[str]
    links: dict[str, str]
    cv: str
    projects: list[Project]
    others: list[Project]
    now: list[str]
    now_date: str
    next: list[str]

    @property
    def tagline(self) -> str:
        """The summary's first sentence, the one line that says what the work is."""
        return re.split(r"[.:](?:\s|$)", self.summary, maxsplit=1)[0] + "."


def current_role(content: Path) -> tuple[str, str] | None:
    """The latest open position at an employer, the same rule as the hub's
    lib/current-role.ts: freelance is not an employer, and no end means current."""
    organizations = {o["id"]: o for o in load(content / "taxonomies" / "organizations.yaml")}
    open_positions = []
    for path in sorted((content / "experiences").glob("*.yaml")):
        experience = load(path)
        organization = organizations.get(experience.get("organization"))
        if organization is None or organization.get("kind") == "self-employed":
            continue
        for position in experience.get("positions", []):
            if position.get("start") is not None and position.get("end") is None:
                open_positions.append((str(position["start"]), text(position["title"]), organization["name"]))
    if not open_positions:
        return None
    _, title, organization = max(open_positions)
    return title, organization


def read(content: Path) -> Hub:
    profile = load(content / "profile" / "profile.yaml")

    role = current_role(content)
    title, organization = role if role else (text(profile["headline"]), "")

    tech_names = {t["id"]: t["name"] for t in load(content / "taxonomies" / "technologies.yaml")}

    projects = []
    for path in sorted((content / "projects").glob("*.yaml")):
        project = load(path)
        projects.append(Project(
            id=project["id"],
            title=project["title"],
            state=project.get("state", ""),
            hook=text(project.get("hook") or project.get("summary", "")),
            proof=text(project.get("proof", "")),
            repository=project.get("repository"),
            category=project.get("category", ""),
            technologies=tuple(tech_names.get(t, t) for t in project.get("technologies") or []),
            featured=bool(project.get("featured")),
        ))
    # Active work first, then whatever is finished or parked, alphabetical inside each.
    projects.sort(key=lambda p: (p.state != "active", p.title.lower()))
    featured = [p for p in projects if p.featured]
    # The second tier: work that is alive but not featured. Finished, paused,
    # archived and study work stays on the hub, where it has its own tabs.
    others = [p for p in projects if not p.featured and p.state in ("active", "experimental", "maintained")]

    # The newest "now" update is the file with the latest date in its name.
    updates = sorted(p for p in (content / "now").glob("*.yaml") if p.stem[:4].isdigit())
    latest = load(updates[-1]) if updates else {"date": "", "items": {}}
    upcoming = load(content / "now" / "next.yaml") if (content / "now" / "next.yaml").exists() else {}

    links = {link["label"]: link["url"] for link in profile.get("links", [])}

    # Specialties are groups ({label, items}) since the hub's #173; a flat list of strings
    # (the older shape) reads as one unlabelled group, so either shape works.
    raw = profile.get("specialties", [])
    if raw and isinstance(raw[0], dict):
        groups = [(text(g["label"]), [str(i) for i in g.get("items", [])]) for g in raw]
    else:
        groups = [("", [str(i) for i in raw])]

    return Hub(
        name=profile["name"],
        handle=profile["handle"],
        aliases=list(profile.get("aliases", [])),
        location=profile.get("location", ""),
        role=title,
        organization=organization,
        summary=text(profile["summary"]),
        specialties=[i for _, items in groups for i in items],
        specialty_groups=groups,
        stack=[s["label"] for s in profile.get("stack", [])],
        links=links,
        cv=SITE + profile["cv"] if profile.get("cv", "").startswith("/") else profile.get("cv", ""),
        projects=featured,
        others=others,
        now=[text(i) for i in (latest.get("items") or {}).get(LOCALE, [])],
        now_date=str(latest.get("date", "")),
        next=[text(i) for i in (upcoming.get("items") or {}).get(LOCALE, [])],
    )
