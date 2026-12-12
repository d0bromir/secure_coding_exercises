import os
import subprocess
import glob

def compress(pattern,out='out.tar.gz'):
    cmd=["tar", "-czf", out, "--"] + glob.glob(pattern)
    return subprocess.call(cmd, shell=False)