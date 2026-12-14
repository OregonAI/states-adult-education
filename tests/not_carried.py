"""The tests copied from corpus 1 that cannot run in this corpus, each with what it needs and this corpus lacks.
The copied test files are corpus 1's bytes (src/COPIED.md); these tests are skipped by name, never edited, never deleted. Each
is listed with its reason in docs/research/12-framework-adaptations.md, and tests/test_not_carried.py keeps both honest. A state
module or document added here later that makes one runnable lifts its entry in the same change."""

NOT_CARRIED = {
    "tests/test_dol_portal.py::test_without_a_prompt_rule_every_word_of_the_answer_is_kept":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_block_is_the_names_the_page_prints_then_the_states_narrative":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_prompt_rule_drops_the_prompt_the_state_pasted_and_keeps_the_states_own_words":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_the_stream_reader_reads_the_answer_as_lines_with_the_page_title_first[de-perkins-plan-b]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_the_stream_reader_reads_the_answer_as_lines_with_the_page_title_first[de-perkins-plan-c]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_the_stream_reader_reads_the_answer_as_lines_with_the_page_title_first[de-perkins-plan-d]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_the_stream_reader_reads_the_answer_as_lines_with_the_page_title_first[id-perkins-plan-a]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_short_line_of_the_states_own_text_is_not_dropped_with_the_prompt_lines_around_it":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_numbered_item_of_the_states_keeps_its_number_from_the_portals_list_start":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_heading_the_state_set_in_bold_is_kept_though_its_words_are_a_title_of_the_plan_guide":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_the_guides_item_titles_pasted_with_their_label_are_still_left_out":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_bullet_of_the_states_own_that_begins_in_the_guides_words_is_kept_whole":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_the_guide_item_labels_the_state_typed_before_its_prompts_do_not_hide_them":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_footnote_number_the_state_typed_before_the_guides_footnote_does_not_hide_it":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_the_words_a_state_set_before_a_pasted_text_box_are_dropped_with_it_when_they_read_on_into_it":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_heading_the_state_numbered_in_its_own_outline_is_kept_though_it_reads_on_into_the_guides_prompt":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_page_that_declares_iso_8859_1_is_read_as_windows_1252_as_browsers_do":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_block_that_prints_guide_wording_in_its_body_stays_a_stub_and_its_reason_names_the_lines[sd-perkins-plan-c]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_block_that_prints_guide_wording_in_its_body_stays_a_stub_and_its_reason_names_the_lines[tx-perkins-plan-b]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_block_that_prints_guide_wording_in_its_body_stays_a_stub_and_its_reason_names_the_lines[tx-perkins-plan-c]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_block_that_prints_guide_wording_in_its_body_stays_a_stub_and_its_reason_names_the_lines[va-perkins-plan-c]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_prompt_the_state_retyped_with_career_technical_education_for_cte_is_dropped":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_short_heading_that_spells_cte_out_is_not_taken_for_a_prompt":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_prompt_of_another_block_pasted_into_the_answer_is_dropped":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_the_guide_prompts_the_reader_knows_are_the_ones_the_held_portal_pages_print":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_paragraph_whose_every_sentence_is_a_sentence_of_the_prompt_is_dropped_though_the_state_added_one":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_pennsylvania_block_c_still_carries_the_reserve_funds_prompt_so_it_stays_a_stub":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_lifted_block_holds_no_reserve_funds_prompt[oh-perkins-plan-d]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_lifted_block_holds_no_reserve_funds_prompt[pa-perkins-plan-b]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_block_the_reader_now_reads_clean_is_a_document_and_holds_no_long_run_of_the_guides_words[oh-perkins-plan-d]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_dol_portal.py::test_a_block_the_reader_now_reads_clean_is_a_document_and_holds_no_long_run_of_the_guides_words[pa-perkins-plan-b]":
        "reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold",
    "tests/test_pdf_columns.py::test_a_two_panel_page_is_the_panel_rules_alone":
        "reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold",
    "tests/test_pdf_columns_checks.py::test_missouri_refuses_a_chapter_whose_clearance_is_gone":
        "needs corpus 1's Missouri state module and snapshots (_meta/snapshots/mo-5-csr-20-200-160.pdf), which this corpus does not hold",
    "tests/test_pdf_ligature_glyphs.py::test_pdf_to_text_refuses_a_pdf_with_such_a_glyph":
        "needs corpus 1's district-of-columbia state module (LIGATURE_HOLES), which this corpus does not hold",
    "tests/test_pdf_ligature_glyphs.py::test_pdf_to_text_reads_it_when_the_caller_proves_the_glyph":
        "needs corpus 1's district-of-columbia state module (LIGATURE_HOLES), which this corpus does not hold",
    "tests/test_pdf_panels.py::test_the_two_lists_are_read_one_after_the_other_each_top_to_bottom":
        "reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold",
    "tests/test_pdf_panels.py::test_no_line_joins_a_program_of_one_list_with_the_other":
        "reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold",
    "tests/test_pdf_panels.py::test_a_title_that_wraps_stays_beside_its_code_in_its_own_list":
        "reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold",
    "tests/test_pdf_panels.py::test_the_full_width_title_is_read_first_and_the_headers_of_both_lists_are_kept":
        "reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold",
    "tests/test_pdf_panels.py::test_the_page_keeps_every_letter_and_digit_that_pdftotext_prints_and_adds_none":
        "reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold",
    "tests/test_pdf_tool_output.py::test_output_that_is_not_utf8_is_refused_and_never_replaced[wisconsin raw reader]":
        "needs corpus 1's district-of-columbia or wisconsin state module, which this corpus does not hold",
    "tests/test_pdf_tool_output.py::test_output_that_is_not_utf8_is_refused_and_never_replaced[district-of-columbia raw page]":
        "needs corpus 1's district-of-columbia or wisconsin state module, which this corpus does not hold",
    "tests/test_perkins_pdf.py::test_a_page_the_shared_reader_would_repair_is_refused_not_published_unrepaired[path1-two panels side by side]":
        "reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold",
}


def reason_for(nodeid: str) -> str | None:
    return NOT_CARRIED.get(nodeid)
