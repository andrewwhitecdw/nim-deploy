import pathlib


REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
README = (
    REPO_ROOT
    / "cloud-service-providers/azure/workshops/rag-blueprint-aks/README.md"
)


def test_ingestor_redis_image_repository_is_valid():
    content = README.read_text(encoding="utf-8")
    assert "bitnamisecure/redis" not in content
    assert 'repository="bitnami/redis"' in content
