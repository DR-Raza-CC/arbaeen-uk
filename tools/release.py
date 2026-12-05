#!/usr/bin/env python3
"""Make a new release: python3 tools/release.py 1.5.0 "Volunteer sign-up" ["Another change" ...]
Updates js/version.js, the offline cache name in sw.js and CHANGELOG.md, then runs the tests.
Commit and tag afterwards:  git commit -am "Release v1.5.0" && git tag v1.5.0"""
import datetime, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) < 3 or not re.fullmatch(r'\d+\.\d+\.\d+', sys.argv[1]):
    sys.exit(__doc__)
v, notes, today = sys.argv[1], sys.argv[2:], datetime.date.today().isoformat()
p = os.path.join(ROOT, 'js/version.js'); s = open(p).read()
old = re.search(r"APP_VERSION = '([\d.]+)'", s).group(1)
if tuple(map(int, v.split('.'))) <= tuple(map(int, old.split('.'))):
    sys.exit(f'New version {v} must be higher than {old}')
s = re.sub(r"APP_VERSION = '[\d.]+'", f"APP_VERSION = '{v}'", s)
s = re.sub(r"APP_RELEASED = '[\d-]+'", f"APP_RELEASED = '{today}'", s)
open(p, 'w').write(s)
p = os.path.join(ROOT, 'sw.js'); s = open(p).read()
open(p, 'w').write(re.sub(r"const CACHE = 'arbaeen-[^']+'", f"const CACHE = 'arbaeen-{v}'", s))
p = os.path.join(ROOT, 'CHANGELOG.md'); s = open(p).read()
entry = f"## {v} — {today}\n" + ''.join(f"- {n}\n" for n in notes) + "\n"
s = s.replace('\n## ', '\n' + entry + '## ', 1)
open(p, 'w').write(s)
print(f'{old} → {v}. Running tests…')
sys.exit(subprocess.call([sys.executable, os.path.join(ROOT, 'tests/run_tests.py')]))
