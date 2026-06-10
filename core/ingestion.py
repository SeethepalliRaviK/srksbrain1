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
