"""Fallback coverage for continuum.agents.render (issue #2540)."""

from __future__ import annotations

from continuum.agents.render import (
    GENERATED_MARKER,
    fingerprint_of,
    normalize_source,
    render,
)
from continuum.agents.targets import InstructionTarget


def test_normalize_source_strips_trailing_blank_lines_and_handles_empty() -> None:
    assert normalize_source("hello\n\n\n") == "hello\n"
    assert normalize_source("\n\n") == "\n"
    assert normalize_source("") == "\n"


def test_render_with_frontmatter_emits_yaml_block_before_banner() -> None:
    target = InstructionTarget(
        id="custom",
        path=".cursor/rules/custom.mdc",
        summary="custom rule target",
        frontmatter=(("description", "Custom instructions"), ("alwaysApply", "true")),
    )
    output = render(target, "Rule body\n", command="continuum agents render")
    assert output.startswith(
        "---\ndescription: Custom instructions\nalwaysApply: true\n---\n"
        f"<!-- {GENERATED_MARKER} -->\n"
    )
    assert output.endswith("\nRule body\n")


def test_fingerprint_of_returns_none_without_marker_or_digest() -> None:
    assert fingerprint_of("# Human-owned instructions\n") is None
    only_marker = (
        f"<!-- {GENERATED_MARKER} -->\n<!-- Generated file. Do not edit by hand. -->\nBody text\n"
    )
    assert fingerprint_of(only_marker) is None
