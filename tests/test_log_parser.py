import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root))

from src.parser import LogParser

parser = LogParser()
parser.parse_file(project_root / "data" / "sample.log")
