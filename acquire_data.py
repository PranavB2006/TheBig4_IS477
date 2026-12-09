"""Retrieve the archived input snapshots and verify their integrity."""
from pathlib import Path
import hashlib
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
BASE = 'https://raw.githubusercontent.com/PranavB2006/TheBig4_IS477/02ccc6ca2f72c8d1dcf748b29fd0d6eed2f39d4f/'

def main():
    for line in (ROOT / 'checksums.sha256').read_text().splitlines():
        expected, name = line.split('  ', 1)
        path = ROOT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            urllib.request.urlretrieve(BASE + name, path)
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Checksum mismatch: {name}')
        if path.suffix == '.zip':
            with zipfile.ZipFile(path) as archive:
                member = next(n for n in archive.namelist() if n.endswith('.csv') and not n.startswith('__MACOSX'))
                target = ROOT / 'data' / 'staging' / Path(member).name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(archive.read(member))
        print(f'Verified {name}')

if __name__ == '__main__':
    main()
