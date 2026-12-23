from pr_agent.algo.git_patch_processing import (
    check_if_hunk_lines_matches_to_file,
    extend_patch,
)


def test_hunk_context_with_different_indentation_is_invalid():
    original_lines = ["def f():", "    publish()"]
    patch_lines = ["@@ -2,1 +2,1 @@", " publish()"]

    assert check_if_hunk_lines_matches_to_file(0, original_lines, patch_lines, 2) is False


def test_hunk_context_with_extra_patch_indentation_is_invalid():
    original_lines = ["publish()"]
    patch_lines = ["@@ -1,1 +1,1 @@", "     publish()"]

    assert check_if_hunk_lines_matches_to_file(0, original_lines, patch_lines, 1) is False


def test_hunk_context_trailing_whitespace_is_ignored():
    original_lines = ["line1"]
    patch_lines = ["@@ -1,1 +1,1 @@", " line1  "]

    assert check_if_hunk_lines_matches_to_file(0, original_lines, patch_lines, 1) is True


def test_indentation_mismatch_does_not_extend_hunk():
    original = "def f():\n    publish()\nTAIL\n"
    patch = "@@ -2,1 +2,1 @@\n publish()"

    extended = extend_patch(original, patch, patch_extra_lines_after=1)

    assert " TAIL" not in extended


def test_matching_indentation_still_extends_hunk():
    original = "def f():\n    publish()\nTAIL\n"
    patch = "@@ -2,1 +2,1 @@\n     publish()"

    extended = extend_patch(original, patch, patch_extra_lines_after=1)

    assert " TAIL" in extended
