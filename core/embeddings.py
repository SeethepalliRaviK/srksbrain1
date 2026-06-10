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
        print("OK Model loaded")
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
