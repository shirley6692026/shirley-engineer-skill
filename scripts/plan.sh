#!/bin/bash
# /plan command - Generate architecture plan
# Usage: ./plan.sh [spec-file] [strategy] [workspace]

set -e

SPEC_FILE="${1:-SPEC.md}"
STRATEGY="${2:-modular}"
WORKSPACE="${3:-.}"

if [ ! -f "$WORKSPACE/$SPEC_FILE" ]; then
    echo "❌ Spec file not found: $WORKSPACE/$SPEC_FILE"
    echo "Run ./spec.sh first to generate specification."
    exit 1
fi

echo "📐 [plan] Generating architecture plan..."
echo "   Spec: $SPEC_FILE"
echo "   Strategy: $STRATEGY"
echo "   Workspace: $WORKSPACE"
echo

cd "$WORKSPACE"
python3 -c "
import sys
sys.path.insert(0, '/Users/samuel/.openclaw/skills/shirley-engineer/core')
from engineering_orchestrator import get_orchestrator
import json

orch = get_orchestrator('$WORKSPACE')

# Read spec (parse markdown to dict - simplified)
with open('$SPEC_FILE') as f:
    content = f.read()

# Create spec dict from content
spec = {
    'title': content.split('\n')[0].replace('# ', ''),
    'task_description': content,
    'functional_requirements': [],
    'technical_stack': {},
    'interfaces': [],
    'constraints': [],
    'assumptions': []
}

plan = orch.generate_plan(spec, '$STRATEGY')

print()
print('✅ Architecture plan complete!')
print(f'📄 File: PLAN.md')
print(f'📦 Modules: {len(plan[\"modules\"])}')
print(f'🔗 Dependencies: {len(plan[\"dependencies\"])}')
"

echo
echo "📁 Output: $WORKSPACE/PLAN.md"
