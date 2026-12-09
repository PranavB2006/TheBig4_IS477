"""Execute each stage in order using the current Python interpreter."""
from pathlib import Path
import subprocess
import sys
ROOT = Path(__file__).resolve().parent
if __name__ == '__main__':
    for script in ['acquire_data.py','assess_quality_pre.py','clean_data.py','integrate_data.py','assess_quality_post.py','analyze.py']:
        subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, check=True)
