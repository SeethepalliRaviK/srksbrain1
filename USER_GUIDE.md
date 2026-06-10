# User Guide - Karpathy Second Brain

## Overview

The Karpathy Second Brain is a personal knowledge management system designed to help you organize, connect, and explore your ideas.

## Getting Started

### Prerequisites

- Python 3.10+
- pip (Python package manager)

### Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Using the System

### Command-Line Interface (CLI)

#### Ingest Documents

Add documents from a directory:

```bash
python -m cli.main ingest <directory> [--clear]
```

Options:
- `<directory>`: Path to folder with documents (default: `sample_data/`)
- `--clear`: Clear existing data before ingesting (optional)

Example:
```bash
python -m cli.main ingest ./my_documents --clear
```

#### Check Status

View your current knowledge graph:

```bash
python -m cli.main status
```

This shows:
- Total number of documents
- Total number of connections
- List of ingested files

#### Export to Obsidian

Generate Obsidian-compatible notes:

```bash
python -m cli.main export
```

Files are saved to `exports/obsidian/` directory.

### Web Viewer

Launch the interactive graph viewer:

```bash
python web/app.py
```

Then open http://127.0.0.1:5000 in your web browser.

#### Features

- **Graph Visualization**: See all documents as nodes
- **Connections**: Lines show semantic relationships
- **Details Panel**: Click nodes to see document content
- **Hover Info**: Hover over connections to see similarity scores

## Document Formats

Supported file types:
- **Markdown** (.md, .markdown)
- **Plain Text** (.txt, .text)
- **PDF** (.pdf)

## Understanding Connections

Documents are connected based on semantic similarity using embeddings. The system uses a conservative 65% similarity threshold to ensure high-quality connections.

- Higher similarity scores indicate stronger topical relationships
- Each document can have multiple connections
- Connections are bidirectional

## Organizing Your Knowledge

### Tips

1. **Write clear titles**: Filenames become note titles
2. **Use meaningful content**: More context helps create better connections
3. **Atomic notes**: Keep each document focused on one topic
4. **Link explicitly**: Mention related concepts in your writing
5. **Review regularly**: Check the graph to discover unexpected connections

### File Structure Example

```
my_knowledge/
├── machine_learning_basics.md
├── neural_networks.md
├── deep_learning_overview.md
└── ai_ethics.md
```

## Accessing Exported Files

Exported files are saved in `exports/obsidian/` as Markdown files:
- Each document becomes a `.md` file
- Related notes are listed at the bottom
- Similarity scores indicate connection strength

Open exported files in Obsidian for enhanced features:
- Bidirectional link navigation
- Graph view
- Backlink panel

## Configuration

Edit `config.py` to customize behavior:

```python
# Embedding model (sentence-transformers)
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Connection threshold (0-1, higher = stricter)
SIMILARITY_THRESHOLD = 0.65

# Minimum document length to process
MIN_DOCUMENT_LENGTH = 50

# Paths
DB_PATH = "data/sbrain.db"
EXPORT_DIR = "exports/obsidian"
SAMPLE_DATA_DIR = "sample_data"
```

## Troubleshooting

### Issue: "No documents found"

**Solution**: Ensure your directory contains supported file types (.md, .txt, .pdf)

### Issue: "Database not initialized"

**Solution**: Run CLI commands from project root directory

### Issue: Web viewer shows no nodes

**Solution**: Run `python -m cli.main ingest sample_data --clear` first

### Issue: Embedding generation is slow

**Solution**: First run downloads the model (~100MB). Subsequent runs are faster.

## Performance

- **First run**: ~30 seconds (downloads embedding model)
- **Ingestion**: ~1 second per document
- **Embedding**: ~0.5 seconds per document
- **Linking**: ~0.1 seconds for 10 documents

Times vary based on document length and hardware.

## Advanced Features

### Database Management

SQLite database location: `data/sbrain.db`

Query documents directly using SQLite:
```sql
SELECT filename, similarity FROM documents;
SELECT source_id, target_id, similarity FROM links;
```

### Custom Similarity Threshold

Adjust `SIMILARITY_THRESHOLD` in `config.py`:
- 0.50: More connections, lower quality
- 0.65: Conservative (default)
- 0.80: Strict, only closest matches

### Web Server Configuration

Edit FLASK settings in `config.py`:
```python
FLASK_HOST = "0.0.0.0"  # Allow external access
FLASK_PORT = 8080        # Custom port
FLASK_DEBUG = False      # Production mode
```

## Best Practices

1. **Regular ingestion**: Add new documents periodically
2. **Clear when needed**: Use `--clear` when restructuring knowledge
3. **Review exports**: Check Obsidian output for unexpected connections
4. **Backup database**: Periodic backups of `data/sbrain.db`
5. **Monitor storage**: Large PDFs consume significant space

## Support

For issues or suggestions:
- Check existing documents for similar solutions
- Review configuration settings
- Inspect error messages in terminal output

## Future Enhancements

- Advanced search filters
- Semantic similarity graphs
- Bulk document operations
- Integration with cloud storage
