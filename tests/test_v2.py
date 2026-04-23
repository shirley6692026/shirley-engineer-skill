#!/usr/bin/env python3
"""Test suite for Engineering Orchestrator v2.0"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'core'))

from engineering_orchestrator import EngineeringOrchestrator

class TestEngineeringOrchestratorV2:
    """Test v2.0 6-phase workflow"""
    
    def setup_method(self):
        self.workspace = "/tmp/test_engineer_v2"
        os.makedirs(self.workspace, exist_ok=True)
        self.orch = EngineeringOrchestrator(self.workspace)
    
    def test_v2_initialization(self):
        """Test v2.0 orchestrator initialization"""
        assert self.orch.version == "2.0.0"
        assert len(self.orch.phase_skills) == 6  # 6 phases
        assert "/spec" in self.orch.phase_skills
        assert "/plan" in self.orch.phase_skills
        assert "/build" in self.orch.phase_skills
        assert "/test" in self.orch.phase_skills
        assert "/review" in self.orch.phase_skills
        assert "/ship" in self.orch.phase_skills
        print("✅ v2.0 initialization passed")
    
    def test_load_phase_skills(self):
        """Test loading agent-skills for each phase"""
        for phase in ["/spec", "/plan", "/build", "/test", "/review", "/ship"]:
            skills = self.orch._load_phase_skills(phase)
            assert len(skills) > 0, f"No skills loaded for {phase}"
            print(f"  ✅ {phase}: {len(skills)} skills")
    
    def test_asi_module_mapping(self):
        """Test ASI module mapping"""
        assert self.orch.asi_modules["/spec"] == "v11.5"
        assert self.orch.asi_modules["/plan"] == "v11.6"
        assert self.orch.asi_modules["/build"] == "v11.3"
        assert self.orch.asi_modules["/test"] == "v11.2"
        assert self.orch.asi_modules["/review"] == "v11.4"
        assert self.orch.asi_modules["/ship"] == "v11.7"
        print("✅ ASI module mapping passed")
    
    def test_spec_phase(self):
        """Test /spec phase"""
        spec = self.orch.generate_spec("Create video processor", "quick")
        assert "title" in spec
        assert "asi_insights" in spec
        assert "skills_applied" in spec
        assert len(spec["skills_applied"]) > 0
        print("✅ /spec phase passed")
    
    def test_plan_phase(self):
        """Test /plan phase"""
        spec = self.orch.generate_spec("Create API server")
        plan = self.orch.generate_plan(spec)
        assert "modules" in plan
        assert "asi_prediction" in plan
        assert "skills_applied" in plan
        print("✅ /plan phase passed")
    
    def test_build_phase(self):
        """Test /build phase"""
        spec = self.orch.generate_spec("Create test module")
        plan = self.orch.generate_plan(spec)
        results = self.orch.execute_build(plan, "quick")
        assert results["status"] == "success"
        assert len(results["files_generated"]) > 0
        print("✅ /build phase passed")
    
    def test_test_phase(self):
        """Test /test phase"""
        build_results = {
            "status": "success",
            "files_generated": ["src/core.py"],
            "tasks": [{"id": "M01", "files": ["src/core.py"]}]
        }
        test_results = self.orch.execute_test(build_results)
        assert test_results["status"] in ["passed", "failed"]
        assert "unit_tests" in test_results
        assert "security_scan" in test_results
        print("✅ /test phase passed")
    
    def test_review_phase(self):
        """Test /review phase"""
        code_files = ["src/core.py", "tests/test_core.py"]
        review_results = self.orch.execute_review(code_files)
        assert review_results["status"] == "completed"
        assert "reviews" in review_results
        assert "approved" in review_results
        print("✅ /review phase passed")
    
    def test_ship_phase(self):
        """Test /ship phase"""
        review_results = {
            "approved": True,
            "reviews": [
                {"type": "code-quality", "result": {"status": "success"}},
                {"type": "security", "result": {"status": "success"}}
            ]
        }
        ship_results = self.orch.execute_ship(review_results)
        assert ship_results["status"] in ["shipped", "partial", "blocked"]
        assert "steps" in ship_results
        print("✅ /ship phase passed")
    
    def test_full_workflow(self):
        """Test complete 6-phase workflow"""
        result = self.orch.run_full_workflow(
            "Create batch video processor", 
            "quick", 
            "modular"
        )
        assert result["workflow"] == "complete"
        assert "phases" in result
        assert len(result["phases"]) == 6
        print("✅ Full 6-phase workflow passed")

if __name__ == "__main__":
    test = TestEngineeringOrchestratorV2()
    
    print("Testing Shirley Engineer v2.0")
    print("=" * 60)
    
    test.setup_method()
    test.test_v2_initialization()
    
    test.setup_method()
    test.test_load_phase_skills()
    
    test.setup_method()
    test.test_asi_module_mapping()
    
    test.setup_method()
    test.test_spec_phase()
    
    test.setup_method()
    test.test_plan_phase()
    
    test.setup_method()
    test.test_build_phase()
    
    test.setup_method()
    test.test_test_phase()
    
    test.setup_method()
    test.test_review_phase()
    
    test.setup_method()
    test.test_ship_phase()
    
    test.setup_method()
    test.test_full_workflow()
    
    print("=" * 60)
    print("✅ All v2.0 tests passed!")
