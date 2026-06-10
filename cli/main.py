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
        typer.echo(f"[ERROR] Directory not found: {directory}")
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
        typer.echo(f"  - {doc_data['filename']}")
        documents.append(doc_data)

    if not documents:
        typer.echo("[ERROR] No documents found to ingest")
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

    typer.echo(f"OK Saved {len(doc_ids)} documents\n")

    # Create links
    typer.echo("Computing document relationships...")
    all_documents = get_all_documents()
    links = create_links(all_documents)
    typer.echo(f"OK Found {len(links)} relationships\n")

    # Save links
    if links:
        typer.echo("Saving links to database...")
        save_links(links)
        typer.echo("OK Links saved\n")

    # Export to Obsidian
    typer.echo("Exporting to Obsidian format...")
    all_documents = get_all_documents()
    all_links = get_links()
    export_to_obsidian(all_documents, all_links)

    typer.echo(f"\nOK All done! Exported files to: {EXPORT_DIR}")

@app.command()
def export():
    """Export current knowledge graph to Obsidian format."""
    typer.echo("Exporting to Obsidian...")
    all_documents = get_all_documents()
    all_links = get_links()

    if not all_documents:
        typer.echo("[ERROR] No documents in database")
        raise typer.Exit(1)

    export_to_obsidian(all_documents, all_links)
    typer.echo(f"OK Export complete: {EXPORT_DIR}")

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
                typer.echo(f"  - {doc['filename']}")
    except Exception as e:
        typer.echo(f"Database not initialized yet: {e}")

if __name__ == "__main__":
    app()
