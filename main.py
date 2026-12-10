import os
from pathlib import Path


script_dir = Path(__file__).resolve().parent
joke = (script_dir / "line.txt").read_bytes()
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
os.makedirs(output_dir, exist_ok=True)
output_file = output_dir / "entry.txt"
output_file.write_bytes(joke)
output_file.chmod(0o644)
