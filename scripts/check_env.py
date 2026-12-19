"""Check that the Python environment has every package this project needs.

Run from the project folder:
    python scripts/check_env.py
"""
import importlib
import sys

# (import name, name shown to the user)
REQUIRED_PACKAGES = [
    ("fastapi", "FastAPI"),
    ("uvicorn", "Uvicorn"),
    ("pydantic", "Pydantic"),
    ("multipart", "python-multipart"),
    ("pandas", "Pandas"),
    ("numpy", "NumPy"),
    ("sklearn", "scikit-learn"),
    ("joblib", "joblib"),
    ("sqlalchemy", "SQLAlchemy"),
    ("pytest", "pytest"),
    ("httpx", "httpx"),
]

MIN_PYTHON = (3, 10)


def check_python_version() -> bool:
    """Return True if the running Python is new enough."""
    current = sys.version_info[:2]
    ok = current >= MIN_PYTHON
    status = "OK" if ok else f"TOO OLD (need {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+)"
    print(f"Python {sys.version.split()[0]:<12} {status}")
    return ok


def check_packages() -> list[str]:
    """Try to import each package. Return the names of any that are missing."""
    missing = []
    for import_name, display_name in REQUIRED_PACKAGES:
        try:
            module = importlib.import_module(import_name)
            version = getattr(module, "__version__", "installed")
            print(f"{display_name:<18} {version}")
        except ImportError:
            print(f"{display_name:<18} MISSING")
            missing.append(display_name)
    return missing


def main() -> int:
    print("Checking environment...\n")
    python_ok = check_python_version()
    missing = check_packages()

    print()
    if python_ok and not missing:
        print("All good! Your environment is ready.")
        return 0

    if missing:
        print("Missing packages: " + ", ".join(missing))
        print("Fix: pip install -r requirements.txt")
    return 1


if __name__ == "__main__":
    sys.exit(main())
