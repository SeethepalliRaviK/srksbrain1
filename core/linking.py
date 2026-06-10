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
                # Avoid duplicate links (A->B and B->A are the same)
                if source_id < target_id:
                    links.append((source_id, target_id, similarity))

    return links
