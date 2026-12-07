import ast
from pathlib import Path

errors = []
for path in [Path('calculator.py'), *Path('tests').glob('*.py')]:
    source = path.read_text(encoding='utf-8')
    tree = ast.parse(source, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            errors.append(f'{path}:{node.lineno}: bare except')
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {'eval', 'exec'}:
                errors.append(f'{path}:{node.lineno}: unsafe dynamic execution')
    for number, line in enumerate(source.splitlines(), 1):
        if len(line) > 88 or line.rstrip() != line:
            errors.append(f'{path}:{number}: style violation')
    print(f'Analyzed: {path}')
print('\n'.join(errors) if errors else 'Static analysis: PASS (0 violations)')
raise SystemExit(bool(errors))
