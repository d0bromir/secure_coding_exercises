import glob
import subprocess

def compress(pattern, out='out.tar.gz'):
    files = glob.glob(pattern)

    if not files:
        files = [pattern]

    result = subprocess.run(
        ['tar', '-czf', out, '--', *files],
        shell=False,
        check=False
    )

    return result.returncode