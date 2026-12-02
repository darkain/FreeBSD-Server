#!/usr/bin/env python3

__version__ = "2.5.0b1"

import sys
import json
import subprocess

IGNORE_LIST = ['python312', ]

print('<<<local:sep(0)>>>')

out		= subprocess.run(['/usr/local/sbin/pkg', 'audit', '--raw=json-compact', '-q'], capture_output=True, text=True)
data	= json.loads(out.stdout)

# Filter out any package found in IGNORE_LIST
filtered_packages = [
	pkg for pkg in data.get("packages", {}).keys()
	if pkg not in IGNORE_LIST
]

count	= count = len(filtered_packages)

if count > 0:
	packages = ", ".join(data.get("packages", {}).keys())
	sys.stdout.write(f"1 Audit issues={count} Pkg: {packages} vulnerable\n")
else:
	sys.stdout.write("0 Audit issues=0 OK\n")
