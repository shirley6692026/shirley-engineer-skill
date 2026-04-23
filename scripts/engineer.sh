#!/bin/bash
# /engineer command - Complete 6-phase workflow
# Usage: ./engineer.sh "<task>" [depth] [strategy] [workspace]

set -e

TASK="${1:-}"
DEPTH="${2:-standard}"
STRATEGY="${3:-modular}"
WORKSPACE="${4:-.}"

if [ -z "$TASK" ]; then
    echo "Usage: ./engineer.sh \"<task description>\" [depth] [strategy] [workspace]"
    echo "  depth: quick | standard | detailed (default: standard)"
    echo "  strategy: modular | microservices | monolithic (default: modular)"
    exit 1
fi

echo "🚀 [engineer] Starting complete 6-phase workflow..."
echo "   Task: $TASK"
echo "   Depth: $DEPTH"
echo "   Strategy: $STRATEGY"
echo "   Workspace: $WORKSPACE"
echo

# Create workspace
mkdir -p "$WORKSPACE"

# Run full workflow
cd "$WORKSPACE"
python3 -c "
import sys
sys.path.insert(0, '/Users/samuel/.openclaw/skills/shirley-engineer/core')
from engineering_orchestrator import get_orchestrator

orch = get_orchestrator('$WORKSPACE')
result = orch.run_full_workflow('$TASK', '$DEPTH', '$STRATEGY')
"

echo
echo "🎉 6-phase workflow complete!"
echo "📁 All outputs in: $WORKSPACE/"
echo "   - SPEC.md (Specification)"
echo "   - PLAN.md (Architecture)"
echo "   - src/ (Generated code)"
echo "   - tests/ (Test files)"
echo
echo "Phases executed:"
echo "  ✅ /spec - Requirement analysis"
echo "  ✅ /plan - Architecture planning"
echo "  ✅ /build - Code generation"
echo "  ✅ /test - Verification"
echo "  ✅ /review - Code review"
echo "  ✅ /ship - Deployment"
