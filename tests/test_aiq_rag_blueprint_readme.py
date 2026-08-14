"""Regression test for the AIQ frontend service name in the README."""
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
README = REPO_ROOT / "cloud-service-providers/azure/workshops/aiq-rag-blueprint/README.md"


def test_aiq_frontend_example_uses_correct_service():
    text = README.read_text()
    # The AIQ frontend is exposed as aiq-aira-frontend-lb in the aira namespace.
    assert "kubectl -n aira get svc aiq-aira-frontend-lb -w" in text
