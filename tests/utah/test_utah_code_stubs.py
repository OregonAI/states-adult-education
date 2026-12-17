"""Seam: the Utah seed list's four Utah Code entries (le.utah.gov). The owner's ruling of 2026-12-15 (docs/spec.md, Corpus rules 15) lets a statute be held although the Legislature's
terms of use bar commercial use without attribution, so the terms no longer block these entries. The address each entry names answers with a script shell that holds no code text and prints
no address that serves it (the shell's script names a version file, a file name and not an address), and the corpus fetches no composed address (Access), so the stubs stay and say so.
The fixture is the unchanged bytes of the shell the Fetcher returned for 53E-10-202 on 2026-12-16 (the other three entries' shells are the same page with their own file name)."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
SEED = yaml.safe_load((ROOT / "_meta" / "sources" / "utah.yml").read_text(encoding="utf-8"))
SHELL = (ROOT / "tests" / "fixtures" / "utah" / "le-utah-code-section-shell-53e-10-202.html").read_text(encoding="utf-8")
CODE = {e["id"]: e for e in SEED["sources"] if e["url"].startswith("https://le.utah.gov/")}
TERMS_SENTENCES = ("anyone may view, copy, or distribute information found on a legislative web site for personal use without owing an obligation to the Legislature. "
                   "A person or entity may not use any part of the information on a legislative web site for commercial purposes or publish the information for commercial gain "
                   "without proper attribution of source.")


def flat(text):
    return " ".join(text.split())


def test_the_four_utah_code_entries_are_stubs_and_no_document_or_snapshot_of_them_exists():
    assert set(CODE) == {"ut-code-53e-10-part2", "ut-code-53e-10-202", "ut-code-53e-10-205", "ut-code-53f-2-401"}
    for sid, e in CODE.items():
        assert e["stub"] is True and e["doc_type"] == "statute" and e["issuing_body"], sid
        assert not list((ROOT / "_meta" / "snapshots").glob(f"{sid}.*")) and not list(ROOT.glob(f"statutes/utah/{sid}.md")), sid


def test_each_stub_says_the_notice_no_longer_blocks_it_and_the_script_shell_does_and_names_what_would_lift_it():
    for sid, e in CODE.items():
        reason = flat(e["stub_reason"])
        assert "The Legislature's terms of use no longer block this entry (owner ruling of 2026-12-15" in reason, sid
        assert "script shell" in reason and "holds no code text" in reason and "no address that serves the text" in reason, sid
        assert TERMS_SENTENCES in reason, sid                       # the terms, as the seed file recorded them, word for word
        assert "Lift:" in reason and "owner" in reason.split("Lift:")[1], sid
        assert "not requested" not in reason.lower(), sid


def test_the_shell_the_entry_addresses_answer_with_holds_no_code_text_and_no_address_for_it():
    assert '<div id="viewbox"></div>' in SHELL                              # where the page's script would put the section
    assert re.findall(r"versionArr = \[\s*\[('[^']*'),", SHELL) == ["'C53E-10-S202_2019051420190514.html'"]       # a file name, with no path or host
    hrefs = re.findall(r'(?:href|src)="([^"]*)"', SHELL)
    assert not [h for h in hrefs if h.lower().endswith(".pdf") or "C53E-10-S202" in h]
    for words in ("Department of Corrections", "adult education", "Adult Education"):
        assert words not in SHELL
    assert '<a href="/documents/disclaimer.htm">Terms of Use</a>' in SHELL


def test_the_seed_file_records_the_four_requests_of_2026_12_16_and_the_terms_page_it_does_not_request_again():
    left_out = flat(" ".join(x["text"] for x in SEED["left_out"]))
    assert "2026-12-16" in left_out and "4 requests" in left_out and "HTTP 200" in left_out
    assert "https://le.utah.gov/documents/disclaimer.htm" in left_out and TERMS_SENTENCES in left_out
    assert "version file" in left_out and "composed" in left_out
