import json
from pathlib import Path
import colorama
assert colorama.__version__ == '0.4.6'
Path('build.json').write_text(json.dumps({'built': True, 'dependency': 'colorama', 'dependencyOK': True}), encoding='utf-8')
