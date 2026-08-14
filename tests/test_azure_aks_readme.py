from pathlib import Path

def test_deploy_nim_section_does_not_say_create_aks():
    readme = Path("cloud-service-providers/azure/aks/README.md")
    content = readme.read_text(encoding="utf-8")
    deploy_section = content.split("## Deploy NIM")[-1]
    assert "to create AKS" not in deploy_section, (
        "The Deploy NIM section should not instruct the user to create AKS"
    )
