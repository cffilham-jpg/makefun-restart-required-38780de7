import os
from pathlib import Path


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(
        b"Your 40 unsaved tabs will not survive this restart."
    )


if __name__ == "__main__":
    main()
