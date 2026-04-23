#!/usr/bin/env python3
"""
Parallel Execution - Multi-agent concurrent execution
"""

import concurrent.futures
import time
from typing import Dict, List, Optional, Callable
from pathlib import Path

class ParallelExecution:
    """Execute multiple agents/tasks in parallel"""
    
    def __init__(self, max_workers: int = 4):
        self.max_workers = max_workers
        self.results = {}
        self.errors = {}
    
    def execute_parallel(self, tasks: List[Dict], 
                        executor_type: str = "thread") -> Dict:
        """
        Execute multiple tasks in parallel
        
        Args:
            tasks: List of task dicts with 'name', 'func', 'args', 'kwargs'
            executor_type: 'thread' or 'process'
        
        Returns:
            Dict with results and errors
        """
        print(f"⚡ Executing {len(tasks)} tasks in parallel (max_workers={self.max_workers})")
        
        if executor_type == "thread":
            executor_class = concurrent.futures.ThreadPoolExecutor
        else:
            executor_class = concurrent.futures.ProcessPoolExecutor
        
        results = {}
        errors = {}
        
        with executor_class(max_workers=self.max_workers) as executor:
            # Submit all tasks
            future_to_task = {}
            for task in tasks:
                future = executor.submit(
                    self._execute_task,
                    task["func"],
                    task.get("args", []),
                    task.get("kwargs", {})
                )
                future_to_task[future] = task
            
            # Collect results as they complete
            for future in concurrent.futures.as_completed(future_to_task):
                task = future_to_task[future]
                task_name = task["name"]
                
                try:
                    result = future.result(timeout=300)
                    results[task_name] = {
                        "status": "success",
                        "result": result,
                        "task": task
                    }
                    print(f"  ✅ {task_name} completed")
                
                except Exception as e:
                    errors[task_name] = {
                        "status": "error",
                        "error": str(e),
                        "task": task
                    }
                    print(f"  ❌ {task_name} failed: {str(e)[:100]}")
        
        return {
            "results": results,
            "errors": errors,
            "total": len(tasks),
            "successful": len(results),
            "failed": len(errors)
        }
    
    def _execute_task(self, func: Callable, args: List, kwargs: Dict):
        """Execute a single task"""
        return func(*args, **kwargs)
    
    def execute_build_parallel(self, modules: List[Dict], 
                               build_func: Callable) -> Dict:
        """Build multiple modules in parallel"""
        
        tasks = []
        for module in modules:
            tasks.append({
                "name": f"build_{module['id']}",
                "func": build_func,
                "args": [module],
                "kwargs": {}
            })
        
        return self.execute_parallel(tasks, "thread")
    
    def execute_review_parallel(self, code_files: List[str],
                                review_funcs: List[Callable]) -> Dict:
        """Run multiple review checks in parallel"""
        
        tasks = []
        for i, review_func in enumerate(review_funcs):
            tasks.append({
                "name": f"review_{i}",
                "func": review_func,
                "args": [code_files],
                "kwargs": {}
            })
        
        return self.execute_parallel(tasks, "thread")
    
    def execute_test_parallel(self, test_suites: List[Dict]) -> Dict:
        """Run multiple test suites in parallel"""
        
        tasks = []
        for suite in test_suites:
            tasks.append({
                "name": f"test_{suite['name']}",
                "func": suite["runner"],
                "args": suite.get("args", []),
                "kwargs": suite.get("kwargs", {})
            })
        
        return self.execute_parallel(tasks, "thread")
    
    def spawn_coding_agents_parallel(self, agents_config: List[Dict]) -> Dict:
        """Spawn multiple coding agents in parallel"""
        
        def spawn_agent(config):
            # Import here to avoid circular dependency
            from coding_agent_integration import get_coding_agent
            
            coding_agent = get_coding_agent()
            return coding_agent.spawn(
                agent=config["agent"],
                task=config["task"],
                workdir=config.get("workdir"),
                timeout=config.get("timeout", 300)
            )
        
        tasks = []
        for config in agents_config:
            tasks.append({
                "name": f"agent_{config['agent']}_{config.get('task_id', 'unknown')}",
                "func": spawn_agent,
                "args": [config],
                "kwargs": {}
            })
        
        return self.execute_parallel(tasks, "thread")
    
    def get_optimal_workers(self, task_count: int) -> int:
        """Calculate optimal number of workers"""
        import os
        cpu_count = os.cpu_count() or 4
        
        # Don't exceed CPU cores or task count
        optimal = min(cpu_count, task_count, self.max_workers)
        
        # For I/O bound tasks (network, file), can use more
        return optimal

# Singleton
_parallel = None

def get_parallel_execution(max_workers: int = 4) -> ParallelExecution:
    global _parallel
    if _parallel is None:
        _parallel = ParallelExecution(max_workers)
    return _parallel
