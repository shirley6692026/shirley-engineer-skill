#!/bin/bash
# /test command - Execute verification phase
# Usage: ./test.sh [build-dir] [mode]

set -e

BUILD_DIR="${1:-.}"
MODE="${2:-standard}"

echo "🧪 [test] Starting verification phase..."
echo "   Build: $BUILD_DIR"
echo "   Mode: $MODE"
echo

cd "$BUILD_DIR"

python3 -c "
import sys
sys.path.insert(0, '/Users/samuel/.openclaw/skills/shirley-engineer/core')
from engineering_orchestrator import get_orchestrator

orch = get_orchestrator('$BUILD_DIR')

# Simulate build results for testing
build_results = {
    'status': 'success',
    'files_generated': ['src/core.py', 'tests/test_core.py'],
    'tasks': [{'id': 'M01', 'files': ['src/core.py']}]
}

test_results = orch.execute_test(build_results)

print()
print('✅ Verification complete!')
print(f'📊 Status: {test_results[\"status\"]}')
print(f'📋 Details:')
for test_type, result in test_results.items():
    if isinstance(result, dict) and 'passed' in result:
        status = '✅' if result['passed'] else '❌'
        print(f'   {status} {test_type}')
"

echo
echo "🧪 Test phase complete!"
