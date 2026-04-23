#!/usr/bin/env python3
"""
Rationalization Guard - Anti-rationalization checks
Prevents skipping critical steps in the engineering workflow
"""

import json
from typing import Dict, List, Optional
from pathlib import Path

class RationalizationGuard:
    """Prevents common rationalizations that skip critical steps"""
    
    def __init__(self):
        self.rationalizations = {
            "/spec": {
                "excuses": [
                    "I already know what to build",
                    "The task is simple, no need for spec",
                    "I'll document as I code",
                    "Specs are overhead for small changes"
                ],
                "rebuttals": [
                    "Even 'simple' tasks have hidden complexity",
                    "Specs catch misunderstandings early",
                    "Documentation during coding is incomplete",
                    "Small changes accumulate into big problems"
                ],
                "required": True,
                "min_content": 100  # Minimum spec length
            },
            "/plan": {
                "excuses": [
                    "I'll figure it out as I go",
                    "Planning takes too long",
                    "Agile means no planning",
                    "I can keep it all in my head"
                ],
                "rebuttals": [
                    "Figuring out as you go leads to rework",
                    "Planning saves time in implementation",
                    "Agile requires planning, just adaptive",
                    "Head-space is limited and error-prone"
                ],
                "required": True,
                "min_modules": 1
            },
            "/test": {
                "excuses": [
                    "I'll add tests later",
                    "The code is obviously correct",
                    "Testing takes too long",
                    "This change is too small to test"
                ],
                "rebuttals": [
                    "Later never comes - tests get deprioritized",
                    "Obvious correctness is often wrong",
                    "Testing saves debugging time",
                    "Small changes can have big impacts"
                ],
                "required": True,
                "min_coverage": 80
            },
            "/review": {
                "excuses": [
                    "I reviewed my own code",
                    "There's no one else to review",
                    "Reviews slow down delivery",
                    "The change is trivial"
                ],
                "rebuttals": [
                    "Self-review misses blind spots",
                    "Use AI agents for review when alone",
                    "Reviews catch bugs before production",
                    "Trivial changes can have security implications"
                ],
                "required": True,
                "min_reviewers": 1
            },
            "/ship": {
                "excuses": [
                    "I'll deploy directly to save time",
                    "The change is safe enough",
                    "Rollback is easy if needed",
                    "We don't need staging"
                ],
                "rebuttals": [
                    "Direct deploy bypasses safety checks",
                    "Safe enough is not a measurable standard",
                    "Rollback under pressure is error-prone",
                    "Staging catches environment-specific issues"
                ],
                "required": True,
                "requires_approval": True
            }
        }
    
    def check_phase(self, phase: str, context: Dict) -> Dict:
        """Check if phase can be skipped with rationalization"""
        
        guard = self.rationalizations.get(phase)
        if not guard:
            return {"allowed": True, "reason": "No guard for this phase"}
        
        # Check if phase is required
        if guard["required"]:
            # Check for common rationalizations
            user_reason = context.get("skip_reason", "")
            
            for excuse in guard["excuses"]:
                if excuse.lower() in user_reason.lower():
                    rebuttal = guard["rebuttals"][guard["excuses"].index(excuse)]
                    return {
                        "allowed": False,
                        "reason": f"Rationalization detected: '{excuse}'",
                        "rebuttal": rebuttal,
                        "phase": phase,
                        "severity": "high"
                    }
        
        # Content validation
        if phase == "/spec":
            spec_content = context.get("spec_content", "")
            if len(spec_content) < guard["min_content"]:
                return {
                    "allowed": False,
                    "reason": f"Spec too short ({len(spec_content)} chars, min {guard['min_content']})",
                    "rebuttal": "Incomplete specs lead to misunderstood requirements",
                    "phase": phase,
                    "severity": "medium"
                }
        
        if phase == "/plan":
            modules = context.get("modules", [])
            if len(modules) < guard["min_modules"]:
                return {
                    "allowed": False,
                    "reason": f"Plan has no modules",
                    "rebuttal": "Every project needs at least one module",
                    "phase": phase,
                    "severity": "medium"
                }
        
        if phase == "/test":
            coverage = context.get("test_coverage", 0)
            if coverage < guard["min_coverage"]:
                return {
                    "allowed": False,
                    "reason": f"Test coverage too low ({coverage}%, min {guard['min_coverage']}%)",
                    "rebuttal": "Low coverage means untested edge cases",
                    "phase": phase,
                    "severity": "high"
                }
        
        if phase == "/review":
            if guard["requires_approval"] and not context.get("approved", False):
                return {
                    "allowed": False,
                    "reason": "Review not approved",
                    "rebuttal": "Unapproved code should not ship",
                    "phase": phase,
                    "severity": "critical"
                }
        
        return {
            "allowed": True,
            "phase": phase,
            "checks_passed": True
        }
    
    def get_rationalization_table(self, phase: str) -> str:
        """Get formatted rationalization table for a phase"""
        
        guard = self.rationalizations.get(phase)
        if not guard:
            return f"No rationalization guard for {phase}"
        
        table = f"\n## Anti-Rationalization: {phase}\n\n"
        table += "| Excuse | Rebuttal |\n"
        table += "|--------|----------|\n"
        
        for excuse, rebuttal in zip(guard["excuses"], guard["rebuttals"]):
            table += f"| {excuse} | {rebuttal} |\n"
        
        return table
    
    def validate_workflow_progression(self, completed_phases: List[str], 
                                     next_phase: str) -> Dict:
        """Validate that workflow progresses in correct order"""
        
        phase_order = ["/spec", "/plan", "/build", "/test", "/review", "/ship"]
        
        if next_phase not in phase_order:
            return {"valid": False, "reason": f"Unknown phase: {next_phase}"}
        
        next_index = phase_order.index(next_phase)
        
        # Check all previous phases are completed
        for i in range(next_index):
            required_phase = phase_order[i]
            if required_phase not in completed_phases:
                return {
                    "valid": False,
                    "reason": f"Cannot {next_phase} without completing {required_phase}",
                    "missing_phase": required_phase,
                    "severity": "critical"
                }
        
        return {
            "valid": True,
            "next_phase": next_phase,
            "completed_phases": completed_phases
        }

# Singleton
_guard = None

def get_rationalization_guard() -> RationalizationGuard:
    global _guard
    if _guard is None:
        _guard = RationalizationGuard()
    return _guard
