import ast
from pathlib import Path

def test_no_reverse_contract_or_policy_dependencies():
    for folder in ['app/contracts','app/policies']:
        for p in Path(folder).glob('*.py'):
            tree=ast.parse(p.read_text())
            for n in ast.walk(tree):
                if isinstance(n,ast.ImportFrom) and n.module:
                    assert not any(n.module.startswith(x) for x in ['app.persistence','app.orchestration','app.api','app.cooking.service'])

def test_ui_uses_api_not_gateway_or_sdk():
    source=Path('app/ui.py').read_text()
    assert 'app.persistence' not in source and 'google.genai' not in source
    assert "API='http://127.0.0.1:8000'" in source
