import re
import subprocess
import glob


def compress(pattern, out="out.tar.gz"):
    if not re.fullmatch(r"[\w./*?\[\] -]+", pattern):
        return 1

    files = sorted(glob.glob(pattern))
    if not files:
        return 1

    with open(out, "wb") as archive:
        result = subprocess.run(
            ["tar", "-czf", "-", "--", *files],
            stdout=archive,
            shell=False,
        )

    return result.returncode
