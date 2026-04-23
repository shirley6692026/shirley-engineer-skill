#!/usr/bin/env python3
"""
Coding Agent Integration - Real Codex/Claude Code/Pi spawning
"""

import os
import subprocess
import time
from typing import Dict, List, Optional
from pathlib import Path

class CodingAgentIntegration:
    """Real coding agent integration for /build and /review phases"""
    
    def __init__(self):
        self.agents = {
            "codex": {
                "cmd": "codex",
                "exec_flag": "exec",
                "auto_flag": "--full-auto",
                "pty_required": True
            },
            "claude": {
                "cmd": "claude",
                "print_flag": "--print",
                "permission_flag": "--permission-mode bypassPermissions",
                "pty_required": False
            },
            "pi": {
                "cmd": "pi",
                "pty_required": True
            }
        }
    
    def is_available(self, agent: str) -> bool:
        """Check if coding agent is installed"""
        agent_config = self.agents.get(agent)
        if not agent_config:
            return False
        
        try:
            result = subprocess.run(
                ["which", agent_config["cmd"]],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0
        except:
            return False
    
    def spawn(self, agent: str, task: str, workdir: str = None, 
              timeout: int = 300, background: bool = False) -> Dict:
        """Spawn coding agent for task execution"""
        
        if not self.is_available(agent):
            return {
                "status": "error",
                "error": f"Agent {agent} not found. Install with: npm install -g @anthropic-ai/claude-code"
            }
        
        agent_config = self.agents[agent]
        
        # Build command
        if agent == "codex":
            cmd = [
                agent_config["cmd"],
                agent_config["exec_flag"],
                agent_config["auto_flag"],
                task
            ]
        elif agent == "claude":
            cmd = [
                agent_config["cmd"],
                agent_config["permission_flag"],
                agent_config["print_flag"],
                task
            ]
        elif agent == "pi":
            cmd = [agent_config["cmd"], task]
        else:
            return {"status": "error", "error": f"Unknown agent: {agent}"}
        
        # Execute
        try:
            if background:
                # Background execution
                process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    cwd=workdir
                )
                return {
                    "status": "running",
                    "pid": process.pid,
                    "agent": agent,
                    "task": task[:50]
                }
            else:
                # Foreground execution
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                    cwd=workdir
                )
                
                return {
                    "status": "success" if result.returncode == 0 else "failed",
                    "agent": agent,
                    "task": task[:50],
                    "stdout": result.stdout[:1000],
                    "stderr": result.stderr[:500],
                    "returncode": result.returncode
                }
        
        except subprocess.TimeoutExpired:
            return {
                "status": "timeout",
                "agent": agent,
                "task": task[:50]
            }
        except Exception as e:
            return {
                "status": "error",
                "agent": agent,
                "error": str(e)
            }
    
    def spawn_for_build(self, module: Dict, workdir: str) -> Dict:
        """Spawn coding agent for build phase"""
        
        # Prefer Codex for building, fallback to Claude
        if self.is_available("codex"):
            agent = "codex"
        elif self.is_available("claude"):
            agent = "claude"
        else:
            return {
                "status": "simulated",
                "reason": "No coding agent available",
                "module": module["name"]
            }
        
        task = f"""Build module: {module['name']}
Description: {module['description']}
Requirements:
- Implement core functionality
- Add error handling
- Write docstrings
- Follow PEP 8 style
- Create in directory: {workdir}/src/{module['name']}
"""
        
        return self.spawn(agent, task, workdir)
    
    def spawn_for_review(self, code_files: List[str], review_type: str) -> Dict:
        """Spawn coding agent for review phase"""
        
        # Prefer Claude for review (better analysis)
        if self.is_available("claude"):
            agent = "claude"
        elif self.is_available("codex"):
            agent = "codex"
        else:
            return {
                "status": "simulated",
                "reason": "No coding agent available",
                "files": code_files
            }
        
        task = f"""Review code: {', '.join(code_files)}
Review type: {review_type}
Requirements:
- Check code quality
- Identify bugs
- Suggest improvements
- Check security issues
- Verify test coverage
"""
        
        return self.spawn(agent, task)

# Singleton
_coding_agent = None

def get_coding_agent() -> CodingAgentIntegration:
    global _coding_agent
    if _coding_agent is None:
        _coding_agent = CodingAgentIntegration()
    return _coding_agent
