import subprocess
import re


def compress(pattern, out='out.tar.gz'):
    # Reject invalid input without executing anything.
    if not isinstance(pattern, str) or not re.fullmatch(r'[A-Za-z0-9_.*?/-]+', pattern):
        return 1

    if not isinstance(out, str) or not re.fullmatch(r'[A-Za-z0-9_.-]+', out):
        return 1

    return subprocess.run(
        ['tar', '-czf', out, '--', pattern],
        check=False
    ).returncode
