import pathlib

README = pathlib.Path(__file__).resolve().parents[1] / "cloud-service-providers" / "azure" / "workshops" / "rag-blueprint-aks" / "README.md"

def test_guardrails_bullet_is_complete():
    content = README.read_text(encoding="utf-8")
    lines = content.splitlines()
    guardrail_lines = [line for line in lines if "programmable guardrails" in line]
    assert guardrail_lines, "Expected a bullet mentioning 'programmable guardrails'"
    for line in guardrail_lines:
        # The bullet must not end with the dangling preposition 'to'.
        assert not line.rstrip().endswith(" to"), f"Guardrails bullet is truncated: {line!r}"
        # The bullet should be a complete feature phrase.
