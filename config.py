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
