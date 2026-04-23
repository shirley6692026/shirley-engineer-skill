#!/usr/bin/env python3
"""Integration test for Shirley Engineer v2.0 with real agent-skills"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'core'))

from engineering_orchestrator import EngineeringOrchestrator

def test_real_agent_skills_loading():
    """Test loading actual agent-skills from disk"""
    print("Testing real agent-skills loading...")
    
    orch = EngineeringOrchestrator("/tmp/test_real_skills")
    
    # Test each phase can load skills
    for phase in ["/spec", "/plan", "/build", "/test", "/review", "/ship"]:
        skills = orch._load_phase_skills(phase)
        loaded = [s for s in skills if s["loaded"]]
        print(f"  {phase}: {len(loaded)}/{len(skills)} skills loaded")
        
        # Verify skill files exist
        for skill in skills:
            if skill["loaded"]:
                assert os.path.exists(skill["path"]), f"Skill file missing: {skill['path']}"
    
    print("✅ Real agent-skills loading passed")

def test_skill_content_validation():
    """Test that loaded skills have valid content"""
    print("Testing skill content validation...")
    
    orch = EngineeringOrchestrator("/tmp/test_content")
    
    # Load a few skills and check content
    sample_skills = [
        "spec-driven-development",
        "planning-and-task-breakdown",
        "incremental-implementation",
        "code-review-and-quality"
    ]
    
    for skill_name in sample_skills:
        skill_path = orch.agent_skills_path / skill_name / "SKILL.md"
        if skill_path.exists():
            content = skill_path.read_text()
            assert len(content) > 100, f"Skill {skill_name} content too short"
            assert "SKILL.md" in content or "## " in content, f"Skill {skill_name} missing structure"
            print(f"  ✅ {skill_name}: {len(content)} chars")
    
    print("✅ Skill content validation passed")

def test_6_phase_execution():
    """Test executing all 6 phases with real skills"""
    print("Testing 6-phase execution with real skills...")
    
    workspace = "/tmp/test_6phase"
    os.makedirs(workspace, exist_ok=True)
    
    orch = EngineeringOrchestrator(workspace)
    
    # Execute full workflow
    result = orch.run_full_workflow(
        "Create video processing API",
        "quick",
        "modular"
    )
    
    # Verify all phases completed
    assert result["workflow"] == "complete"
    phases = result["phases"]
    assert phases["spec"]["status"] == "completed"
    assert phases["plan"]["status"] == "completed"
    assert phases["build"]["status"] == "success"
    assert phases["test"]["status"] == "passed"
    assert phases["review"]["status"] == "approved"
    assert phases["ship"]["status"] == "shipped"
    
    # Verify outputs exist
    assert os.path.exists(f"{workspace}/SPEC.md")
    assert os.path.exists(f"{workspace}/PLAN.md")
    assert os.path.exists(f"{workspace}/src")
    assert os.path.exists(f"{workspace}/tests")
    
    print("✅ 6-phase execution passed")

if __name__ == "__main__":
    print("Running Shirley Engineer v2.0 Integration Tests")
    print("=" * 60)
    
    test_real_agent_skills_loading()
    print()
    
    test_skill_content_validation()
    print()
    
    test_6_phase_execution()
    print()
    
    print("=" * 60)
    print("✅ All integration tests passed!")
    print()
    print("Shirley Engineer v2.0 is ready for production use!")
