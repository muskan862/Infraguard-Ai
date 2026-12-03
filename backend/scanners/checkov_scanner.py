
import subprocess
import json
import shutil


def run_checkov(iac_path):
    checkov_path = shutil.which("checkov")

    if not checkov_path:
        raise RuntimeError("Checkov is not installed or not available in PATH")

    result = subprocess.run(
        [
            checkov_path,
            "-d",
            iac_path,
            "--output",
            "json"
        ],
        capture_output=True,
        text=True
    )

    if result.returncode not in (0, 1):
        raise RuntimeError(
            f"Checkov failed:\n{result.stderr}"
        )

    return result.stdout
