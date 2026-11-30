"""Copy the owner's original CV PDFs without rewriting or reformatting them."""
import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--en', required=True, type=Path, help='Original English PDF')
    parser.add_argument('--zh', required=True, type=Path, help='Original Chinese PDF')
    args = parser.parse_args()
    # Read and validate both originals before changing any published files.
    originals = {'EN': args.en.read_bytes(), 'ZH': args.zh.read_bytes()}
    for lang, data in originals.items():
        if not data.startswith(b'%PDF-'):
            raise ValueError(f'{lang}: expected an original PDF file')
    for lang, data in originals.items():
        target = ROOT / 'files' / f'Letian_Sun_CV_{lang}.pdf'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        assert target.read_bytes() == data
        print(f'{target.relative_to(ROOT)}: SHA256 {hashlib.sha256(data).hexdigest()}')
    # Preserve the previously shared English CV URL as well.
    (ROOT / 'assets/Curriculum_Vitae.pdf').write_bytes(originals['EN'])


if __name__ == '__main__':
    main()
