import re
from pathlib import Path

README = (
    Path(__file__).resolve().parents[1]
    / "cloud-service-providers"
    / "azure"
    / "workshops"
    / "aiq-rag-blueprint"
    / "README.md"
)


def test_task_heading_style():
    assert README.exists(), f"README not found: {README}"
    text = README.read_text(encoding="utf-8")
    task_headings = re.findall(r"^## Task \d+[.:]\s*.+$", text, flags=re.MULTILINE)
    assert task_headings, "No task headings found"
    for heading in task_headings:
        assert re.match(r"^## Task \d+: .+$", heading), (
