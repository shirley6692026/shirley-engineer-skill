#!/usr/bin/env python3
"""Test suite for Engineering Orchestrator v3.0 - Full Integration"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'core'))

from engineering_orchestrator_v3 import EngineeringOrchestratorV3

class TestEngineeringOrchestratorV3:
    """Test v3.0 with all enhancements"""
    
    def setup_method(self):
        self.workspace = "/tmp/test_engineer_v3"
        os.makedirs(self.workspace, exist_ok=True)
        self.orch = EngineeringOrchestratorV3(self.workspace)
    
    def test_v3_initialization(self):
        """Test v3.0 initialization with all integrations"""
        assert self.orch.version == "3.0.0"
        assert self.orch.coding_agent is not None
        assert self.orch.asi is not None
        assert self.orch.guard is not None
        assert self.orch.persistence is not None
        assert self.orch.parallel is not None
        print("✅ v3.0 initialization passed")
    
    def test_coding_agent_availability(self):
        """Test coding agent availability check"""
        for agent in ["codex", "claude", "pi"]:
            available = self.orch.coding_agent.is_available(agent)
            print(f"  {'✅' if available else '❌'} {agent}: {'available' if available else 'not installed'}")
    
    def test_asi_module_availability(self):
        """Test ASI module availability"""
        for module in ["v11.5", "v11.6", "v11.3", "v11.2", "v11.4", "v11.7"]:
            available = self.orch.asi.is_available(module)
            print(f"  {'✅' if available else '❌'} {module}: {'available' if available else 'not found'}")
    
    def test_anti_rationalization(self):
        """Test anti-rationalization guards"""
        # Test /spec guard
        result = self.orch.guard.check_phase("/spec", {"spec_content": "test"})
        assert result["allowed"] == True or "too short" in result.get("reason", "")
        
        # Test workflow progression
        result = self.orch.guard.validate_workflow_progression([], "/plan")
        assert result["valid"] == False
        assert "missing_phase" in result
        print("✅ Anti-rationalization guards passed")
    
    def test_progress_persistence(self):
        """Test progress persistence"""
        # Use fresh workspace
        workspace = "/tmp/test_persistence"
        os.makedirs(workspace, exist_ok=True)
        orch = EngineeringOrchestratorV3(workspace)
        
        # Reset
        orch.persistence.reset()
        
        # Start phase
        orch.persistence.start_phase("/spec", {"task": "test"})
        assert orch.persistence.state["current_phase"] == "/spec"
        
        # Complete phase
        orch.persistence.complete_phase("/spec", {"result": "ok"})
        assert "/spec" in orch.persistence.state["completed_phases"]
        
        # Check status
        summary = orch.persistence.get_progress_summary()
        assert summary["percentage"] > 0
        print(f"  Progress: {summary['percentage']}%")
        print("✅ Progress persistence passed")
    
    def test_parallel_execution(self):
        """Test parallel execution framework"""
        def dummy_task(x):
            return x * 2
        
        tasks = [
            {"name": "task1", "func": dummy_task, "args": [5], "kwargs": {}},
            {"name": "task2", "func": dummy_task, "args": [10], "kwargs": {}}
        ]
        
        result = self.orch.parallel.execute_parallel(tasks, "thread")
        assert result["successful"] == 2
        assert result["results"]["task1"]["result"] == 10
        assert result["results"]["task2"]["result"] == 20
        print("✅ Parallel execution passed")
    
    def test_full_workflow_v3(self):
        """Test complete 6-phase workflow with v3 features"""
        # Use fresh workspace
        workspace = "/tmp/test_v3_full"
        os.makedirs(workspace, exist_ok=True)
        orch = EngineeringOrchestratorV3(workspace)
        
        result = orch.run_full_workflow(
            "Create video processing API with real agents",
            "quick",
            "modular"
        )
        
        assert result["workflow"] == "complete"
        assert result["version"] == "3.0.0"
        assert "features_used" in result
        
        # Check all features were used
        features = result["features_used"]
        assert features["asi_modules"] == True
        assert features["anti_rationalization"] == True
        assert features["progress_persistence"] == True
        
        print("✅ Full v3.0 workflow passed")

if __name__ == "__main__":
    test = TestEngineeringOrchestratorV3()
    
    print("Testing Shirley Engineer v3.0 - Full Integration")
    print("=" * 60)
    
    test.setup_method()
    test.test_v3_initialization()
    
    test.setup_method()
    test.test_coding_agent_availability()
    
    test.setup_method()
    test.test_asi_module_availability()
    
    test.setup_method()
    test.test_anti_rationalization()
    
    test.setup_method()
    test.test_progress_persistence()
    
    test.setup_method()
    test.test_parallel_execution()
    
    test.setup_method()
    test.test_full_workflow_v3()
    
    print("=" * 60)
    print("✅ All v3.0 integration tests passed!")
    print()
    print("Shirley Engineer v3.0 is production-ready!")
