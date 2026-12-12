import subprocess
import glob

def compress(pattern,out='out.tar.gz'):
    files = glob.glob(pattern)
    if not files:
        files = [pattern]
    return subprocess.run(['tar', '-czf', out, '--', *files]).returncode