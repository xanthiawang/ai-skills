"""Local stub of upstream `scripts/dispatch_panel_claim_audit.py`.

Installed for Zixin's copy of the `academic-paper-reviewer` skill on 2026-11-28.
Upstream is the maintainers' held-out evaluation runner: it starts the codex,
agy and claude command-line tools, posts prompts to the Gemini API and reads a
Claude OAuth token from ~/.config/ars-889/oauth_token. The reviewer skill uses
none of that. `audit_panel_claims.py` and `check_author_letter.py` import five
pure text helpers from it, so this file keeps only those helpers and the
constants they read, copied verbatim from upstream commit 2ca37dc at the line
numbers noted below. Everything else was removed. See ../SOURCE.md.
"""
from __future__ import annotations

# upstream lines 49, 57 and 63
import json
import unicodedata
from typing import Any, Callable

# upstream lines 75-77
VERDICTS = ("true", "false", "not_verifiable")
SEVERITIES = ("cosmetic", "minor", "major", "fundamental")
EVIDENCE = ("contradiction", "absent_quotation")


# upstream lines 230-238
def _norm(text: str) -> str:
    # NFC first (#1074): most CJK compatibility ideographs (U+F900-U+FAFF)
    # have a canonical decomposition to a standard character, so after NFC
    # they compare equal to the character a judge or reviewer writes. The
    # twelve with no decomposition, such as U+FA11, stay as they are. NFC,
    # not NFKC: full-width letters and digits stay distinct.
    text = unicodedata.normalize("NFC", str(text))
    return " ".join(text.replace("“", '"').replace("”", '"')
                    .replace("‘", "'").replace("’", "'").replace('"', "").split()).casefold()


# upstream lines 803-866
def json_lines(text: str) -> list[dict[str, Any]]:
    """Every line of ``text`` that is one JSON object; other lines are ignored."""
    rows = []
    for line in text.split("\n"):
        line = line.strip().strip("`")
        if line.startswith("{") and line.endswith("}"):
            try:
                value = json.loads(line)
            except ValueError:
                continue
            if isinstance(value, dict):
                rows.append(value)
    return rows


def _row_problem(row: dict[str, Any]) -> str | None:
    if row.get("verdict") not in VERDICTS:
        return "verdict"
    if row.get("severity") not in SEVERITIES:
        return "severity"
    if row["verdict"] == "false":
        if row.get("evidence") not in EVIDENCE:
            return "evidence"
        for field in ("quote", "locator"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                return field
    return None


def read_verdicts(text: str, item_ids: list[str]) -> tuple[dict[str, dict[str, Any]], str | None]:
    """Return ({item_id: row}, problem). Every item needs exactly one line that
    passes the schema; a second line for an item, or a line that fails it, is a
    problem."""
    rows: dict[str, dict[str, Any]] = {}
    problems: list[str] = []
    wanted = set(item_ids)
    for row in json_lines(text):
        cid = row.get("claim_id")
        if not isinstance(cid, str) or cid not in wanted:
            continue
        if cid in rows:
            problems.append(f"{cid} answered twice")
            continue
        bad = _row_problem(row)
        if bad:
            problems.append(f"{cid} has an invalid {bad}")
            continue
        rows[cid] = row
    missing = [i for i in item_ids if i not in rows and not any(p.startswith(i + " ") for p in problems)]
    if missing:
        problems.append(f"{len(missing)} of {len(item_ids)} items have no verdict line")
    return rows, ("; ".join(problems[:5]) if problems else None)


def evidence_ok(row: dict[str, Any], claim_text: str, manuscript: str) -> bool:
    """The mechanical check on a ``false`` verdict's evidence (rubric V1)."""
    quote = _norm(row.get("quote") or "")
    if not quote:
        return False
    if row.get("evidence") == "contradiction":
        return quote in _norm(manuscript)
    if row.get("evidence") == "absent_quotation":
        return quote in _norm(claim_text) and quote not in _norm(manuscript)
    return False


# upstream lines 1055-1056
def _item_line(item_id: str, text: str) -> str:
    return json.dumps({"claim_id": item_id, "text": text}, ensure_ascii=False)
