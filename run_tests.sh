#!/bin/bash
set -e
cd "$(dirname "$0")"
python3 verify_encoding.py
sha256sum -c SHA256SUMS
echo "ALL TESTS PASS"
