#!/usr/bin/env bash

set -euo pipefail

echo "# Command Line"
echo
echo '```'
poetry run xit2md --help
echo '```'
echo

echo "# Library"
echo
echo '```'
PAGER=cat poetry run python -c "from xit2md import xit2md_text; help(xit2md_text)" | tail -n +3
echo '```'
