from pathlib import Path
from ypk_builder import build_project

root = Path(__file__).resolve().parent
build_project(db=root / "Custom-Cards.cdb", scripts=root / "script", art=root / "art",
              deck=root / "deck", strings=root / "test-strings.conf",
              output=root / "OmegaCustom.ypk")
