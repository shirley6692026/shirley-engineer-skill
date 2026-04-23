#!/bin/bash
# /review command - Execute code review phase
# Usage: ./review.sh [code-dir] [agent]

set -e

CODE_DIR="${1:-.}"
AGENT="${2:-claude}"

echo "👀 [review] Starting code review..."
echo "   Code: $CODE_DIR"
echo "   Agent: $AGENT"
echo

cd "$CODE_DIR"

python3 -c "
import sys
sys.path.insert(0, '/Users/samuel/.openclaw/skills/shirley-engineer/core')
from engineering_orchestrator import get_orchestrator

orch = get_orchestrator('$CODE_DIR')

# Simulate code files for review
code_files = ['src/core.py', 'src/api.py', 'tests/test_core.py']

review_results = orch.execute_review(code_files)

print()
print('✅ Review complete!')
print(f'📊 Status: {\"APPROVED\" if review_results[\"approved\"] else \"NEEDS_WORK\"}')
print(f'📋 Reviews conducted:')
for review in review_results['reviews']:
    status = '✅' if review['result']['status'] == 'success' else '❌'
    print(f'   {status} {review[\"type\"]}')
"

echo
echo "👀 Review phase complete!"
