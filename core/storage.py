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
