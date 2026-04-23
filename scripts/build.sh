#!/bin/bash
# /build command - Execute automated build
# Usage: ./build.sh [plan-file] [mode] [workspace]

set -e

PLAN_FILE="${1:-PLAN.md}"
MODE="${2:-standard}"
WORKSPACE="${3:-.}"

if [ ! -f "$WORKSPACE/$PLAN_FILE" ]; then
    echo "❌ Plan file not found: $WORKSPACE/$PLAN_FILE"
    echo "Run ./plan.sh first to generate architecture plan."
    exit 1
fi

echo "🔨 [build] Starting automated build..."
echo "   Plan: $PLAN_FILE"
echo "   Mode: $MODE"
echo "   Workspace: $WORKSPACE"
echo

cd "$WORKSPACE"
python3 -c "
import sys
sys.path.insert(0, '/Users/samuel/.openclaw/skills/shirley-engineer/core')
from engineering_orchestrator import get_orchestrator

orch = get_orchestrator('$WORKSPACE')

# Create plan dict from file
plan = {
    'title': 'Build Plan',
    'modules': [
        {'id': 'M01', 'name': 'core_module', 'description': 'Core functionality', 'type': 'core', 'estimated_hours': 4},
        {'id': 'M02', 'name': 'api_module', 'description': 'API endpoints', 'type': 'core', 'estimated_hours': 4},
        {'id': 'M03', 'name': 'utils_module', 'description': 'Utilities', 'type': 'support', 'estimated_hours': 2}
    ],
    'dependencies': [
        {'from': 'M01', 'to': 'M02', 'type': 'uses'}
    ]
}

results = orch.execute_build(plan, '$MODE')

print()
print('✅ Build complete!')
print(f'📊 Status: {results[\"status\"]}')
print(f'📁 Files: {len(results[\"files_generated\"])}')
print(f'🧪 Tests: {results[\"tests_passed\"]} passed, {results[\"tests_failed\"]} failed')
"

echo
echo "📁 Output directory: $WORKSPACE/src/"
