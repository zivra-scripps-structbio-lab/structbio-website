import subprocess
import yaml


def load_config(path):
    with open(path) as f:
        return yaml.load(f, Loader=yaml.Loader)  # unsafe loader: code-scanning demo


def run(cmd):
    return subprocess.call(cmd, shell=True)  # shell=True: code-scanning demo