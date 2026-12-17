"""Seam: src.states.to_text, check_identity and ingest.conversion_notes for D.C. Official Code section 38-2608, read from the Council's bulk XML
(github.com/DCCouncil/law-xml-codified, the file us/dc/council/code/titles/38/sections/38-2608.xml at commit
16f4863fb21ba899769dd630c2f2c3747a599c16) by the shared reader `src/open_law_xml.py`. By the owner's ruling of 2026-12-16 no page of
code.dccouncil.gov is requested. The fixture is the unchanged bytes the corpus Fetcher got from raw.githubusercontent.com. Expected lines are
written out from the file by hand, not derived by the code under test."""
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import yaml

from src import ingest, states

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "district-of-columbia"
COMMIT = "16f4863fb21ba899769dd630c2f2c3747a599c16"
URL = f"https://raw.githubusercontent.com/DCCouncil/law-xml-codified/{COMMIT}/us/dc/council/code/titles/38/sections/38-2608.xml"
HOST = "raw.githubusercontent.com"
SRC = {"id": "dc-code-38-2608", "jurisdiction": "district-of-columbia", "doc_type": "statute", "citation": "D.C. Official Code § 38-2608",
       "title": "Supervision of adult education program", "format": "xml", "url": URL, "identity_text": "§ 38-2608.",
       "unwritten_history": ["D.C. Law 21-160, effective 2016-10-08, section 4042"]}


def raw():
    return (FIX / "dc-code-38-2608.xml").read_bytes()


def read(slice_=None):
    return states.to_text(raw(), "xml", "statute", jurisdiction="district-of-columbia", slice_=slice_, host=HOST)


def test_the_section_is_its_heading_one_line_per_paragraph_with_the_numbering_first_and_the_credit_line():
    lines = read().splitlines()
    assert lines[:5] == [
        "§ 38-2608. Supervision of adult education program.",
        "(a) The OSSE shall be the state agency responsible for supervision of adult education and adult literacy.",
        lines[2],
        "(c) The transfer described in subsection (b) of this section shall be in accordance with section 7.",
        "(d) The Office of the State Superintendent of Education shall apply for federal funds as provided in the Adult Education Act, "
        "approved April 28, 1988 (102 Stat. 302; 20 U.S.C. § 1201 et seq.)."]
    assert lines[2].startswith("(b) All positions, personnel, property, records, and unexpended balances of appropriations")
    assert lines[5].startswith("(e)(1) Notwithstanding any other provision of law, the OSSE is authorized to establish fee rates for all adult education courses.")
    assert lines[5].endswith("in accordance with § 2-505. Following the adoption of the fee rates, the OSSE shall transmit a copy of the fee schedule to the Mayor and the Council.")
    assert lines[6].startswith("(2) All amounts received by the OSSE pursuant to this subsection") and lines[7].startswith("(3) Waivers, in whole or in part")
    assert lines[8].startswith("(f) OSSE shall provide funding for all costs associated with the 24-hour vocational education programs")
    assert lines[9] == ("(g) OSSE shall deem valid all diplomas awarded to residents who completed the requirements of the National External Diploma "
                        "Program at any time from January 1, 1980, through February 5, 2016, in the District of Columbia.")
    assert lines[10] == ("(Oct. 21, 2000, D.C. Law 13-176, § 7b; as added June 12, 2007, D.C. Law 17-9, § 302(g), 54 DCR 4102; "
                         "Sept. 14, 2011, D.C. Law 19-21, § 2023, 58 DCR 6226)")
    assert len(lines) == 11


def test_the_editors_annotations_are_not_in_the_text():
    text = read()
    for left_out in ("Adult literacy reporting", "Short title", "This section is referenced", "added subsec. (f)", "Applicability"):
        assert left_out not in text


def test_a_slice_is_cut_by_line_and_a_file_that_is_not_a_section_is_refused():
    assert read({"section_start": "(f)", "section_end_before": "(g)"}).splitlines()[0] == "§ 38-2608. Supervision of adult education program."
    with pytest.raises(ValueError):
        states.to_text(b"<html><body>Not found</body></html>", "xml", "statute", jurisdiction="district-of-columbia", slice_=None, host=HOST)


def test_the_file_is_the_cited_section():
    states.check_identity(SRC, read(), "xml")


@pytest.mark.parametrize("change", [{"citation": "D.C. Official Code § 38-2608.01"}, {"citation": "D.C. Official Code § 38-2609"},
                                    {"citation": "38-2608"}, {"url": URL.replace("38-2608.xml", "38-2609.xml")}])
def test_another_section_is_refused(change):
    with pytest.raises(ValueError, match="is not"):
        states.check_identity({**SRC, **change}, read(), "xml")


# ---- the curator note ------------------------------------------------------------------------------------------

def note(src=SRC):
    return ingest.conversion_notes(src, "xml", read())


def test_the_note_names_the_repository_the_commit_the_branch_the_official_page_as_text_and_the_notice():
    n = note()
    assert "github.com/DCCouncil/law-xml-codified" in n
    assert COMMIT in n and "titles/38/sections/38-2608.xml" in n and "publication/2026-05-23.2026-12-15" in n
    assert "https://code.dccouncil.gov/us/dc/council/code/sections/38-2608" in n and "not requested" in n
    assert "The codes and laws on this website are in the public domain. Please do not scrape. Instead, bulk download the HTML or XML." in n
    assert "holds no licence file at this commit" in n


def test_the_note_says_which_history_annotation_the_reader_cannot_write_and_so_the_credit_line_lacks():
    n = note()
    assert "D.C. Law 21-160, effective 2016-10-08, section 4042" in n and "not in the credit line" in n


def test_the_seed_entry_declares_exactly_the_history_annotations_the_reader_cannot_write():
    """The reader (corpus 1's, unchanged) writes a History annotation with words, or an empty one that has a `prefix`; an empty one with no prefix is
    returned as nothing. This reads the file by another path, and the seed entry must name each one."""
    ns = "{https://code.dccouncil.us/schemas/dc-library}"
    unwritten = [a for a in ET.fromstring(raw()).iter(ns + "annotation")
                 if a.get("type") == "History" and a.get("display") != "false" and not "".join(a.itertext()).strip() and not a.get("prefix")]
    assert [(a.get("doc"), a.get("eff"), a.get("path")) for a in unwritten] == [("D.C. Law 21-160", "2016-10-08", "§4042")]
    entry = next(e for e in yaml.safe_load((ROOT / "_meta" / "sources" / "district-of-columbia.yml").read_text(encoding="utf-8"))["sources"]
                 if e["id"] == "dc-code-38-2608")
    assert entry["unwritten_history"] == SRC["unwritten_history"]


def test_the_note_is_refused_for_a_file_not_pinned_to_a_commit_the_note_knows():
    with pytest.raises(ValueError, match="commit"):
        note({**SRC, "url": URL.replace(COMMIT, "main")})
    with pytest.raises(ValueError, match="commit"):
        note({**SRC, "url": URL.replace(COMMIT, "0" * 40)})
