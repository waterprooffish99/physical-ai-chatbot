import os
from qdrant_client import QdrantClient
from qdrant_client.http import models
from sentence_transformers import SentenceTransformer
import fitz  # PyMuPDF

# CONFIG
PDF_PATH = "data/textbook.pdf" 
COLLECTION_NAME = "textbook_collection"
QDRANT_HOST = "localhost"
QDRANT_PORT = 6333

def ingest():
    print(f"--- Starting Ingestion for {PDF_PATH} ---")
    
    # 1. Check File
    if not os.path.exists(PDF_PATH):
        print(f"❌ ERROR: File '{PDF_PATH}' not found.")
        print("-> Please put your PDF in the 'backend/data' folder and rename it to 'textbook.pdf'")
        return

    # 2. Connect to Memory
    try:
        client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)
        client.get_collections() # Test connection
        print("✅ Connected to Qdrant Database")
    except Exception as e:
        print(f"❌ ERROR: Could not connect to Qdrant. Is Docker running? {e}")
        return

    # 3. Load Translator Model
    print("⏳ Loading AI Model (this takes a few seconds)...")
    encoder = SentenceTransformer('all-MiniLM-L6-v2')

    # 4. Read PDF
    print("📖 Reading PDF...")
    doc = fitz.open(PDF_PATH)
    points = []
    
    # 5. Reset Collection
    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
    )

    # 6. Process Pages
    for i, page in enumerate(doc):
        text = page.get_text()
        if len(text.strip()) < 50: continue # Skip empty pages
        
        # Turn text into numbers
        vector = encoder.encode(text).tolist()
        
        # Prepare for upload
        points.append(models.PointStruct(
            id=i,
            vector=vector,
            payload={"text": text, "page": i+1}
        ))
        print(f"   Processed Page {i+1}")

    # 7. Upload
    print(f"🚀 Uploading {len(points)} pages to memory...")
    client.upsert(collection_name=COLLECTION_NAME, points=points)
    print("✅ DONE! The brain is now full of knowledge.")

if __name__ == "__main__":
    ingest()
