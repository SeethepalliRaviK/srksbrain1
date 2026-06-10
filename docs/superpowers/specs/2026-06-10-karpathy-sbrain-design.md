# Karpathy Second Brain System - Design Specification

**Date:** 2026-06-10  
**Status:** Design Approved  
**User:** Ravi (seethepalliravi@gmail.com)  
**Repository:** https://github.com/SeethepalliRaviK/srksbrain1

---

## Executive Summary

Build a hybrid CLI + Web Viewer personal knowledge management system that captures content from multiple sources, automatically links related documents using embeddings, and exports to Obsidian for visualization. MVP delivers a working 1-hour prototype with conservative linking; Phases 2-3 add UI, advanced features, and bidirectional sync.

---

## System Goals

1. **Personal knowledge capture & organization** — save articles, notes, insights from any source
2. **Learning & skill development** — structure educational content and track progress
3. **Project/research management** — organize work across initiatives
4. **Knowledge graph visualization** — surface connections between concepts

---

## Architecture

### Two-Layer Design

```
┌─────────────────────────────────────────┐
│         User Input Layer                │
├────────────┬──────────────────┬─────────┤
│   CLI      │   Web Viewer     │ Obsidian│
│ (Ingest)   │   (Visualize)    │ (Export)│
└────┬───────┴────────┬─────────┴────┬────┘
     │                │              │
     └────────────────┼──────────────┘
                      │
              ┌───────▼────────┐
              │  Core Engine   │
              │  (Python)      │
              ├────────────────┤
              │ • Ingestion    │
              │ • Embeddings   │
              │ • Linking      │
              │ • Export       │
              └───────┬────────┘
                      │
              ┌───────▼────────┐
              │  SQLite DB     │
              │  (with vectors)│
              └────────────────┘
```

**Core Engine:** Handles all knowledge processing (ingestion, embedding, linking, storage)  
**Web Viewer:** Read-only Flask app for graph visualization  
**CLI:** Command-line interface for batch operations  
**Obsidian Export:** Markdown + wiki-links format

---

## MVP Scope (Phase 1 - 1 Hour)

### Core Features

**CLI Capabilities:**
- Ingest local files: markdown (.md), text (.txt), PDF (.pdf)
- Parse and extract text from each file
- Generate embeddings using sentence-transformers (local, offline)
- Store documents + embeddings + metadata in SQLite
- **Automatic Linking:** Find related documents via embedding similarity
  - Use cosine similarity with conservative threshold (low sensitivity)
  - Create bidirectional edges between documents
- Export knowledge graph to Obsidian format (markdown files with `[[wiki-links]]`)

**Web Viewer:**
- Single-page Flask app
- Interactive graph visualization (vis.js or similar)
- Node = document, Edge = automatic link
- Click node to preview document content
- Basic search/filter by title
- Read-only (no editing in MVP)

**Not Included in MVP:**
- Tagging/categorization UI
- Timeline view
- Web scraping
- AI summarization
- Bidirectional sync

### Success Criteria

1. CLI successfully ingests 5 diverse sample files
2. Embeddings generated and stored without errors
3. Automatic linking creates edges (conservative threshold applied)
4. Obsidian export creates valid markdown with wiki-links
5. Web viewer loads and displays graph with clickable nodes
6. No runtime errors on fresh data

### Sample Test Data

I will create 5 markdown/text files covering:
- AI/ML concepts (e.g., attention mechanisms)
- Learning strategies (e.g., spaced repetition)
- Productivity/research management
- Knowledge organization principles
- Project management

These ensure the system works across content types and thresholds can be validated.

---

## Technical Stack

| Component | Choice | Rationale |
|-----------|--------|-----------|
| Language | Python 3.10+ | Fast prototyping, strong NLP ecosystem |
| Storage | SQLite + sqlite-vec | Local, zero-config, vector search built-in |
| Embeddings | sentence-transformers | Free, works offline, ~500MB footprint |
| Web Framework | Flask | Minimal, fast to build |
| Graph Viz | vis.js | Lightweight, interactive |
| File Parsing | PyPDF2, python-docx, markdown-parser | Standard, reliable |
| CLI | Typer/Click | Clean argument parsing |

### Database Schema (High-Level)

```sql
documents
├── id (primary key)
├── filename
├── content (full text)
├── embedding (vector)
├── created_at
└── metadata (JSON)

links
├── source_id (foreign key)
├── target_id (foreign key)
├── similarity (float, 0-1)
└── created_at
```

---

## Project Structure

```
kpathy-sbrain/
├── core/
│   ├── __init__.py
│   ├── ingestion.py          # Parse files, extract text
│   ├── embeddings.py         # Generate embeddings locally
│   ├── linking.py            # Find connections via similarity
│   ├── storage.py            # SQLite operations
│   └── export.py             # Export to Obsidian format
├── cli/
│   ├── __init__.py
│   └── main.py               # CLI entry point (Typer commands)
├── web/
│   ├── app.py                # Flask server
│   ├── templates/
│   │   └── index.html        # Graph visualization
│   └── static/
│       ├── js/graph.js       # vis.js integration
│       └── css/style.css
├── db/
│   ├── schema.sql            # Database initialization
│   └── init.py               # DB setup helper
├── config.py                 # Settings, paths, thresholds, API keys
├── requirements.txt          # Python dependencies
├── README.md                 # Setup instructions, quick start
├── USER_GUIDE.md             # How to use the system
├── sample_data/
│   ├── sample_1.md
│   ├── sample_2.md
│   ├── sample_3.txt
│   ├── sample_4.pdf
│   └── sample_5.md
└── .gitignore
```

---

## Data Flow

```
1. User runs CLI command: "python -m cli.main ingest sample_data/"
                              ↓
2. Ingestion: Parse files, extract text
                              ↓
3. Embeddings: Generate vectors using sentence-transformers
                              ↓
4. Storage: Save documents + embeddings + metadata to SQLite
                              ↓
5. Linking: Compute cosine similarity between all pairs
            Apply conservative threshold → create edges
                              ↓
6. Export: Generate markdown files with [[wiki-links]] for Obsidian
                              ↓
7. Web Viewer: Flask reads SQLite → renders graph visualization
```

---

## Configuration & Thresholds

**config.py will include:**

```python
# Embedding
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
USE_LOCAL_EMBEDDINGS = True

# Linking (Conservative - Low Sensitivity)
SIMILARITY_THRESHOLD = 0.65  # Only link if cosine similarity > 65%
MIN_DOCUMENT_LENGTH = 50     # Skip very short documents

# Paths
DB_PATH = "data/sbrain.db"
EXPORT_DIR = "exports/obsidian"
SAMPLE_DATA_DIR = "sample_data"

# Web Viewer
FLASK_PORT = 5000
FLASK_DEBUG = True
```

Conservative threshold (0.65) ensures only strong thematic connections are linked, preventing noise.

---

## Phase 2 Scope (Post-MVP)

- Web UI for quick content capture
- Manual tagging and categorization
- Improved graph visualization (zoom, pan, styling)
- Full-text search interface
- Metadata filtering

---

## Phase 3 Scope (Advanced)

- AI summarization (using Claude/OpenAI API)
- Timeline/chronology view
- Bidirectional sync with Obsidian (detect changes, update back)
- Web scraping and URL capture
- Local LLM integration for smarter linking

---

## Documentation & Code Quality

**README.md:**
- Installation steps (Python version, dependency installation)
- Quick start (ingest sample data, view graph, export to Obsidian)
- Configuration guide
- Troubleshooting

**USER_GUIDE.md:**
- How to add your own documents
- Understanding the knowledge graph
- Interpreting links and similarity scores
- Export workflow to Obsidian
- Tips for best results

**Code Documentation:**
- All functions have docstrings (purpose, args, return)
- Complex logic has inline comments explaining the WHY
- Threshold rationale documented in config.py

---

## GitHub Workflow

1. Build and test locally in `E:\Claude Projects\kpathy-Sbrain`
2. Test MVP with sample data
3. Check with user before pushing to: https://github.com/SeethepalliRaviK/srksbrain1
4. On successful phase completion, create tagged commit and push
5. Each phase: new branch, merge via PR to main after testing

---

## Testing & Validation

**MVP Validation (1 hour):**
1. CLI ingests 5 sample files without error
2. Embeddings successfully generated and stored
3. Linking creates appropriate edges (check graph visualization)
4. Obsidian export produces valid markdown
5. Web viewer loads graph and renders nodes/edges
6. No crashes on fresh run

**Per-Phase Validation:**
- Phase 2: New UI features work as designed
- Phase 3: Advanced features tested with real user workflows

---

## Success Metrics

- ✅ One-click setup (requirements.txt + sample data)
- ✅ Automatic linking identifies meaningful connections (manual spot-check)
- ✅ Obsidian export is usable (no malformed links)
- ✅ Web viewer is responsive and interactive
- ✅ Code is readable and well-documented
- ✅ System works fully offline (except optional API integrations)

---

## Open Questions / Future Decisions

1. **Embedding model:** sentence-transformers/all-MiniLM-L6-v2 is the default; user can swap via config
2. **Similarity threshold:** 0.65 is conservative; can be tuned per user preference
3. **Graph viz library:** vis.js is lightweight; consider Cytoscape.js if more features needed in Phase 2
4. **Obsidian format:** Using `[[wiki-links]]` for markdown compat; confirm with user if special metadata needed

---

## References

- Andrej Karpathy's second brain methodology (articles/talks to be researched)
- sentence-transformers: https://www.sbert.net/
- vis.js: https://visjs.org/
- Obsidian wiki-link format: https://help.obsidian.md/Linking+notes+and+files/Internal+links
