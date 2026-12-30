"""Skills split into a short core plus on-demand references must stay wired.

A reference file that the core never names is a set of rules no agent will
read, and a named file that does not exist is a dead end mid-stage.
"""

import re
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[2]

SPLIT_SKILLS = [
    (
        "skills/pipelines/explainer/proposal-director.md",
        "skills/pipelines/explainer/references",
        "proposal-",
    ),
    ("skills/meta/reviewer.md", "skills/meta/references", "reviewer-"),
]


@pytest.mark.parametrize("core, ref_dir, prefix", SPLIT_SKILLS)
def test_core_and_references_match(core: str, ref_dir: str, prefix: str) -> None:
    core_text = (REPO_ROOT / core).read_text(encoding="utf-8")
    on_disk = {p.name for p in (REPO_ROOT / ref_dir).glob(f"{prefix}*.md")}
    named = set(re.findall(rf"{prefix}[a-z-]+\.md", core_text)) - {Path(core).name}

    assert on_disk, f"No references found for {core}"
    assert named == on_disk
    assert ref_dir in core_text, f"{core} does not say where its references live"
    for name in on_disk:
        assert core in (REPO_ROOT / ref_dir / name).read_text(encoding="utf-8")
