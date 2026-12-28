"""Day 2 - Development Environment Verification Script."""

import importlib.metadata
import platform
import shutil
import subprocess
import sys


def run_command(command: list[str]) -> tuple[bool, str]:
    """Run a command safely and return (success, output_text)."""
    executable = shutil.which(command[0])
    if executable is None:
        return False, f"'{command[0]}' not found in PATH"

    resolved_command = [executable, *command[1:]]
    try:
        completed = subprocess.run(
            resolved_command,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except Exception as exc:
        return False, f"Error running command: {exc}"

    output = (completed.stdout or completed.stderr).strip()
    if completed.returncode == 0:
        return True, output or "Available (no output)"
    return False, output or f"Exited with code {completed.returncode}"


def check_package(package_name: str) -> tuple[bool, str]:
    """Check if a Python package is installed using importlib.metadata."""
    try:
        version = importlib.metadata.version(package_name)
        return True, version
    except importlib.metadata.PackageNotFoundError:
        return False, "Not installed"


def main() -> None:
    """Verify Python, pip, Git, VS Code, Jupyter, and key packages."""
    print("=" * 60)
    print("DAY 2 - DEVELOPMENT ENVIRONMENT CHECK")
    print("=" * 60)
    print(f"Operating System : {platform.system()} {platform.release()}")
    print(f"Python Version   : {platform.python_version()}")
    print(f"Python Executable: {sys.executable}")
    print("-" * 60)

    checks = [
        ("pip", [sys.executable, "-m", "pip", "--version"]),
        ("Git", ["git", "--version"]),
        ("VS Code", ["code", "--version"]),
        ("Jupyter", [sys.executable, "-m", "jupyter", "--version"]),
    ]

    for label, cmd in checks:
        ok, info = run_command(cmd)
        status = "INSTALLED" if ok else "NOT FOUND"
        first_line = info.splitlines()[0] if info else ""
        print(f"{label:<12}: [{status}] {first_line}")

    print("-" * 60)
    print("Python Packages Check:")
    packages = ["pip", "setuptools", "jupyter", "notebook", "ipykernel"]
    for pkg in packages:
        ok, version = check_package(pkg)
        status = "OK" if ok else "MISSING"
        print(f"  {pkg:<12}: [{status}] {version}")

    jupyter_ok, _ = run_command([sys.executable, "-m", "jupyter", "--version"])
    if not jupyter_ok:
        print("\nNote: Jupyter is optional. If you want to install it, run:")
        print("  python -m pip install jupyter notebook ipykernel")

    print("=" * 60)


if __name__ == "__main__":
    main()
