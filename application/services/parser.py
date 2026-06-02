import os
import fitz  # PyMuPDF
from typing import List, Dict, Any
from langchain_text_splitters import RecursiveCharacterTextSplitter

def parse_pdf(file_path: str) -> List[Dict[str, Any]]:
    """
    Parses a PDF file and returns a list of dictionaries containing text and metadata per page.
    """
    pages_data = []
    try:
        doc = fitz.open(file_path)
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text("text")
            if text.strip():
                pages_data.append({
                    "text": text,
                    "page_number": page_num + 1,
                    "line_numbers": None  # Hard to track precisely with fitz get_text, but page is good
                })
        doc.close()
    except Exception as e:
        print(f"Error parsing PDF {file_path}: {e}")
    return pages_data

def parse_text_file(file_path: str) -> List[Dict[str, Any]]:
    """
    Parses a plain text or code file. Returns a single item with all text, 
    but we could enhance this to track line numbers per chunk later.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        return [{"text": text, "page_number": None, "line_numbers": None}]
    except Exception as e:
        print(f"Error parsing text file {file_path}: {e}")
        return []

def chunk_document(pages_data: List[Dict[str, Any]], chunk_size: int = 1000, chunk_overlap: int = 200) -> List[Dict[str, Any]]:
    """
    Takes parsed pages/text blocks and chunks them using RecursiveCharacterTextSplitter.
    Preserves page_number metadata.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []
    chunk_index = 0

    for item in pages_data:
        text = item["text"]
        if not text.strip():
            continue
            
        splits = splitter.split_text(text)
        for split_text in splits:
            chunks.append({
                "chunk_index": chunk_index,
                "text_content": split_text,
                "page_number": item.get("page_number"),
                "line_numbers": item.get("line_numbers")
            })
            chunk_index += 1

    return chunks

def process_file_into_chunks(file_path: str) -> List[Dict[str, Any]]:
    """
    Orchestrates parsing and chunking based on file extension.
    """
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == ".pdf":
        parsed_data = parse_pdf(file_path)
    else:
        # Fallback to plain text for .txt, .md, .py, .js, etc.
        parsed_data = parse_text_file(file_path)
        
    chunks = chunk_document(parsed_data)
    return chunks
