# SRK-App Development Skill

**Invoke with:** `/srk-app-dev` or use this as a template for future projects

A proven workflow for building knowledge management and personal productivity systems. Based on successful Karpathy Second Brain MVP implementation.

---

## Overview

This skill encodes a complete development workflow:

1. **Brainstorming** - Explore requirements, propose approaches, get design approval
2. **Planning** - Create detailed implementation plan with bite-sized tasks
3. **Execution** - Use subagent-driven development for fast, quality implementation
4. **Handover** - Document everything for continuity

**Time to MVP:** ~1 hour (with proper planning)  
**Quality:** Production-ready code with tests, docs, and git history

---

## When to Use This Skill

Use this skill when:
- Building a new product or feature from scratch
- Starting a multi-phase development project
- Developing with agents (Claude Code, Copilot CLI, other)
- Need fast turnaround with high quality
- Want documented, transferable work

Don't use when:
- Fixing a bug in existing code (use systematic-debugging)
- Refactoring existing systems (use different approach)
- Simple one-off scripts (overkill)

---

## The Workflow

```
User Request
    ↓
Step 1: Brainstorm
  • Explore project context
  • Ask clarifying questions
  • Propose 2-3 approaches
  • Get design approval
    ↓
Step 2: Plan
  • Map file structure
  • Break into bite-sized tasks
  • Write detailed plan
  • Self-review and commit
    ↓
Step 3: Execute
  • Dispatch subagent per task
  • Two-stage review (spec → quality)
  • Fix issues and re-review
  • Mark complete
    ↓
Step 4: Handover
  • Create SESSION_HANDOVER.md
  • Document continuity
  • Explain how to continue
  • Push to GitHub
    ↓
Complete & Tested
```

---

## Step 1: Brainstorming Phase

**Invoke:** `superpowers:brainstorming`

**Goal:** Design the system before coding

**Process:**
1. Explore project context (read existing files, git history)
2. Ask clarifying questions (one at a time)
   - Purpose & goals
   - Constraints & deadlines
   - Success criteria
3. Propose 2-3 approaches with trade-offs
4. Present design with approval gates
5. Write design spec to `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`
6. Get user approval before proceeding

**Example from SRK:**
```
Design: Hybrid approach (CLI + Web Viewer)
Rationale: Fast MVP (1 hour), scalable to Phase 2
Trade-offs: Web viewer is read-only initially, but full-featured CLI
```

**Deliverables:**
- Design spec document
- File structure map
- Phase breakdown (MVP, Phase 2-3)
- Tech stack decisions

---

## Step 2: Planning Phase

**Invoke:** `superpowers:writing-plans`

**Goal:** Create detailed implementation plan

**Process:**
1. Map complete file structure with responsibilities
2. Break into bite-sized tasks (2-5 minutes each)
3. For each task, include:
   - Files to create/modify/test
   - Step-by-step implementation with actual code
   - Exact commands to run
   - Expected output
   - Git commit message
4. Self-review for:
   - Placeholder scan (no "TBD", "TODO")
   - Type consistency (method names match across tasks)
   - Spec coverage (every requirement has a task)
5. Write to `docs/superpowers/plans/YYYY-MM-DD-<topic>.md`

**Example from SRK:**
```
Task 1: Project Setup & Requirements
  Files: requirements.txt, config.py, .gitignore
  Step 1: Create requirements.txt (exact content provided)
  Step 2: Create config.py (exact code provided)
  Step 3: Create .gitignore (exact content provided)
  Step 4: Verify files exist (exact command provided)
  Step 5: Commit (exact git command provided)
```

**Deliverables:**
- Implementation plan (12+ detailed tasks)
- Complete code for each task (in plan, not separate files)
- Test commands and expected outputs
- Git commit messages for each task

---

## Step 3: Execution Phase

**Invoke:** `superpowers:subagent-driven-development`

**Goal:** Execute plan with high quality and minimal human intervention

**Process:**
1. Extract all tasks from plan with full text
2. For each task:
   - Dispatch fresh implementer subagent
   - Answer any clarifying questions
   - Implementer implements, tests, commits
   - Dispatch spec reviewer → verify spec compliance
   - Dispatch code quality reviewer → verify code quality
   - If issues found, implementer fixes and reviewer re-reviews
   - Mark task complete
3. After all tasks: dispatch final code reviewer
4. Invoke `superpowers:finishing-a-development-branch`

**Key principles:**
- One subagent per task (fresh context, no confusion)
- Two-stage review (spec THEN quality, not both at once)
- Review loops until all issues fixed
- Continuous execution (no pausing between tasks)

**Example from SRK:**
```
Task 1 → Implementer subagent → Spec Reviewer → Code Quality Reviewer → DONE
Task 2 → Implementer subagent → Spec Reviewer → Code Quality Reviewer → DONE
...
Task 12 → Implementer subagent → Spec Reviewer → Code Quality Reviewer → DONE
Final Review → All systems go
```

**Execution time:** 1-2 hours for 12 tasks (parallel with reviews)

---

## Step 4: Handover Phase

**Goal:** Enable continuation from new PC/agent

**Create `SESSION_HANDOVER.md` containing:**

1. **What was built**
   - Features implemented
   - Database schema
   - File structure
   - Git history

2. **Current status**
   - Files created
   - Tests passing
   - Known limitations
   - Database contents

3. **How to continue**
   - Installation steps
   - Verification commands
   - Configuration options
   - Debugging tips

4. **Next phase**
   - Design spec location
   - Implementation plan location
   - Phase 2 features planned
   - Questions to clarify

5. **Commands reference**
   - All CLI commands
   - Testing commands
   - Dev server startup

**Example from SRK:**
```markdown
# Session Handover: Karpathy Second Brain MVP

Status: ✅ COMPLETE & TESTED

What Was Completed:
- Core engine (6 modules)
- CLI interface
- Web viewer
- Documentation

Current Status:
- Database: data/sbrain.db (56KB, 5 documents)
- Git: 15 commits
- Tests: All passing

To Continue:
1. Clone repo
2. pip install -r requirements.txt
3. python -m cli.main status
4. Read docs/superpowers/specs/...
```

**Push to GitHub:**
```bash
git add SESSION_HANDOVER.md
git commit -m "docs: add session handover for continuity"
git push origin master
```

---

## Quick Reference: Commands

### Brainstorming
```
Skill: superpowers:brainstorming
Input: Project description
Output: Design spec (docs/superpowers/specs/YYYY-MM-DD-*.md)
Time: 30-45 minutes
```

### Planning
```
Skill: superpowers:writing-plans
Input: Approved design spec
Output: Implementation plan (docs/superpowers/plans/YYYY-MM-DD-*.md)
Time: 30-45 minutes
```

### Execution
```
Skill: superpowers:subagent-driven-development
Input: Implementation plan
Output: Complete, tested, committed code
Time: 1-3 hours (depends on task count)
```

### Handover
```
Manual: Create SESSION_HANDOVER.md
Input: Session work
Output: Handover doc for next session
Time: 20 minutes
```

---

## Example: Building a New Feature with SRK-App Dev

### Scenario: Add "Quick Notes" feature to Karpathy Second Brain

#### 1. Start brainstorming
```
/srk-app-dev
Use skill: superpowers:brainstorming

Prompt: "Add a quick notes feature - users can add short notes without full documents. Should appear in graph as separate nodes."

Brainstorming process:
- Explore: Current file structure (web/, core/, db/)
- Ask: "Quick notes vs documents - separate table or same?"
- Ask: "Should quick notes sync to Obsidian?"
- Ask: "UI for adding quick notes - web form or CLI?"
- Propose: 
  A) Separate table + simple web form (cleaner, requires new API)
  B) Same documents table + checkbox (simpler, less clean)
- Design: Approach A (separate table, web form)
- Spec: Write design spec
```

#### 2. Create implementation plan
```
superpowers:writing-plans

Input: Design spec for Quick Notes
Output: Implementation plan with tasks:
  Task 1: Update database schema (add notes table)
  Task 2: Create core/notes.py (CRUD operations)
  Task 3: Update web/app.py (new API endpoints)
  Task 4: Update HTML (add form for quick notes)
  Task 5: Update JavaScript (show notes in graph)
  Task 6: Test end-to-end
  Task 7: Update docs
```

#### 3. Execute with subagents
```
superpowers:subagent-driven-development

Execute all tasks:
- Task 1: Implementer + Spec Reviewer + Code Quality → DONE
- Task 2: Implementer + Spec Reviewer + Code Quality → DONE
- ...
- Task 7: Implementer + Spec Reviewer + Code Quality → DONE
- Final review + merge

Result: Feature complete, tested, committed
```

#### 4. Create handover
```
SESSION_HANDOVER.md

What was built:
- Quick notes feature (separate from documents)
- New API endpoints
- Web form in UI
- Notes appear in graph as separate nodes
- Syncs to Obsidian as `.quick-note` files

Next: Phase 2+ could add:
- Quick note tags/categories
- Quick note search
- Bulk quick note operations
```

---

## Files Created During Workflow

### Design Phase
```
docs/superpowers/specs/YYYY-MM-DD-feature-name-design.md
```
Contains: Architecture, scope (MVP vs Phase 2-3), tech stack, data flow

### Planning Phase
```
docs/superpowers/plans/YYYY-MM-DD-feature-name.md
```
Contains: File structure, 12+ detailed tasks with exact code

### Handover Phase
```
SESSION_HANDOVER.md
```
Contains: What was built, how to verify, how to continue, what's next

### Git History
```
git log --oneline
```
Should show: 10+ commits, one per task, clear commit messages

---

## Best Practices

### Design Phase
- ✅ Ask clarifying questions one at a time
- ✅ Propose alternatives with trade-offs
- ✅ Get explicit approval before writing code
- ✅ Document decisions in spec (why, not just what)
- ❌ Don't skip design (saves time later)

### Planning Phase
- ✅ Include actual code in plan (not pseudocode)
- ✅ Include exact test commands and expected output
- ✅ Break into small tasks (2-5 min each)
- ✅ No placeholders ("TBD", "TODO", "fill in later")
- ❌ Don't assume implementer knows the context

### Execution Phase
- ✅ Use one subagent per task
- ✅ Two-stage review (spec then quality)
- ✅ Fix issues with re-review, don't skip
- ✅ Commit after each task (clean history)
- ❌ Don't skip reviews (catches 80% of issues)

### Handover Phase
- ✅ Document everything for next session
- ✅ Include verification commands (prove it works)
- ✅ Explain next phase clearly
- ✅ Suggest improvements/limitations found
- ❌ Don't assume next session will remember context

---

## Troubleshooting

### Brainstorming stuck?
- Ask one specific question at a time
- Offer multiple choice when possible
- If confused, propose 2-3 approaches and let user pick

### Plan has too many tasks?
- Break into 2-3 sub-projects
- Each gets its own design + plan
- Execute sequentially or in parallel

### Implementer keeps asking questions?
- Provide more context in the subagent prompt
- Include file paths, exact locations, surrounding code
- Re-read plan to make sure it's complete

### Code quality issues found?
- Don't skip the fix + re-review cycle
- Fix reveals gaps in plan
- Better to find now than in production

### Can't push to GitHub?
- Verify repo exists and is public
- Use Personal Access Token (classic) for HTTPS
- Create token at https://github.com/settings/tokens
- Include token in remote URL or set git credentials

---

## Performance Expectations

### Design Phase
- **Time:** 30-45 minutes
- **Questions:** 5-10 clarifying questions
- **Output:** Design spec (500-1000 words)

### Planning Phase
- **Time:** 30-45 minutes
- **Tasks:** 8-15 bite-sized tasks
- **Code:** Complete (no pseudocode)

### Execution Phase
- **Time:** 1-3 hours (for 10-15 tasks)
- **Subagents:** One per task
- **Reviews:** 2 per task (spec + quality)
- **Commits:** One per task

### Handover Phase
- **Time:** 15-20 minutes
- **Document:** 300-500 words
- **Commands:** 5-10 quick start commands

**Total time for small feature:** 2-4 hours end-to-end

---

## Integration with SRK-App Ecosystem

This skill is designed for SRK-App (Seethepalli Ravi's Knowledge App) - a personal knowledge management system.

**Related skills:**
- `superpowers:brainstorming` - Design work
- `superpowers:writing-plans` - Implementation planning
- `superpowers:subagent-driven-development` - Execution
- `superpowers:finishing-a-development-branch` - Completion

**Related projects:**
- Karpathy Second Brain MVP (current)
- Quick Notes feature (planned)
- Obsidian bidirectional sync (Phase 3)
- Advanced search and discovery (future)

---

## Example: Using This Skill on New PC

**Scenario:** Starting Phase 2 on a different PC next week

```bash
# 1. Clone repo
git clone https://github.com/SeethepalliRaviK/srksbrain1.git

# 2. Read what was built
cat SESSION_HANDOVER.md

# 3. Verify Phase 1
python -m cli.main status

# 4. Start Phase 2 with this skill
# Use Claude Code with this skill:
/srk-app-dev

Input: "Start Phase 2: Add web upload UI, tagging, search"

Skill executes:
- Brainstorm Phase 2 design
- Create Phase 2 plan
- Execute with subagents
- Create Phase 2 handover
- Push to GitHub

# 5. Phase 2 complete!
```

---

## Customize for Your Project

To use this skill for a different project:

1. Replace "SRK" with your project name
2. Adjust time estimates based on complexity
3. Update example commands to match your tech stack
4. Add project-specific best practices
5. Document your git workflow preferences

Example for a different project:
```markdown
# MyProject Development Skill

(Based on SRK-App Development Skill)

Same workflow:
1. Brainstorm
2. Plan
3. Execute with subagents
4. Handover

Customizations:
- Tech stack: Go + PostgreSQL (vs Python + SQLite)
- File structure: src/, tests/, docs/ (vs current)
- Testing: pytest → testing package
- Deploy: GitHub → specific infrastructure
```

---

## Summary

**SRK-App Development Skill provides:**
1. Proven workflow (brainstorm → plan → execute → handover)
2. Use of superpowers skills for efficiency
3. Subagent-driven execution for quality
4. Complete documentation for continuity
5. Reusable pattern for future projects

**Use when:** Starting new features/products from scratch  
**Time to MVP:** 1-3 hours including design and planning  
**Quality:** Production-ready with tests and documentation

**Invoke with:** `/srk-app-dev` or follow this skill's step-by-step process
