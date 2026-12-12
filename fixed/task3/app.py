import glob
import re
import subprocess

_SAFE = re.compile(r'^[A-Za-z0-9_./*?\[\]-]+$')

def compress(pattern, out='out.tar.gz'):
    for value in (pattern, out):
        if not _SAFE.match(value):
            return 2
    if out.startswith('-') or pattern.startswith('-'):
        return 2
    files = glob.glob(pattern) or [pattern]
    return subprocess.run(['tar', '-czf', out, '--', *files], check=False).returncode
