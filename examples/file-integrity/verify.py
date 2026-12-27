import hashlib
import sys
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    if len(sys.argv) != 3:
        print('Usage: python verify.py ORIGINAL CANDIDATE', file=sys.stderr)
        return 2
    try:
        first, second = map(digest, sys.argv[1:])
    except OSError as exc:
        print(exc, file=sys.stderr)
        return 2
    print('Original:', first)
    print('Candidate:', second)
    print('MATCH' if first == second else 'DIFFERENT')
    return 0 if first == second else 1


if __name__ == '__main__':
    sys.exit(main())
