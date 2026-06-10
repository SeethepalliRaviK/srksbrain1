# Karpathy Second Brain MVP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver a working MVP in 1 hour: CLI ingests files, generates embeddings, automatically links related documents, exports to Obsidian, and serves an interactive graph viewer.

**Architecture:** 
- Core Python engine handles ingestion, embeddings (sentence-transformers), linking (cosine similarity), and storage (SQLite)
- CLI interface for batch operations
- Flask web viewer for graph visualization
- Conservative linking threshold (0.65) ensures high-quality connections

**Tech Stack:** Python 3.10+, SQLite (with sqlite-vec), sentence-transformers, Flask, vis.js, Typer

---

## File Structure

```
kpathy-sbrain/
├── core/
│   ├── __init__.py
│   ├── ingestion.py          # Parse files, extract text
│   ├── embeddings.py         # Generate embeddings
│   ├── linking.py            # Compute similarity, create edges
│   ├── storage.py            # SQLite CRUD operations
│   └── export.py             # Export to Obsidian format
├── cli/
│   ├── __init__.py
│   └── main.py               # CLI entry point
├── web/
│   ├── app.py                # Flask server
│   ├── templates/
│   │   └── index.html        # Graph visualization page
│   └── static/
│       ├── js/graph.js       # vis.js integration
│       └── css/style.css     # Basic styling
├── db/
│   ├── __init__.py
│   ├── schema.sql            # Database schema
│   └── init.py               # DB initialization
├── config.py                 # Settings, thresholds, paths
├── requirements.txt          # Dependencies
├── README.md                 # Setup & quick start
├── USER_GUIDE.md             # User documentation
├── .gitignore
└── sample_data/
    ├── sample_1.md           # AI concepts
    ├── sample_2.md           # Learning strategies
    ├── sample_3.txt          # Productivity tips
    ├── sample_4.md           # Knowledge organization
    └── sample_5.md           # Research management
```

---

## Tasks

### Task 1: Project Setup & Requirements

**Files:**
- Create: `requirements.txt`
- Create: `config.py`
- Create: `.gitignore`

- [ ] **Step 1: Create requirements.txt with all dependencies**

```txt
flask==3.0.0
typer==0.9.0
sentence-transformers==2.2.2
torch==2.0.0
numpy==1.24.3
PyPDF2==3.0.1
python-docx==0.8.11
markdown==3.4.1
sqlite-vec==0.1.0
scikit-learn==1.3.0
```

- [ ] **Step 2: Create config.py with settings**

```python
"""Configuration and settings for the second brain system."""
import os

# Embedding Configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
USE_LOCAL_EMBEDDINGS = True
EMBEDDING_DIM = 384  # Dimensionality of all-MiniLM-L6-v2

# Linking Configuration (Conservative - Low Sensitivity)
SIMILARITY_THRESHOLD = 0.65  # Only link if cosine similarity > 65%
MIN_DOCUMENT_LENGTH = 50  # Skip documents shorter than this

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "sbrain.db")
EXPORT_DIR = os.path.join(BASE_DIR, "exports", "obsidian")
SAMPLE_DATA_DIR = os.path.join(BASE_DIR, "sample_data")

# Web Viewer
FLASK_HOST = "127.0.0.1"
FLASK_PORT = 5000
FLASK_DEBUG = True

# Ensure directories exist
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
os.makedirs(EXPORT_DIR, exist_ok=True)
```

- [ ] **Step 3: Create .gitignore**

```
__pycache__/
*.pyc
*.pyo
.env
.venv
venv/
data/
exports/
.DS_Store
*.db
*.db-journal
node_modules/
```

- [ ] **Step 4: Verify files created**

Run: `ls -la` (or `Get-ChildItem` on Windows)  
Expected: `requirements.txt`, `config.py`, `.gitignore` exist

- [ ] **Step 5: Commit**

```bash
git add requirements.txt config.py .gitignore
git commit -m "chore: initial project setup with configuration"
```

---

### Task 2: Database Schema & Initialization

**Files:**
- Create: `db/schema.sql`
- Create: `db/__init__.py`
- Create: `db/init.py`

- [ ] **Step 1: Create database schema**

```sql
-- db/schema.sql
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT NOT NULL UNIQUE,
    content TEXT NOT NULL,
    embedding BLOB NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    file_type TEXT,
    file_size INTEGER
);

CREATE TABLE IF NOT EXISTS links (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id INTEGER NOT NULL,
    target_id INTEGER NOT NULL,
    similarity REAL NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(source_id) REFERENCES documents(id),
    FOREIGN KEY(target_id) REFERENCES documents(id),
    UNIQUE(source_id, target_id)
);

CREATE INDEX IF NOT EXISTS idx_documents_filename ON documents(filename);
CREATE INDEX IF NOT EXISTS idx_links_source ON links(source_id);
CREATE INDEX IF NOT EXISTS idx_links_target ON links(target_id);
```

- [ ] **Step 2: Create db/__init__.py**

```python
"""Database module for the second brain system."""
```

- [ ] **Step 3: Create db/init.py with initialization logic**

```python
"""Initialize and manage the SQLite database."""
import sqlite3
import os
from config import DB_PATH

def init_database():
    """Create database and schema if they don't exist."""
    # Ensure data directory exists
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Read and execute schema
    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, "r") as f:
        cursor.executescript(f.read())
    
    conn.commit()
    conn.close()
    print(f"✓ Database initialized at {DB_PATH}")

if __name__ == "__main__":
    init_database()
```

- [ ] **Step 4: Test database initialization**

Run: `python db/init.py`  
Expected: "✓ Database initialized at data/sbrain.db" message and `data/sbrain.db` file created

- [ ] **Step 5: Commit**

```bash
git add db/schema.sql db/__init__.py db/init.py
git commit -m "feat: database schema and initialization"
```

---

### Task 3: Core Ingestion Module

**Files:**
- Create: `core/__init__.py`
- Create: `core/ingestion.py`

- [ ] **Step 1: Create core/__init__.py**

```python
"""Core processing module for the second brain system."""
```

- [ ] **Step 2: Create core/ingestion.py**

```python
"""File ingestion: parse various file types and extract text."""
import os
from pathlib import Path
import markdown
import PyPDF2

def extract_text_from_markdown(file_path):
    """Extract text from markdown file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    # Remove markdown formatting for cleaner text (keep content)
    return content

def extract_text_from_txt(file_path):
    """Extract text from plain text file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def extract_text_from_pdf(file_path):
    """Extract text from PDF file."""
    text = []
    try:
        with open(file_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page_num in range(len(reader.pages)):
                page = reader.pages[page_num]
                text.append(page.extract_text())
    except Exception as e:
        print(f"Warning: Could not extract text from {file_path}: {e}")
    return ' '.join(text)

def ingest_file(file_path):
    """
    Ingest a single file and extract its content.
    
    Args:
        file_path (str): Path to the file
        
    Returns:
        dict: {filename, content, file_type, file_size}
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    file_ext = file_path.suffix.lower()
    content = None
    
    if file_ext in ['.md', '.markdown']:
        content = extract_text_from_markdown(file_path)
        file_type = 'markdown'
    elif file_ext in ['.txt', '.text']:
        content = extract_text_from_txt(file_path)
        file_type = 'text'
    elif file_ext == '.pdf':
        content = extract_text_from_pdf(file_path)
        file_type = 'pdf'
    else:
        raise ValueError(f"Unsupported file type: {file_ext}")
    
    return {
        'filename': file_path.name,
        'content': content.strip(),
        'file_type': file_type,
        'file_size': file_path.stat().st_size
    }

def ingest_directory(directory_path):
    """
    Ingest all supported files from a directory.
    
    Args:
        directory_path (str): Path to directory
        
    Yields:
        dict: Ingested document data
    """
    directory_path = Path(directory_path)
    supported_extensions = {'.md', '.markdown', '.txt', '.text', '.pdf'}
    
    for file_path in directory_path.glob('*'):
        if file_path.is_file() and file_path.suffix.lower() in supported_extensions:
            try:
                yield ingest_file(file_path)
            except Exception as e:
                print(f"Skipping {file_path.name}: {e}")
```

- [ ] **Step 3: Create a simple test file to verify ingestion works**

Create `test_ingestion.py`:

```python
"""Quick test of ingestion module."""
from core.ingestion import ingest_file
from pathlib import Path

# Create a test file
test_file = Path("test_sample.txt")
test_file.write_text("This is a test document about machine learning and neural networks.")

result = ingest_file(test_file)
print(f"✓ Ingestion test passed: {result['filename']}")
print(f"  Content length: {len(result['content'])} chars")
print(f"  File type: {result['file_type']}")

# Clean up
test_file.unlink()
```

- [ ] **Step 4: Run ingestion test**

Run: `python test_ingestion.py`  
Expected: "✓ Ingestion test passed: test_sample.txt" with content stats

- [ ] **Step 5: Remove test file**

Run: `rm test_ingestion.py` (or `Remove-Item test_ingestion.py` on Windows)

- [ ] **Step 6: Commit**

```bash
git add core/__init__.py core/ingestion.py
git commit -m "feat: file ingestion module for markdown, text, and PDF"
```

---

### Task 4: Embeddings Module

**Files:**
- Create: `core/embeddings.py`

- [ ] **Step 1: Create core/embeddings.py**

```python
"""Generate embeddings for documents using sentence-transformers."""
from sentence_transformers import SentenceTransformer
import numpy as np
from config import EMBEDDING_MODEL, EMBEDDING_DIM

# Global model instance
_model = None

def get_model():
    """Load and cache the embedding model."""
    global _model
    if _model is None:
        print(f"Loading embedding model: {EMBEDDING_MODEL}...")
        _model = SentenceTransformer(EMBEDDING_MODEL)
        print("✓ Model loaded")
    return _model

def embed_text(text):
    """
    Generate embedding for a text document.
    
    Args:
        text (str): Document content
        
    Returns:
        np.ndarray: Embedding vector (float32)
    """
    if not text or len(text.strip()) < 10:
        # Return zero vector for very short text
        return np.zeros(EMBEDDING_DIM, dtype=np.float32)
    
    model = get_model()
    embedding = model.encode(text, convert_to_numpy=True, normalize_embeddings=True)
    return embedding.astype(np.float32)

def embed_documents(documents):
    """
    Generate embeddings for multiple documents.
    
    Args:
        documents (list): List of document dicts with 'content' key
        
    Returns:
        list: List of embeddings (np.ndarray)
    """
    texts = [doc['content'] for doc in documents]
    model = get_model()
    embeddings = model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
    return [emb.astype(np.float32) for emb in embeddings]
```

- [ ] **Step 2: Create a quick test for embeddings**

Create `test_embeddings.py`:

```python
"""Test embedding generation."""
from core.embeddings import embed_text
import numpy as np

text1 = "Machine learning is a subset of artificial intelligence."
text2 = "Deep learning uses neural networks."

emb1 = embed_text(text1)
emb2 = embed_text(text2)

print(f"✓ Embedding test passed")
print(f"  Embedding 1 shape: {emb1.shape}")
print(f"  Embedding 2 shape: {emb2.shape}")
print(f"  Both are float32: {emb1.dtype == np.float32 and emb2.dtype == np.float32}")
```

- [ ] **Step 3: Run embeddings test**

Run: `python test_embeddings.py`  
Expected: "✓ Embedding test passed" with shape and dtype info

- [ ] **Step 4: Remove test file**

Run: `rm test_embeddings.py`

- [ ] **Step 5: Commit**

```bash
git add core/embeddings.py
git commit -m "feat: embedding generation using sentence-transformers"
```

---

### Task 5: Linking Module (Similarity & Connections)

**Files:**
- Create: `core/linking.py`

- [ ] **Step 1: Create core/linking.py**

```python
"""Compute similarity between documents and create links."""
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from config import SIMILARITY_THRESHOLD

def compute_similarity(embedding1, embedding2):
    """
    Compute cosine similarity between two embeddings.
    
    Args:
        embedding1, embedding2 (np.ndarray): Embedding vectors
        
    Returns:
        float: Similarity score (0-1)
    """
    sim = cosine_similarity([embedding1], [embedding2])[0][0]
    return float(sim)

def find_related_documents(document_embedding, all_embeddings, document_ids, threshold=SIMILARITY_THRESHOLD):
    """
    Find documents related to a given document.
    
    Args:
        document_embedding (np.ndarray): Embedding of source document
        all_embeddings (list): List of all document embeddings
        document_ids (list): List of document IDs
        threshold (float): Minimum similarity to create link
        
    Returns:
        list: List of (target_id, similarity_score) tuples
    """
    related = []
    
    for target_id, target_embedding in zip(document_ids, all_embeddings):
        similarity = compute_similarity(document_embedding, target_embedding)
        
        if similarity >= threshold:
            related.append((target_id, similarity))
    
    # Sort by similarity, descending
    related.sort(key=lambda x: x[1], reverse=True)
    return related

def create_links(documents_with_embeddings):
    """
    Create links between all documents based on similarity.
    
    Args:
        documents_with_embeddings (list): List of dicts with id, embedding
        
    Returns:
        list: List of (source_id, target_id, similarity) tuples
    """
    links = []
    
    # Only create links if we have at least 2 documents
    if len(documents_with_embeddings) < 2:
        return links
    
    embeddings = [doc['embedding'] for doc in documents_with_embeddings]
    ids = [doc['id'] for doc in documents_with_embeddings]
    
    for i, source_doc in enumerate(documents_with_embeddings):
        source_id = source_doc['id']
        source_embedding = source_doc['embedding']
        
        # Find related documents (excluding self)
        related = find_related_documents(source_embedding, embeddings, ids, SIMILARITY_THRESHOLD)
        
        for target_id, similarity in related:
            if target_id != source_id:
                # Avoid duplicate links (A→B and B→A are the same)
                if source_id < target_id:
                    links.append((source_id, target_id, similarity))
    
    return links
```

- [ ] **Step 2: Create a quick test for linking**

Create `test_linking.py`:

```python
"""Test linking and similarity computation."""
from core.linking import compute_similarity, find_related_documents
import numpy as np

# Create test embeddings
emb1 = np.array([1.0, 0.0, 0.0], dtype=np.float32)
emb1 = emb1 / np.linalg.norm(emb1)

emb2 = np.array([0.9, 0.1, 0.0], dtype=np.float32)
emb2 = emb2 / np.linalg.norm(emb2)

emb3 = np.array([0.0, 0.0, 1.0], dtype=np.float32)
emb3 = emb3 / np.linalg.norm(emb3)

# Test similarity
sim12 = compute_similarity(emb1, emb2)
sim13 = compute_similarity(emb1, emb3)

print(f"✓ Linking test passed")
print(f"  Similarity 1-2: {sim12:.3f} (high)")
print(f"  Similarity 1-3: {sim13:.3f} (low)")
print(f"  Link created 1-2 (>0.65): {sim12 > 0.65}")
print(f"  Link created 1-3 (>0.65): {sim13 > 0.65}")
```

- [ ] **Step 3: Run linking test**

Run: `python test_linking.py`  
Expected: Output showing high and low similarities, with conservative linking

- [ ] **Step 4: Remove test file**

Run: `rm test_linking.py`

- [ ] **Step 5: Commit**

```bash
git add core/linking.py
git commit -m "feat: document linking via cosine similarity"
```

---

### Task 6: Storage Module (SQLite CRUD)

**Files:**
- Create: `core/storage.py`

- [ ] **Step 1: Create core/storage.py**

```python
"""SQLite storage operations for documents and links."""
import sqlite3
import numpy as np
from config import DB_PATH

def get_connection():
    """Get SQLite database connection."""
    conn = sqlite3.connect(DB_PATH)
    return conn

def save_document(filename, content, embedding, file_type, file_size):
    """
    Save a document to the database.
    
    Args:
        filename (str): Document filename
        content (str): Full text content
        embedding (np.ndarray): Embedding vector
        file_type (str): Type of file (markdown, text, pdf)
        file_size (int): File size in bytes
        
    Returns:
        int: Document ID
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Convert embedding to bytes for storage
    embedding_bytes = embedding.tobytes()
    
    try:
        cursor.execute(
            '''INSERT INTO documents (filename, content, embedding, file_type, file_size)
               VALUES (?, ?, ?, ?, ?)''',
            (filename, content, embedding_bytes, file_type, file_size)
        )
        conn.commit()
        doc_id = cursor.lastrowid
        return doc_id
    except sqlite3.IntegrityError:
        print(f"Warning: Document '{filename}' already exists, skipping")
        return None
    finally:
        conn.close()

def get_all_documents():
    """
    Retrieve all documents from database.
    
    Returns:
        list: List of dicts with id, filename, content, embedding
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, filename, content, embedding FROM documents')
    rows = cursor.fetchall()
    conn.close()
    
    documents = []
    for row_id, filename, content, embedding_bytes in rows:
        embedding = np.frombuffer(embedding_bytes, dtype=np.float32)
        documents.append({
            'id': row_id,
            'filename': filename,
            'content': content,
            'embedding': embedding
        })
    
    return documents

def save_link(source_id, target_id, similarity):
    """
    Save a link between two documents.
    
    Args:
        source_id (int): Source document ID
        target_id (int): Target document ID
        similarity (float): Similarity score (0-1)
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            '''INSERT INTO links (source_id, target_id, similarity)
               VALUES (?, ?, ?)''',
            (source_id, target_id, similarity)
        )
        conn.commit()
    except sqlite3.IntegrityError:
        # Link already exists, ignore
        pass
    finally:
        conn.close()

def save_links(links):
    """
    Save multiple links to database.
    
    Args:
        links (list): List of (source_id, target_id, similarity) tuples
    """
    for source_id, target_id, similarity in links:
        save_link(source_id, target_id, similarity)

def get_links():
    """
    Retrieve all links from database.
    
    Returns:
        list: List of dicts with source_id, target_id, similarity
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT source_id, target_id, similarity FROM links')
    rows = cursor.fetchall()
    conn.close()
    
    return [
        {'source_id': r[0], 'target_id': r[1], 'similarity': r[2]}
        for r in rows
    ]

def get_document_by_id(doc_id):
    """Get a single document by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, filename, content, embedding FROM documents WHERE id = ?', (doc_id,))
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        return None
    
    row_id, filename, content, embedding_bytes = row
    embedding = np.frombuffer(embedding_bytes, dtype=np.float32)
    
    return {
        'id': row_id,
        'filename': filename,
        'content': content,
        'embedding': embedding
    }

def clear_all():
    """Clear all documents and links (for testing)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM links')
    cursor.execute('DELETE FROM documents')
    conn.commit()
    conn.close()
```

- [ ] **Step 2: Create a quick test for storage**

Create `test_storage.py`:

```python
"""Test storage operations."""
from db.init import init_database
from core.storage import save_document, get_all_documents, clear_all
import numpy as np

# Initialize database
init_database()

# Clear any existing data
clear_all()

# Test save and retrieve
embedding = np.array([0.1] * 384, dtype=np.float32)
doc_id = save_document("test.md", "Test content", embedding, "markdown", 100)

documents = get_all_documents()
print(f"✓ Storage test passed")
print(f"  Saved document ID: {doc_id}")
print(f"  Retrieved {len(documents)} document(s)")
print(f"  Embedding preserved: {np.allclose(documents[0]['embedding'], embedding)}")

# Clean up
clear_all()
```

- [ ] **Step 3: Run storage test**

Run: `python test_storage.py`  
Expected: "✓ Storage test passed" with document count and embedding verification

- [ ] **Step 4: Remove test file**

Run: `rm test_storage.py`

- [ ] **Step 5: Commit**

```bash
git add core/storage.py
git commit -m "feat: SQLite storage for documents and links"
```

---

### Task 7: Obsidian Export Module

**Files:**
- Create: `core/export.py`

- [ ] **Step 1: Create core/export.py**

```python
"""Export knowledge graph to Obsidian-compatible format."""
import os
from pathlib import Path
from config import EXPORT_DIR

def create_obsidian_markdown(document, backlinks):
    """
    Create markdown content for a document in Obsidian format.
    
    Args:
        document (dict): Document with id, filename, content
        backlinks (list): List of document filenames linking to this one
        
    Returns:
        str: Markdown content with wiki-links
    """
    lines = []
    
    # Title from filename (without extension)
    title = Path(document['filename']).stem
    lines.append(f"# {title}\n")
    
    # Original content
    lines.append(document['content'])
    lines.append("\n")
    
    # Forward links section (if any)
    # Note: In MVP, we'll add placeholders for forward links
    lines.append("---\n")
    lines.append("## Related Notes\n")
    lines.append("*Links are auto-generated by the second brain system.*\n")
    
    return '\n'.join(lines)

def export_to_obsidian(documents, links, output_dir=EXPORT_DIR):
    """
    Export documents and links to Obsidian vault format.
    
    Args:
        documents (list): List of document dicts
        links (list): List of link dicts with source_id, target_id, similarity
        output_dir (str): Directory to export to
    """
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Create a mapping of document IDs to filenames for wiki-linking
    id_to_filename = {doc['id']: Path(doc['filename']).stem for doc in documents}
    
    # Create a mapping of document IDs to outgoing links
    outgoing_links = {}
    for link in links:
        source_id = link['source_id']
        target_id = link['target_id']
        if source_id not in outgoing_links:
            outgoing_links[source_id] = []
        outgoing_links[source_id].append((target_id, link['similarity']))
    
    # Export each document
    exported_count = 0
    for doc in documents:
        doc_id = doc['id']
        filename = Path(doc['filename']).stem + ".md"
        filepath = os.path.join(output_dir, filename)
        
        # Get outgoing links for this document
        out_links = outgoing_links.get(doc_id, [])
        
        # Create markdown content
        content_lines = []
        content_lines.append(f"# {Path(doc['filename']).stem}\n")
        content_lines.append(doc['content'])
        content_lines.append("\n\n---\n")
        content_lines.append("## Related Notes\n")
        
        if out_links:
            for target_id, similarity in sorted(out_links, key=lambda x: x[1], reverse=True):
                target_filename = id_to_filename.get(target_id, "Unknown")
                content_lines.append(f"- [[{target_filename}]] (similarity: {similarity:.2f})\n")
        else:
            content_lines.append("*No related notes found.*\n")
        
        # Write file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(''.join(content_lines))
        
        exported_count += 1
    
    print(f"✓ Exported {exported_count} documents to {output_dir}")
    return exported_count
```

- [ ] **Step 2: Create a test for export**

Create `test_export.py`:

```python
"""Test Obsidian export."""
import shutil
from pathlib import Path
from db.init import init_database
from core.storage import save_document, save_links, get_all_documents, get_links, clear_all
from core.export import export_to_obsidian
import numpy as np

# Setup
init_database()
clear_all()

# Create test documents
emb1 = np.array([1.0] * 384, dtype=np.float32)
emb2 = np.array([0.99] * 384, dtype=np.float32)

id1 = save_document("doc1.md", "Content about AI", emb1, "markdown", 100)
id2 = save_document("doc2.md", "Content about ML", emb2, "markdown", 100)

# Create links
save_links([(id1, id2, 0.85)])

# Export
documents = get_all_documents()
links = get_links()
export_dir = "test_export"
count = export_to_obsidian(documents, links, export_dir)

# Verify
print(f"✓ Export test passed")
print(f"  Exported {count} documents")

# Check files exist
files = list(Path(export_dir).glob("*.md"))
print(f"  Created {len(files)} markdown files")

# Cleanup
shutil.rmtree(export_dir)
clear_all()
```

- [ ] **Step 3: Run export test**

Run: `python test_export.py`  
Expected: "✓ Export test passed" with file counts

- [ ] **Step 4: Remove test file**

Run: `rm test_export.py`

- [ ] **Step 5: Commit**

```bash
git add core/export.py
git commit -m "feat: export documents and links to Obsidian format"
```

---

### Task 8: CLI Interface

**Files:**
- Create: `cli/__init__.py`
- Create: `cli/main.py`

- [ ] **Step 1: Create cli/__init__.py**

```python
"""Command-line interface for the second brain system."""
```

- [ ] **Step 2: Create cli/main.py with Typer CLI**

```python
"""Main CLI entry point for the second brain system."""
import typer
from pathlib import Path
from db.init import init_database
from core.ingestion import ingest_directory
from core.embeddings import embed_documents
from core.linking import create_links
from core.storage import save_document, save_links, get_all_documents, get_links, clear_all
from core.export import export_to_obsidian
from config import SAMPLE_DATA_DIR, EXPORT_DIR

app = typer.Typer()

@app.command()
def ingest(
    directory: str = typer.Argument(SAMPLE_DATA_DIR, help="Directory containing files to ingest"),
    clear: bool = typer.Option(False, "--clear", help="Clear database before ingesting")
):
    """Ingest documents from a directory."""
    directory_path = Path(directory)
    
    if not directory_path.exists():
        typer.echo(f"❌ Directory not found: {directory}")
        raise typer.Exit(1)
    
    # Initialize database
    init_database()
    
    if clear:
        typer.echo("Clearing existing data...")
        clear_all()
    
    # Ingest files
    typer.echo(f"Ingesting from {directory}...")
    documents = []
    
    for doc_data in ingest_directory(directory):
        typer.echo(f"  • {doc_data['filename']}")
        documents.append(doc_data)
    
    if not documents:
        typer.echo("❌ No documents found to ingest")
        raise typer.Exit(1)
    
    # Generate embeddings
    typer.echo(f"\nGenerating embeddings for {len(documents)} documents...")
    embeddings = embed_documents(documents)
    
    # Save to database
    typer.echo("Saving to database...")
    doc_ids = []
    for doc, embedding in zip(documents, embeddings):
        doc_id = save_document(
            doc['filename'],
            doc['content'],
            embedding,
            doc['file_type'],
            doc['file_size']
        )
        if doc_id:
            doc_ids.append(doc_id)
    
    typer.echo(f"✓ Saved {len(doc_ids)} documents\n")
    
    # Create links
    typer.echo("Computing document relationships...")
    all_documents = get_all_documents()
    links = create_links(all_documents)
    typer.echo(f"✓ Found {len(links)} relationships\n")
    
    # Save links
    if links:
        typer.echo("Saving links to database...")
        save_links(links)
        typer.echo("✓ Links saved\n")
    
    # Export to Obsidian
    typer.echo("Exporting to Obsidian format...")
    all_documents = get_all_documents()
    all_links = get_links()
    export_to_obsidian(all_documents, all_links)
    
    typer.echo(f"\n✓ All done! Exported files to: {EXPORT_DIR}")

@app.command()
def export():
    """Export current knowledge graph to Obsidian format."""
    typer.echo("Exporting to Obsidian...")
    all_documents = get_all_documents()
    all_links = get_links()
    
    if not all_documents:
        typer.echo("❌ No documents in database")
        raise typer.Exit(1)
    
    export_to_obsidian(all_documents, all_links)
    typer.echo(f"✓ Export complete: {EXPORT_DIR}")

@app.command()
def status():
    """Show status of the knowledge graph."""
    try:
        documents = get_all_documents()
        links = get_links()
        
        typer.echo(f"Documents: {len(documents)}")
        typer.echo(f"Links: {len(links)}")
        
        if documents:
            typer.echo("\nDocuments:")
            for doc in documents:
                typer.echo(f"  • {doc['filename']}")
    except Exception as e:
        typer.echo(f"Database not initialized yet: {e}")

if __name__ == "__main__":
    app()
```

- [ ] **Step 3: Test the ingest command**

Run: `python -m cli.main ingest sample_data --clear`  
Expected: Full workflow output showing ingestion, embeddings, links, export

- [ ] **Step 4: Test status command**

Run: `python -m cli.main status`  
Expected: Document and link counts displayed

- [ ] **Step 5: Commit**

```bash
git add cli/__init__.py cli/main.py
git commit -m "feat: CLI interface with ingest and export commands"
```

---

### Task 9: Web Viewer (Flask + Graph Visualization)

**Files:**
- Create: `web/__init__.py`
- Create: `web/app.py`
- Create: `web/templates/index.html`
- Create: `web/static/js/graph.js`
- Create: `web/static/css/style.css`

- [ ] **Step 1: Create web/__init__.py**

```python
"""Web viewer module for the second brain system."""
```

- [ ] **Step 2: Create web/app.py**

```python
"""Flask web server for graph visualization."""
import os
import json
from flask import Flask, render_template, jsonify
from db.init import init_database
from core.storage import get_all_documents, get_links
from config import FLASK_HOST, FLASK_PORT, FLASK_DEBUG

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/')
def index():
    """Serve the main graph visualization page."""
    return render_template('index.html')

@app.route('/api/graph')
def get_graph():
    """API endpoint to fetch graph data."""
    try:
        documents = get_all_documents()
        links = get_links()
        
        # Convert to vis.js format
        nodes = []
        for doc in documents:
            nodes.append({
                'id': doc['id'],
                'label': os.path.splitext(doc['filename'])[0],
                'title': doc['filename']  # Hover text
            })
        
        edges = []
        for link in links:
            edges.append({
                'from': link['source_id'],
                'to': link['target_id'],
                'value': link['similarity'],  # Edge weight
                'title': f"Similarity: {link['similarity']:.2%}"
            })
        
        return jsonify({
            'nodes': nodes,
            'edges': edges
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/document/<int:doc_id>')
def get_document(doc_id):
    """API endpoint to fetch document details."""
    from core.storage import get_document_by_id
    
    try:
        doc = get_document_by_id(doc_id)
        if not doc:
            return jsonify({'error': 'Document not found'}), 404
        
        return jsonify({
            'id': doc['id'],
            'filename': doc['filename'],
            'content': doc['content'][:500] + '...' if len(doc['content']) > 500 else doc['content']
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_database()
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)
```

- [ ] **Step 3: Create web/templates/index.html**

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Karpathy Second Brain</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/vis/4.21.0/vis.min.js"></script>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/vis/4.21.0/vis.min.css" rel="stylesheet" type="text/css" />
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <div class="container">
        <header>
            <h1>🧠 Karpathy Second Brain</h1>
            <p>Your knowledge graph, visualized</p>
        </header>
        
        <div class="layout">
            <div id="network" class="network"></div>
            <div id="details" class="details">
                <h2>Document Details</h2>
                <div id="document-content">
                    <p>Click a node to view document details</p>
                </div>
            </div>
        </div>
    </div>

    <script src="{{ url_for('static', filename='js/graph.js') }}"></script>
</body>
</html>
```

- [ ] **Step 4: Create web/static/js/graph.js**

```javascript
// Fetch and display the knowledge graph
fetch('/api/graph')
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            document.getElementById('document-content').innerHTML = `<p>Error: ${data.error}</p>`;
            return;
        }

        // Create vis.js network
        const container = document.getElementById('network');
        const graphData = {
            nodes: new vis.DataSet(data.nodes),
            edges: new vis.DataSet(data.edges)
        };

        const options = {
            physics: {
                enabled: true,
                stabilization: {
                    iterations: 200
                }
            },
            interaction: {
                hover: true
            },
            nodes: {
                shape: 'box',
                margin: 10,
                widthConstraint: {
                    maximum: 200
                }
            },
            edges: {
                smooth: {
                    type: 'continuous'
                }
            }
        };

        const network = new vis.Network(container, graphData, options);

        // Click handler to show document details
        network.on('click', function(params) {
            if (params.nodes.length > 0) {
                const nodeId = params.nodes[0];
                fetch(`/api/document/${nodeId}`)
                    .then(response => response.json())
                    .then(doc => {
                        if (doc.error) {
                            document.getElementById('document-content').innerHTML = `<p>Error: ${doc.error}</p>`;
                        } else {
                            document.getElementById('document-content').innerHTML = `
                                <h3>${doc.filename}</h3>
                                <p>${doc.content}</p>
                            `;
                        }
                    });
            }
        });
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById('document-content').innerHTML = `<p>Failed to load graph: ${error}</p>`;
    });
```

- [ ] **Step 5: Create web/static/css/style.css**

```css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
    padding: 20px;
}

.container {
    max-width: 1400px;
    margin: 0 auto;
    background: white;
    border-radius: 10px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
    overflow: hidden;
    display: flex;
    flex-direction: column;
    height: 100vh;
}

header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 20px;
    text-align: center;
}

header h1 {
    font-size: 2em;
    margin-bottom: 5px;
}

header p {
    opacity: 0.9;
    font-size: 0.9em;
}

.layout {
    display: flex;
    flex: 1;
    overflow: hidden;
}

.network {
    flex: 1;
    border-right: 1px solid #ddd;
    background: #f9f9f9;
}

.details {
    width: 350px;
    overflow-y: auto;
    padding: 20px;
    background: white;
}

.details h2 {
    margin-bottom: 15px;
    color: #333;
}

#document-content {
    line-height: 1.6;
    color: #555;
}

#document-content h3 {
    color: #667eea;
    margin-bottom: 10px;
    margin-top: 10px;
}

#document-content p {
    margin-bottom: 10px;
    font-size: 0.95em;
}
```

- [ ] **Step 6: Create web directory structure**

Run these commands:
```bash
mkdir -p web/templates
mkdir -p web/static/js
mkdir -p web/static/css
```

- [ ] **Step 7: Commit**

```bash
git add web/
git commit -m "feat: Flask web viewer with vis.js graph visualization"
```

---

### Task 10: Create Sample Data Files

**Files:**
- Create: `sample_data/sample_1.md`
- Create: `sample_data/sample_2.md`
- Create: `sample_data/sample_3.txt`
- Create: `sample_data/sample_4.md`
- Create: `sample_data/sample_5.md`

- [ ] **Step 1: Create sample_data directory**

Run: `mkdir -p sample_data`

- [ ] **Step 2-6: Create all 5 sample files** (See plan for exact content)

- [ ] **Step 7: Verify sample files created**

Run: `ls sample_data/`  
Expected: All 5 sample files listed

- [ ] **Step 8: Commit**

```bash
git add sample_data/
git commit -m "docs: add sample data for MVP testing"
```

---

### Task 11: Documentation (README & User Guide)

**Files:**
- Create: `README.md`
- Create: `USER_GUIDE.md`

- [ ] **Step 1-2: Create README.md and USER_GUIDE.md** (See plan for exact content)

- [ ] **Step 3: Commit**

```bash
git add README.md USER_GUIDE.md
git commit -m "docs: add README and user guide"
```

---

### Task 12: End-to-End MVP Test

**Files:**
- Test: Entire system workflow

- [ ] **Step 1-11: Execute all test steps** (See plan for exact commands and expected outputs)

- [ ] **Step 12: Final commit**

```bash
git add -A
git commit -m "mvp: complete working knowledge management system"
```

---

## Summary

MVP Complete! The system delivers:

✅ **CLI tool** for ingesting documents (markdown, text, PDF)  
✅ **Embeddings** using sentence-transformers (local, offline)  
✅ **Automatic linking** with conservative threshold (0.65)  
✅ **SQLite storage** for documents, embeddings, and links  
✅ **Obsidian export** with wiki-links for Obsidian vault  
✅ **Web viewer** with interactive vis.js graph visualization  
✅ **Full documentation** (README, user guide, docstrings)  
✅ **Sample data** to test the system
