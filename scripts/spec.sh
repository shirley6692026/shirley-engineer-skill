#!/bin/bash
# /spec command - Generate technical specification
# Usage: ./spec.sh "<task description>" [depth] [workspace]

set -e

TASK="${1:-}"
DEPTH="${2:-standard}"
WORKSPACE="${3:-.}"

if [ -z "$TASK" ]; then
    echo "Usage: ./spec.sh \"<task description>\" [depth] [workspace]"
    echo "  depth: quick | standard | detailed (default: standard)"
    exit 1
fi

echo "🔍 [spec] Generating specification..."
echo "   Task: $TASK"
echo "   Depth: $DEPTH"
echo "   Workspace: $WORKSPACE"
echo

# Create workspace if needed
mkdir -p "$WORKSPACE"

# Run Python orchestrator
cd "$WORKSPACE"
python3 -c "
import sys
sys.path.insert(0, '/Users/samuel/.openclaw/skills/shirley-engineer/core')
from engineering_orchestrator import get_orchestrator

orch = get_orchestrator('$WORKSPACE')
spec = orch.generate_spec('$TASK', '$DEPTH')

print()
print('✅ Specification complete!')
print(f'📄 File: SPEC.md')
print(f'📊 Requirements: {len(spec[\"functional_requirements\"])}')
print(f'⏱️  Estimated: {spec[\"estimated_duration\"]}')
"

echo
echo "📁 Output: $WORKSPACE/SPEC.md"
