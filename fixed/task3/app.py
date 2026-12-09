import subprocess
import glob
import re

def compress(pattern, out="out.tar.gz"):
    if not isinstance(pattern, str):
        return 1

    if not re.fullmatch(r"[A-Za-z0-9_./*?\[\]-]+", pattern):
        return 1
        
    files = glob.glob(pattern)

    if not files:
        return 1
    result = subprocess.run(
        ["tar", "-czf", str(out), "--", *files],
        check=False,
        shell=False
    )

    return result.returncode
