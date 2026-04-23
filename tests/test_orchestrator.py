#!/usr/bin/env python3
"""
Test suite for Engineering Orchestrator
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'core'))

from engineering_orchestrator import EngineeringOrchestrator

class TestEngineeringOrchestrator:
    """Test engineering workflow orchestrator"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.orch = EngineeringOrchestrator("/tmp/test_workspace")
    
    def test_generate_spec(self):
        """Test specification generation"""
        spec = self.orch.generate_spec("Create video processor", "quick")
        
        assert "title" in spec
        assert "functional_requirements" in spec
        assert len(spec["functional_requirements"]) > 0
        print("✅ spec generation passed")
    
    def test_generate_plan(self):
        """Test architecture planning"""
        spec = self.orch.generate_spec("Create API server")
        plan = self.orch.generate_plan(spec)
        
        assert "modules" in plan
        assert "dependencies" in plan
        assert len(plan["modules"]) > 0
        print("✅ plan generation passed")
    
    def test_execute_build(self):
        """Test automated build"""
        spec = self.orch.generate_spec("Create test module")
        plan = self.orch.generate_plan(spec)
        results = self.orch.execute_build(plan, "quick")
        
        assert results["status"] in ["success", "partial"]
        assert "tasks" in results
        print("✅ build execution passed")
    
    def test_full_workflow(self):
        """Test complete workflow"""
        result = self.orch.run_full_workflow("Create batch processor", "quick", "modular")
        
        assert result["workflow"] == "complete"
        assert result["build_status"] in ["success", "partial"]
        print("✅ full workflow passed")

if __name__ == "__main__":
    test = TestEngineeringOrchestrator()
    
    print("Running Engineering Orchestrator tests...")
    print("=" * 50)
    
    test.setup_method()
    test.test_generate_spec()
    
    test.setup_method()
    test.test_generate_plan()
    
    test.setup_method()
    test.test_execute_build()
    
    test.setup_method()
    test.test_full_workflow()
    
    print("=" * 50)
    print("✅ All tests passed!")
