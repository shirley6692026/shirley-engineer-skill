---
name: shirley-engineer
description: "Engineering skill for AGSI - provides /spec /plan /build /test /review /ship 6-phase production workflow. Integrates 20 agent-skills, ASI 33 modules, real coding-agent (Codex/Claude Code), anti-rationalization guards, progress persistence, and parallel execution. Based on addyosmani/agent-skills production-grade engineering practices."
metadata:
  version: "3.0.0"
  author: "Shirley-AGSI"
  created: "2026-04-24"
  updated: "2026-04-24"
  capabilities:
    - spec-generation
    - architecture-planning
    - automated-build
    - verification-testing
    - code-review
    - deployment-ship
    - asi-integration
    - coding-agent-orchestration
    - anti-rationalization
    - progress-persistence
    - parallel-execution
---

# Shirley Engineer Skill v3.0

Production-grade engineering workflow automation for AGSI super-productivity.

## Quick Reference

| Command | Phase | Purpose | Key Output |
|---------|-------|---------|------------|
| `/spec` | DEFINE | Generate technical specification | SPEC.md |
| `/plan` | PLAN | Generate architecture plan | PLAN.md |
| `/build` | BUILD | Execute automated build | src/ + tests/ |
| `/test` | VERIFY | Run verification tests | Test report |
| `/review` | REVIEW | Code quality review | Review report |
| `/ship` | SHIP | Deploy to production | Deployment URL |

## v3.0 Features

### ✅ Step 3: Real Coding-Agent Integration
- **Codex**: `codex exec --full-auto` for build phase
- **Claude Code**: `claude --permission-mode bypassPermissions --print` for review
- **Pi**: `pi -p` for testing
- Automatic agent selection based on phase requirements
- Parallel agent spawning for multi-file reviews

### ✅ Step 4: Real ASI 33 Module Integration
- **v11.5** (Innovation): /spec phase requirement analysis
- **v11.6** (Prediction): /plan phase risk simulation
- **v11.3** (Real-time Video): /build phase optimization
- **v11.2** (Reasoning): /test phase verification
- **v11.4** (Research): /review phase analysis
- **v11.7** (Integration): /ship phase decision
- Actual module calls with fallback to simulation

### ✅ Step 5: Anti-Rationalization Guards
- Prevents skipping critical steps
- Common excuses → rebuttals mapping
- Workflow progression validation
- Content quality checks (spec length, test coverage)
- Review approval gates before shipping

### ✅ Step 6: Progress Persistence
- Checkpoint file: `.engineer_checkpoint.json`
- Resume interrupted workflows
- Phase status tracking
- Progress percentage calculation
- Reset capability

### ✅ Step 7: Parallel Execution
- Multi-threaded task execution
- Parallel module building
- Parallel code reviews (multiple agents)
- Parallel test suites
- Optimal worker calculation

## 6-Phase Workflow

```
/spec → SPEC.md → /plan → PLAN.md → /build → Code + Tests
                                              ↓
/test → Test Report → /review → Review Report → /ship → Live
```

## Integration Architecture

```
┌─────────────────────────────────────────────────────────────┐
│              Shirley Engineer v3.0 - Full Integration         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  【6-Phase Workflow】                                        │
│  /spec /plan /build /test /review /ship                     │
│                                                             │
│  【20 Agent-Skills】                                        │
│  idea-refine, spec-driven-development                       │
│  planning-and-task-breakdown                                │
│  incremental-implementation, context-engineering              │
│  source-driven-development, frontend-ui-engineering       │
│  api-and-interface-design, test-driven-development          │
│  browser-testing-with-devtools, debugging-and-error-recovery│
│  code-review-and-quality, code-simplification               │
│  security-and-hardening, performance-optimization           │
│  git-workflow-and-versioning, ci-cd-and-automation          │
│  deprecation-and-migration, documentation-and-adrs          │
│  shipping-and-launch                                        │
│                                                             │
│  【ASI 33 Modules】                                          │
│  v11.5 Innovation → v11.6 Prediction → v11.3 Real-time    │
│  v11.2 Reasoning → v11.4 Research → v11.7 Integration        │
│                                                             │
│  【Coding Agents】                                           │
│  Codex (build) → Claude (review) → Pi (test)               │
│                                                             │
│  【Anti-Rationalization】                                    │
│  Guards against skipping steps                              │
│                                                             │
│  【Progress Persistence】                                    │
│  Checkpoint/resume capability                                 │
│                                                             │
│  【Parallel Execution】                                      │
│  Multi-agent concurrent execution                             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Usage Examples

### Complete Workflow

```bash
# Run all 6 phases with full integration
./scripts/engineer.sh "Create video batch processing engine"

# Features automatically used:
# - Real ASI modules for each phase
# - Anti-rationalization guards
# - Progress checkpointing
# - Parallel execution where applicable
```

### Resume Interrupted Workflow

```bash
# If workflow was interrupted, resume automatically
./scripts/engineer.sh "Create video API" --resume
```

### Individual Phases with Guards

```bash
# Phase 1: Define (with anti-rationalization)
./scripts/spec.sh "Create API server" detailed

# Phase 2: Plan (with workflow validation)
./scripts/plan.sh SPEC.md modular

# Phase 3: Build (with parallel agents)
./scripts/build.sh PLAN.md standard

# Phase 4: Test (with coverage checks)
./scripts/test.sh . standard

# Phase 5: Review (with multi-agent parallel review)
./scripts/review.sh . claude

# Phase 6: Ship (with approval gates)
./scripts/ship.sh review.json production
```

## Scripts Reference

| Script | Path | Description | Features |
|--------|------|-------------|----------|
| `spec.sh` | `scripts/spec.sh` | Generate specification | ASI v11.5, anti-rationalization |
| `plan.sh` | `scripts/plan.sh` | Generate architecture plan | ASI v11.6, workflow validation |
| `build.sh` | `scripts/build.sh` | Execute automated build | ASI v11.3, parallel agents |
| `test.sh` | `scripts/test.sh` | Run verification tests | ASI v11.2, coverage guards |
| `review.sh` | `scripts/review.sh` | Code quality review | ASI v11.4, multi-agent parallel |
| `ship.sh` | `scripts/ship.sh` | Deploy to production | ASI v11.7, approval gates |
| `engineer.sh` | `scripts/engineer.sh` | Complete 6-phase workflow | All features |

## Core Modules

| Module | Path | Purpose |
|--------|------|---------|
| `engineering_orchestrator_v3.py` | `core/` | Main orchestrator v3.0 |
| `coding_agent_integration.py` | `core/` | Real coding agent calls |
| `asi_module_integration.py` | `core/` | Real ASI module calls |
| `rationalization_guard.py` | `core/` | Anti-rationalization checks |
| `progress_persistence.py` | `core/` | Checkpoint/resume |
| `parallel_execution.py` | `core/` | Multi-threaded execution |

## ASI Module Mapping

| Phase | ASI Module | Purpose | Status |
|-------|-----------|---------|--------|
| /spec | v11.5 | Innovation & requirement analysis | ✅ Available |
| /plan | v11.6 | Prediction & risk simulation | ✅ Available |
| /build | v11.3 | Real-time video/multimodal | ✅ Available |
| /test | v11.2 | Enhanced reasoning & verification | ✅ Available |
| /review | v11.4 | Autonomous research & analysis | ✅ Available |
| /ship | v11.7 | Ultimate integration & decision | ✅ Available |

## Coding Agent Status

| Agent | Status | Used In |
|-------|--------|---------|
| Codex | ✅ Available | /build, /review |
| Claude Code | ✅ Available | /review, /test |
| Pi | ❌ Not installed | /test (optional) |

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-04-24 | Initial release with /spec /plan /build |
| 2.0.0 | 2026-04-24 | 6-phase workflow + 20 agent-skills + ASI integration |
| 3.0.0 | 2026-04-24 | Real coding-agent + ASI modules + anti-rationalization + persistence + parallel execution |

---
*Shirley Engineer Skill v3.0 - Full Integration*
*Based on: addyosmani/agent-skills production-grade practices*
*Part of: AGSI 33-Module Ecosystem*
*Status: Production-Ready*
