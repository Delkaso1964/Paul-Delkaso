# Independent file integrity example

This standalone educational example demonstrates a standard SHA-256 file comparison using Python's standard library. It is not ERGGO AI source code, a blockchain implementation, or evidence of product performance.

## Run locally

Requires Python 3. Run `python verify.py original.txt candidate.txt`. Exit status 0 indicates matching hashes, 1 indicates different hashes, and 2 indicates an input error.

Matching hashes do not establish authorship, accuracy, authorization, or a trusted timestamp.

## Tests

Run `python test_verify.py` from this directory. The test checks matching files, changed files and missing input files. These tests cover only this educational example.
