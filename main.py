import os
from pathlib import Path
import shutil

def main():
    # Copy entry.txt to /output/entry.txt deterministically
    base_dir = Path(os.environ.get('MAKEFUN_BOT_DIR', '.'))
    src = base_dir / 'entry.txt'
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / 'entry.txt'
    shutil.copy(src, dst)

if __name__ == '__main__':
    main()
