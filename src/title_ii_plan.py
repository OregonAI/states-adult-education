"""The Title II (AEFLA) items of a state's WIOA plan on the DOL State Plan Portal (wioaplans.dol.gov), shared by the state modules
that hold them (Washington, Massachusetts, Indiana). Written for this corpus; Oregon's module holds its own earlier copy of
the same functions (src/states/oregon.py, unchanged: the brief for the three-state pilot kept every Oregon document and snapshot byte-identical, so the move of Oregon onto this module is left to the owner; the three state notes in docs/research/<state>-adult-education-and-sources.md name the shared module).

A state module calls these from its hooks (src/states/__init__.py): `to_text`, `check_identity`, `source_version`, `notes`,
`snapshot`, `extra_notes`. A document is one portal node, or (the forms group, docs/spec.md Open table G4) a merge of several
nodes whose snapshot is each node's bytes behind a line `<!-- <marker>: <address> -->`."""
from __future__ import annotations

import re

from src import dol_portal
from src.ingest_common import _squash

PLAN_CYCLE = re.compile(r"^[^|]*? (PYs \d{4}-\d{4}(?: \(Mod\))?) - ")
NOT_SAVED = "Narrative not saved yet."

NOTES = (
    "Text taken from the plan-portal node for the item: the plan, section and item names the page title prints, the "
    "plan-modification label the node prints, the node's heading, then the state's answer (the node's current answer), one "
    "line per paragraph, list item and table row (a table row's cells are joined by ' | '; a bullet is written with a dot). "
    "The federal Plan Guide prompt that the portal prints above the answer in its own element, the link to the earlier "
    "cycle's narrative, the plan navigation and the footer are not read. Nothing the state typed is taken out: wording the "
    "state pasted from the prompt stays as it published it (docs/spec.md, Open table, G6).")


def node_to_text(raw: bytes) -> str:
    """One Title II node: `dol_portal.portal_blocks_to_text` (the shared reader, unchanged), refused when the node has no
    answer or the portal's placeholder for one."""
    text = dol_portal.portal_blocks_to_text(raw)
    lines = text.splitlines()
    head = 3 if b'class="plan-mod-year"' in raw else 2                 # page title, the modification label, then the heading
    answer = lines[head:]
    if not answer or answer == [NOT_SAVED]:
        raise ValueError("portal node has no answer: it prints nothing, or says the narrative is not saved")
    return text


def _node_marker(marker: str) -> re.Pattern:
    return re.compile(rb"(?m)^<!-- " + re.escape(marker.encode()) + rb": (\S+) -->\n")


def title_ii_to_text(raw: bytes, marker: str) -> str:
    """A Title II item is one portal node; a merged document is its nodes' texts in snapshot order, one blank line between."""
    pattern = _node_marker(marker)
    if not pattern.match(raw):
        return node_to_text(raw)
    marks = list(pattern.finditer(raw))
    return "\n".join(node_to_text(raw[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(raw))])
                     for i, m in enumerate(marks))


def check_title_ii(src, text, what_is):
    """A node is the cited item when its first line opens with the plan name the seed entry gives (`identity_text`, as the
    portal prints it) and a line of its own is the item's heading as the seed title gives it. A merged document (one with
    `bundle_urls`) must print one such first line for each of its nodes; the heading is checked only for a single node."""
    plan = src.get("identity_text") or ""
    lines = text.splitlines()
    firsts = [l for l in lines if l.startswith(f"{plan} - ")] if plan else []
    want = 1 + len(src.get("bundle_urls") or [])
    if len(firsts) != want:
        raise ValueError(f"{src['id']}: {what_is} is not the cited block: it prints {len(firsts)} node title line(s) "
                         f"opening with {plan!r}, the entry names {want}")
    if not src.get("bundle_urls") and _squash(src["title"]) not in {_squash(l) for l in lines}:
        raise ValueError(f"{src['id']}: {what_is} is not the cited block: no line is its heading {src['title']!r}")
    return True


def source_version(text: str) -> str | None:
    """The plan cycle as the node's first line prints it (`PYs 2026-2027 (Mod)`, `PYs 2024-2027`)."""
    m = PLAN_CYCLE.match(text.split("\n", 1)[0])
    return m.group(1) if m else None


def snapshot(src, fetcher, dest, refetch, marker: str):
    """A merged document: every node's own bytes in the order the entry names them (`url`, then `bundle_urls`), each behind a
    line `<!-- <marker>: <address> -->`. A node that is not served is an error and nothing is kept. An entry with no
    `bundle_urls` is the shared one-GET fetch (None)."""
    urls = src.get("bundle_urls")
    if not urls:
        return None
    if dest.is_file() and not refetch:
        return dest.read_bytes(), False
    records = []
    for address in [src["url"], *urls]:
        body = fetcher.get(address).body
        records.append(f"<!-- {marker}: {address} -->\n".encode() + body + (b"" if body.endswith(b"\n") else b"\n"))
    raw = b"".join(records)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)
    return raw, True


def bundle_note(src) -> str:
    if src["doc_type"] == "title_ii_plan" and src.get("bundle_urls"):
        nodes = [src["url"], *src["bundle_urls"]]
        return (f" This document merges {len(nodes)} nodes of the plan that the portal prints as separate items of the "
                f"group, each read as above and set one after the other, a blank line between them, in the order the plan "
                f"page lists them. source_url is the first node's address, {nodes[0]}; the others are " + ", ".join(nodes[1:]) + ".")
    return ""
