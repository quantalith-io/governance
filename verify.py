import json
from pathlib import Path
if not __debug__:
    raise RuntimeError('Assertions required')
rows=json.loads(Path('projects.json').read_text())
assert len(set(x['repository'] for x in rows))==len(rows)==6
profile=Path('profile/README.md').read_text()
assert all('| ['+x['repository']+'](https://github.com/quantalith-io/'+x['repository']+') |' in profile for x in rows)
assert all(Path(x).is_file() for x in ('GOVERNANCE.md','SECURITY.md','CONTRIBUTING.md'))
print('PASS six projects and review policy')
