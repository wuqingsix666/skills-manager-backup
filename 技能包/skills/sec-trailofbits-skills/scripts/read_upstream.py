"""Compatibility CLI for the project catalog-backed, read-only archive reader."""
from pathlib import Path
import sys

# Resolve from this file so invocation does not depend on the caller's cwd.
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from read_knowledge_archive import main

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(skill="sec-trailofbits-skills"))
