# Phase 2 Getting Started Guide

**For continuing development on a new PC or with a new agent**

---

## Quick Start (5 minutes)

If you're resuming from a different machine or agent and want to jump straight to Phase 2 development:

```bash
# 1. Clone the repository
git clone https://github.com/SeethepalliRaviK/srksbrain1.git
cd srksbrain1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Verify Phase 1 is complete
python -m cli.main status

# 4. Read the Phase 2 plan
cat docs/superpowers/plans/2026-06-10-mvp-implementation.md | grep -A 50 "Phase 2"

# 5. Read the design spec
cat docs/superpowers/specs/2026-06-10-karpathy-sbrain-design.md | grep -A 50 "Phase 2"

# 6. Start implementing Phase 2
```

---

## Step-by-Step Onboarding

### Step 1: Understand What's Already Built

**Read these files in order (20 minutes):**

1. **`SESSION_HANDOVER.md`** (10 min)
   - Current system status
   - What was built in Phase 1
   - How to verify everything works
   - Known limitations

2. **`docs/superpowers/specs/2026-06-10-karpathy-sbrain-design.md`** (5 min)
   - Architecture overview
   - MVP vs Phase 2-3 scope
   - Technical stack

3. **`README.md`** (3 min)
   - Quick reference for commands
   - Configuration options

**Key understanding to have:**
- Phase 1 is **complete and working**: CLI ingests docs, generates embeddings, stores in SQLite, exports to Obsidian, web viewer displays graph
- Sample data is already ingested (5 documents)
- Database is at `data/sbrain.db`
- Obsidian exports are at `exports/obsidian/`

### Step 2: Clone & Set Up Environment

```bash
# Clone
git clone https://github.com/SeethepalliRaviK/srksbrain1.git
cd srksbrain1

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Verify Phase 1 Works

```bash
# Check status
python -m cli.main status

# Expected output:
# Documents: 5
# Links: 0
# Documents:
#   - sample_1.md
#   - sample_2.md
#   - sample_3.txt
#   - sample_4.md
#   - sample_5.md

# Test web viewer
python -m web.app
# Open http://127.0.0.1:5000 in browser
# You should see 5 nodes in the graph
# Press Ctrl+C to stop
```

If everything works, Phase 1 is verified and ready for Phase 2.

### Step 4: Understand Phase 2 Requirements

Read the Phase 2 scope from the design spec:

**`docs/superpowers/specs/2026-06-10-karpathy-sbrain-design.md` - Search for "Phase 2 Scope"**

**Phase 2 Features (planned):**

1. **Web UI for quick content capture**
   - Replace CLI with web-based document upload
   - Drag-and-drop file upload
   - Paste text directly
   - No command-line needed

2. **Manual tagging & categorization**
   - Tag documents during/after upload
   - Create custom taxonomies
   - Filter graph by tags

3. **Improved graph visualization**
   - Zoom and pan
   - Node styling by tags/categories
   - Edge filtering by similarity threshold
   - Real-time updates

4. **Full-text search**
   - Search documents by content
   - Search by metadata
   - Search results displayed in sidebar

5. **Database statistics**
   - Total documents, average similarity
   - Top connected documents
   - Tag distribution

### Step 5: Review the Implementation Plan

**`docs/superpowers/plans/2026-06-10-mvp-implementation.md`**

The MVP plan is Phase 1. For Phase 2, you'll need to:

1. **Create a new design/plan** following the same process:
   - Use `superpowers:brainstorming` to design Phase 2
   - Use `superpowers:writing-plans` to create implementation plan
   - Use `superpowers:subagent-driven-development` to execute

2. **Or manually implement** based on the Phase 2 scope above

### Step 6: Create a Development Branch

```bash
# Create feature branch for Phase 2
git checkout -b phase-2-features

# OR if you prefer to work on main (not recommended for production):
git checkout master
```

### Step 7: Start Phase 2 Development

**Recommended approach:**

1. **Design Phase 2 properly** (don't skip this):
   ```
   Use superpowers:brainstorming to explore:
   - Which features matter most
   - UI/UX approach (simple web form vs drag-drop)
   - Database schema changes needed
   - API changes needed
   ```

2. **Create implementation plan**:
   ```
   Use superpowers:writing-plans to create:
   - Detailed task breakdown
   - File structure changes
   - Testing approach
   ```

3. **Execute with subagents**:
   ```
   Use superpowers:subagent-driven-development to execute tasks
   ```

---

## Project Structure Reference

```
srksbrain1/
├── core/                          # Core processing modules
│   ├── ingestion.py              # Parse files
│   ├── embeddings.py             # Generate embeddings
│   ├── linking.py                # Compute similarities
│   ├── storage.py                # SQLite operations
│   └── export.py                 # Obsidian export
│
├── cli/
│   └── main.py                   # Typer CLI (Phase 1 - will be extended for Phase 2)
│
├── web/
│   ├── app.py                    # Flask server (needs enhancement for Phase 2)
│   ├── templates/
│   │   └── index.html            # Main page (needs new upload/search UI)
│   └── static/
│       ├── js/graph.js           # vis.js visualization (needs enhancement)
│       └── css/style.css         # Styling (needs update for Phase 2)
│
├── db/
│   ├── init.py                   # Database initialization
│   └── schema.sql                # Database schema (may need updates for tags)
│
├── data/
│   └── sbrain.db                 # SQLite database (auto-created, already has data)
│
├── sample_data/                  # Test documents (keep as-is)
├── exports/obsidian/             # Obsidian exports (auto-generated)
│
├── docs/superpowers/
│   ├── specs/                    # Design specifications
│   └── plans/                    # Implementation plans
│
├── config.py                     # Configuration (settings, thresholds)
├── requirements.txt              # Dependencies
├── README.md                     # Setup guide
├── USER_GUIDE.md                # User documentation
├── SESSION_HANDOVER.md          # Phase 1 handover (for reference)
└── PHASE2_GETTING_STARTED.md    # This file
```

---

## Phase 2 Development Checklist

### Before Starting
- [ ] Clone repo and run `python -m cli.main status` - should show 5 documents
- [ ] Test web viewer - should load http://127.0.0.1:5000
- [ ] Read SESSION_HANDOVER.md - understand Phase 1 scope
- [ ] Read design spec Phase 2 section
- [ ] Create development branch: `git checkout -b phase-2-features`

### During Phase 2
- [ ] Design Phase 2 features (brainstorming)
- [ ] Create implementation plan (writing-plans)
- [ ] Implement with subagents (subagent-driven-development)
- [ ] Test each feature
- [ ] Update documentation

### Before Finishing Phase 2
- [ ] All Phase 2 features implemented and tested
- [ ] Run full test suite
- [ ] Update README.md with new features
- [ ] Update USER_GUIDE.md with new usage patterns
- [ ] Create Phase 3 design (if continuing)
- [ ] Commit with message: `feat: phase 2 complete - web UI, tagging, search`
- [ ] Create git tag: `git tag phase-2-complete`

### After Phase 2
- [ ] Merge to master: `git checkout master && git merge phase-2-features`
- [ ] Push to GitHub: `git push origin master`
- [ ] Create SESSION_HANDOVER.md for Phase 3

---

## Key Files to Understand for Phase 2

### Database Schema Changes Needed?
**Check:** `db/schema.sql`

Currently has:
- `documents` table (id, filename, content, embedding, created_at, file_type, file_size)
- `links` table (id, source_id, target_id, similarity, created_at)

Phase 2 likely needs:
- `tags` table or `document_tags` junction table
- `categories` table (optional)
- Update schema before adding tagging features

### Web App Changes Needed
**Files to modify:**
- `web/app.py` - Add new routes for upload, search, tag management
- `web/templates/index.html` - Add upload form, search box, tag filters
- `web/static/js/graph.js` - Add filter logic, real-time updates
- `web/static/css/style.css` - Update styling for new UI elements

### API Endpoints to Add (Phase 2)
```
POST /api/upload              # Upload document
POST /api/documents/{id}/tags # Add tags to document
GET /api/search?q=...         # Full-text search
GET /api/documents/{id}       # Get document details
GET /api/stats                # Database statistics
```

---

## Common Phase 2 Tasks

### Task: Add a new document via web UI
1. Click "Upload" button (when implemented)
2. Select file or paste text
3. Click "Ingest"
4. Document appears in graph

### Task: Tag documents
1. Click document node
2. In sidebar, click "Add tags"
3. Enter tags (comma-separated)
4. Tags saved to database

### Task: Search documents
1. Use search box in web UI
2. Results shown in sidebar
3. Click result to view full document

### Task: Filter graph by tags
1. Select tags from filter dropdown
2. Graph updates to show only tagged documents
3. Links recalculate for visible documents

---

## Debugging & Troubleshooting

### Database Issues
```bash
# Clear database and start fresh
rm data/sbrain.db
python db/init.py
python -m cli.main ingest sample_data --clear
```

### Flask Server Issues
```bash
# Port already in use?
# Edit config.py and change FLASK_PORT

# Static files not loading?
# Restart Flask server

# Cache issues?
# Clear browser cache (Ctrl+Shift+Delete)
```

### Dependency Issues
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall

# Check versions
pip list | grep -E "flask|typer|sentence-transformers"
```

---

## Git Workflow for Phase 2

### Creating a feature
```bash
git checkout -b feature/web-upload
# ... implement feature ...
git add feature_files.py
git commit -m "feat: web upload interface"
```

### Before pushing
```bash
git log --oneline -5  # Verify commits
git status            # Check for uncommitted changes
```

### Push to GitHub
```bash
git push origin feature/web-upload
# Then create a Pull Request on GitHub, or:
git checkout master
git merge feature/web-upload
git push origin master
git tag phase-2-complete
git push origin --tags
```

---

## Environment Variables (Optional for Phase 2)

If adding features that need external APIs:

Create `.env` file:
```
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

Then in Python:
```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
```

Add to `.gitignore`:
```
.env
.env.local
```

---

## Questions When Starting Phase 2

When using Claude Code or agents for Phase 2, clarify:

1. **Priority of features** - Which Phase 2 features matter most?
   - Web upload UI (saves CLI usage)
   - Tagging system (organization)
   - Search (discovery)
   - Graph improvements (visualization)

2. **Database schema** - Can we add tagging without breaking Phase 1?
   - Migration strategy
   - Backward compatibility

3. **UI approach** - Simple or polished?
   - Bootstrap/Tailwind CSS for styling?
   - Drag-and-drop or simple file input?

4. **Testing** - How to verify Phase 2 works?
   - Unit tests for new features
   - Integration tests with Phase 1
   - End-to-end test with real workflow

5. **Performance** - Any concerns?
   - Embedding generation still fast?
   - Graph visualization with 1000+ nodes?
   - Search performance?

---

## Summary

**To start Phase 2 from a new PC/agent:**

1. Clone repo: `git clone https://github.com/SeethepalliRaviK/srksbrain1.git`
2. Install: `pip install -r requirements.txt`
3. Verify Phase 1: `python -m cli.main status`
4. Read docs: SESSION_HANDOVER.md → design spec → README
5. Create branch: `git checkout -b phase-2-features`
6. Design Phase 2: Use superpowers:brainstorming
7. Plan Phase 2: Use superpowers:writing-plans
8. Implement Phase 2: Use superpowers:subagent-driven-development
9. Test & commit: `git push origin phase-2-features`
10. Update docs & create Phase 3 handover

You now have a complete codebase, clear documentation, and a path forward for Phase 2! 🚀
