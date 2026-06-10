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
