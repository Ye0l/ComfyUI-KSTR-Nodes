import sys
from pathlib import Path

# kstr_flow lives at the pack root so ComfyUI can import it as a submodule of the
# custom node package. The tests import it as a top-level package, so make the
# repository root importable without requiring PYTHONPATH.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
