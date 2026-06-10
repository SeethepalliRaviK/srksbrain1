# Karpathy Second Brain MVP

A knowledge management system that ingests documents, generates embeddings, automatically links related content, and provides interactive visualization.

## Features

- **File Ingestion**: Support for Markdown, Text, and PDF files
- **Embeddings**: Local sentence-transformers for semantic understanding
- **Automatic Linking**: Conservative cosine similarity (0.65 threshold) ensures quality connections
- **SQLite Storage**: Efficient document and link management
- **Obsidian Export**: Wiki-style markdown with bidirectional links
- **Web Viewer**: Interactive graph visualization with vis.js

## Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Basic Usage

Ingest documents from a directory:

```bash
python -m cli.main ingest sample_data --clear
```

View the knowledge graph:

```bash
python web/app.py
```

Then open http://127.0.0.1:5000 in your browser.

Check status:

```bash
python -m cli.main status
```

## Architecture

```
kpathy-sbrain/
├── core/                 # Processing engine
│   ├── ingestion.py      # File parsing
│   ├── embeddings.py     # Semantic embeddings
│   ├── linking.py        # Similarity & connections
│   ├── storage.py        # SQLite CRUD
│   └── export.py         # Obsidian format
├── cli/                  # Command-line interface
│   └── main.py           # Typer CLI
├── web/                  # Web visualization
│   ├── app.py            # Flask server
│   ├── templates/        # HTML templates
│   └── static/           # JS & CSS
├── db/                   # Database management
│   ├── schema.sql        # Table definitions
│   └── init.py           # Setup
├── config.py             # Settings
├── requirements.txt      # Dependencies
└── sample_data/          # Example documents
```

## Configuration

Edit `config.py` to customize:

- Embedding model: `EMBEDDING_MODEL`
- Similarity threshold: `SIMILARITY_THRESHOLD` (0-1)
- Paths: `DB_PATH`, `EXPORT_DIR`
- Web viewer: `FLASK_HOST`, `FLASK_PORT`

## Workflow

1. **Ingest**: Parse files from directory
2. **Embed**: Generate semantic vectors
3. **Link**: Find related documents (>65% similarity)
4. **Store**: Save to SQLite
5. **Export**: Write Obsidian-compatible markdown
6. **Visualize**: View interactive graph in web UI

## API Endpoints

- `GET /` - Main visualization page
- `GET /api/graph` - Graph data (nodes/edges)
- `GET /api/document/<id>` - Document details

## Next Steps

- Extended file format support (DOCX, images, audio)
- Advanced search and filtering
- Batch processing improvements
- Cloud storage integration
