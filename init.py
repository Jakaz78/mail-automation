import subprocess
import sys
import os

subprocess.run([sys.executable, "-m", "ensurepip", "--upgrade"])
subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])


base_dir = os.path.dirname(os.path.abspath(__file__))
requirements_path = os.path.join(base_dir, "requirements.txt")

with open(requirements_path, "r") as f:
    packages = [line.strip() for line in f if line.strip()]

for package in packages:
    subprocess.run([sys.executable, "-m", "pip", "install", package])
