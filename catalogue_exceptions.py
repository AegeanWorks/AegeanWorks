"""Catalogue policy and exception ledger for the AegeanWorks dossier.

AIKit's Rust sync and this project's tests read the same file so they cannot
disagree about which repositories belong in the catalogue or which tags are
boilerplate. An exception is a reviewed, time-boxed record with an approver and
evidence; it is not a silent ignore list. A missing, malformed, unapproved or
expired record fails closed.
"""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_PATH = ROOT / ".aikit" / "catalogue-exceptions.json"
NAME = re.compile(r"^[A-Za-z0-9._-]{1,100}$")
KINDS = {"external_site", "omit", "no_artwork"}
REQUIRED = (
    "repo",
    "kind",
    "reason",
    "approved_by",
    "approved_at",
    "expires_at",
    "evidence",
)
ALLOWED = set(REQUIRED) | {"site"}


class CatalogueExceptionError(ValueError):
    """The catalogue exception ledger is missing, malformed or expired."""


def _parse_date(value: object, field: str, repo: str) -> date:
    try:
        return date.fromisoformat(str(value))
    except ValueError as error:
        raise CatalogueExceptionError(
            f"{repo}: {field} is not a real ISO date: {value!r}"
        ) from error


def load(path: str | Path | None = None, today: date | None = None) -> dict:
    """Load and validate the ledger. Raises on any unsafe state."""
    source = Path(path) if path is not None else DEFAULT_PATH
    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise CatalogueExceptionError(
            f"missing catalogue exception ledger: {source}"
        ) from error
    except json.JSONDecodeError as error:
        raise CatalogueExceptionError(f"{source} is not JSON: {error}") from error
    if not isinstance(data, dict):
        raise CatalogueExceptionError("catalogue exception ledger must be an object")
    if data.get("schema") != 1:
        raise CatalogueExceptionError("catalogue exception ledger schema must be 1")

    tags = data.get("omitted_tags")
    if (
        not isinstance(tags, list)
        or not tags
        or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
    ):
        raise CatalogueExceptionError(
            "omitted_tags must be a non-empty list of non-empty strings"
        )
    if len(set(tags)) != len(tags):
        raise CatalogueExceptionError("omitted_tags must be unique")

    records = data.get("exceptions")
    if not isinstance(records, list):
        raise CatalogueExceptionError("exceptions must be a list")

    day = today or date.today()
    by_kind: dict[str, dict[str, dict]] = {kind: {} for kind in KINDS}
    seen: set[str] = set()
    normalized: list[dict] = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise CatalogueExceptionError(f"exceptions[{index}] must be an object")
        unknown = set(record) - ALLOWED
        if unknown:
            raise CatalogueExceptionError(
                f"exceptions[{index}] has unknown fields: {sorted(unknown)}"
            )
        missing = [field for field in REQUIRED if field not in record]
        if missing:
            raise CatalogueExceptionError(
                f"exceptions[{index}] is missing: {', '.join(missing)}"
            )
        repo = str(record["repo"])
        if not NAME.fullmatch(repo):
            raise CatalogueExceptionError(
                f"exceptions[{index}].repo is not a repository name: {repo!r}"
            )
        if repo in seen:
            raise CatalogueExceptionError(f"{repo}: more than one exception record")
        seen.add(repo)
        kind = record["kind"]
        if kind not in KINDS:
            raise CatalogueExceptionError(f"{repo}: unknown exception kind {kind!r}")
        if kind == "external_site" and not str(record.get("site") or "").strip():
            raise CatalogueExceptionError(f"{repo}: external_site needs a site")
        if kind != "external_site" and record.get("site"):
            raise CatalogueExceptionError(
                f"{repo}: site is only valid for external_site"
            )
        for field in ("reason", "approved_by"):
            if not str(record.get(field) or "").strip():
                raise CatalogueExceptionError(f"{repo}: {field} must be non-empty")
        evidence = str(record.get("evidence") or "")
        if not evidence.startswith("https://") or any(
            char.isspace() for char in evidence
        ):
            raise CatalogueExceptionError(
                f"{repo}: evidence must be a single https URL"
            )
        approved = _parse_date(record.get("approved_at"), "approved_at", repo)
        expires = _parse_date(record.get("expires_at"), "expires_at", repo)
        if expires < approved:
            raise CatalogueExceptionError(
                f"{repo}: expires_at precedes approved_at"
            )
        if expires < day:
            raise CatalogueExceptionError(
                f"{repo}: exception expired on {expires.isoformat()}"
            )
        by_kind[kind][repo] = record
        normalized.append(record)

    return {
        "omitted_tags": list(tags),
        "exceptions": normalized,
        "external_site": by_kind["external_site"],
        "omit": by_kind["omit"],
        "no_artwork": by_kind["no_artwork"],
    }


def excluded_repos(data: dict) -> set[str]:
    """Repositories that must not appear in this site's catalogue."""
    return set(data["external_site"]) | set(data["omit"])


def no_artwork_repos(data: dict) -> set[str]:
    """Repositories catalogued without the authentic-artwork requirement."""
    return set(data["no_artwork"])
