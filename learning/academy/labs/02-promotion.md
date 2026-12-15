# Lab 02: Immutable artifact promotion

Prerequisites Python 3, sha256sum, tar, Bash. From repository root:
```bash
set -e
(cd learning/examples/app && python3 -m unittest -v)
work=$(mktemp -d)
tar -czf "$work/app.tar.gz" -C learning/examples/app app.py
(cd "$work" && sha256sum app.tar.gz > SHA256SUMS)
mkdir "$work/staging" "$work/prod"
cp "$work/app.tar.gz" "$work/SHA256SUMS" "$work/staging/"
(cd "$work/staging" && sha256sum -c SHA256SUMS)
cp "$work/staging/"* "$work/prod/"
(cd "$work/prod" && sha256sum -c SHA256SUMS)
printf 'tamper' >> "$work/prod/app.tar.gz"
if (cd "$work/prod" && sha256sum -c SHA256SUMS); then echo UNEXPECTED; else echo blocked; fi
printf 'Lab files: %s\n' "$work"
```
Expected tests pass, original checksums OK, tampered copy blocked. This simulates promotion, not actual secure signing or deployment. A malicious actor could replace both artifact and checksum; production needs independently trusted signature/provenance. Restore prod artifact from staging and verify. Remove only the printed temp directory when done. Extension: make one unit test fail on a sandbox branch and show pipeline stops.
