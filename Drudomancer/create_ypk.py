import sys
from pathlib import Path

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from ypk_builder import build_project

build_project(db=root / "Drudomancer-Custom-Cards.cdb", scripts=root / "scripts", art=root / "art",
              deck=root / "deck", strings=root / "test-strings.conf",
              output=root / "Drudomancer.ypk")
