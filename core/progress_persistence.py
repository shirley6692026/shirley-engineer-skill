#!/usr/bin/env python3
"""
Progress Persistence - Checkpoint and resume capability
"""

import json
import time
from typing import Dict, List, Optional
from pathlib import Path

class ProgressPersistence:
    """Save and resume workflow progress"""
    
    def __init__(self, workspace: str = "."):
        self.workspace = Path(workspace)
        self.checkpoint_file = self.workspace / ".engineer_checkpoint.json"
        self.state = {
            "version": "2.0.0",
            "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "status": "initialized",
            "current_phase": None,
            "completed_phases": [],
            "phases": {}
        }
    
    def load_checkpoint(self) -> Dict:
        """Load checkpoint from disk"""
        if self.checkpoint_file.exists():
            try:
                with open(self.checkpoint_file) as f:
                    self.state = json.load(f)
                return self.state
            except Exception as e:
                print(f"Warning: Could not load checkpoint: {e}")
                return self.state
        return self.state
    
    def save_checkpoint(self) -> None:
        """Save checkpoint to disk"""
        self.state["updated_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        
        try:
            with open(self.checkpoint_file, 'w') as f:
                json.dump(self.state, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save checkpoint: {e}")
    
    def start_phase(self, phase: str, context: Dict = None) -> None:
        """Record phase start"""
        self.state["current_phase"] = phase
        self.state["status"] = f"running_{phase.replace('/', '')}"
        
        if phase not in self.state["phases"]:
            self.state["phases"][phase] = {}
        
        self.state["phases"][phase]["started_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        self.state["phases"][phase]["status"] = "running"
        self.state["phases"][phase]["context"] = context or {}
        
        self.save_checkpoint()
    
    def complete_phase(self, phase: str, result: Dict) -> None:
        """Record phase completion"""
        if phase not in self.state["completed_phases"]:
            self.state["completed_phases"].append(phase)
        
        self.state["current_phase"] = None
        
        if phase in self.state["phases"]:
            self.state["phases"][phase]["completed_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
            self.state["phases"][phase]["status"] = "completed"
            self.state["phases"][phase]["result"] = result
        
        # Check if all phases complete
        if len(self.state["completed_phases"]) == 6:
            self.state["status"] = "completed"
        else:
            self.state["status"] = "in_progress"
        
        self.save_checkpoint()
    
    def fail_phase(self, phase: str, error: str) -> None:
        """Record phase failure"""
        if phase in self.state["phases"]:
            self.state["phases"][phase]["failed_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
            self.state["phases"][phase]["status"] = "failed"
            self.state["phases"][phase]["error"] = error
        
        self.state["status"] = f"failed_{phase.replace('/', '')}"
        self.save_checkpoint()
    
    def can_resume(self) -> bool:
        """Check if workflow can be resumed"""
        if not self.checkpoint_file.exists():
            return False
        
        state = self.load_checkpoint()
        
        # Can resume if in progress and not completed
        if state["status"] == "completed":
            return False
        
        if state["status"].startswith("failed"):
            # Can resume from failed phase
            return True
        
        if state["status"].startswith("running"):
            # Can resume running phase
            return True
        
        if state["status"] == "in_progress":
            return True
        
        return False
    
    def get_resume_point(self) -> Optional[str]:
        """Get the phase to resume from"""
        state = self.load_checkpoint()
        
        if not self.can_resume():
            return None
        
        # If currently running a phase, resume that
        if state["current_phase"]:
            return state["current_phase"]
        
        # Find first incomplete phase
        phase_order = ["/spec", "/plan", "/build", "/test", "/review", "/ship"]
        for phase in phase_order:
            if phase not in state["completed_phases"]:
                return phase
        
        return None
    
    def get_phase_status(self, phase: str) -> Dict:
        """Get status of a specific phase"""
        return self.state["phases"].get(phase, {
            "status": "not_started",
            "started_at": None,
            "completed_at": None
        })
    
    def reset(self) -> None:
        """Reset checkpoint"""
        self.state = {
            "version": "2.0.0",
            "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "status": "initialized",
            "current_phase": None,
            "completed_phases": [],
            "phases": {}
        }
        
        if self.checkpoint_file.exists():
            self.checkpoint_file.unlink()
    
    def get_progress_summary(self) -> Dict:
        """Get human-readable progress summary"""
        total_phases = 6
        completed = len(self.state["completed_phases"])
        percentage = (completed / total_phases) * 100
        
        return {
            "percentage": round(percentage, 1),
            "completed": completed,
            "total": total_phases,
            "current_phase": self.state["current_phase"],
            "status": self.state["status"],
            "can_resume": self.can_resume()
        }

# Singleton
_persistence = None

def get_progress_persistence(workspace: str = ".") -> ProgressPersistence:
    global _persistence
    if _persistence is None:
        _persistence = ProgressPersistence(workspace)
    return _persistence
