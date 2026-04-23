#!/bin/bash
# Install Shirley Engineer skill into OpenClaw environment

set -e

SKILL_DIR="/Users/samuel/.openclaw/skills/shirley-engineer"
WORKSPACE="/Users/samuel/.openclaw/workspace"

echo "🔧 Installing Shirley Engineer Skill..."
echo "   Source: $SKILL_DIR"
echo "   Target: $WORKSPACE"
echo

# Verify skill structure
echo "📁 Verifying skill structure..."
for dir in core scripts templates references tests; do
    if [ -d "$SKILL_DIR/$dir" ]; then
        echo "  ✅ $dir/"
    else
        echo "  ❌ $dir/ missing"
        exit 1
    fi
done

# Make scripts executable
echo "🔑 Setting permissions..."
chmod +x $SKILL_DIR/scripts/*.sh

# Test core module
echo "🧪 Testing core module..."
cd $SKILL_DIR
python3 -c "
import sys
sys.path.insert(0, 'core')
from engineering_orchestrator import EngineeringOrchestrator
orch = EngineeringOrchestrator()
print('✅ Core module imports successfully')
"

echo
echo "🎉 Shirley Engineer Skill installed successfully!"
echo
echo "Usage:"
echo "  ./scripts/spec.sh \"<task>\"      - Generate specification"
echo "  ./scripts/plan.sh [spec]         - Generate architecture plan"
echo "  ./scripts/build.sh [plan]        - Execute automated build"
echo "  ./scripts/engineer.sh \"<task>\"   - Complete workflow"
echo
echo "Or from workspace:"
echo "  cd $WORKSPACE"
echo "  /spec \"<task>\"                   - Quick spec"
echo "  /plan                            - Generate plan from spec"
echo "  /build                           - Build from plan"
echo "  /engineer \"<task>\"               - Full workflow"
