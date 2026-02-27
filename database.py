import chromadb
from chromadb.utils import embedding_functions

# Initialize local ChromaDB
chroma_client = chromadb.PersistentClient(path="./chroma_db")

# Use default embeddings to convert text to vectors
sentence_transformer_ef = embedding_functions.DefaultEmbeddingFunction()

# Create or get the collection
collection = chroma_client.get_or_create_collection(
    name="query_cache", 
    embedding_function=sentence_transformer_ef
)

def check_cache(query):
    # Check if DB is empty
    if collection.count() == 0:
        return None
    
    # Search for similar queries
    results = collection.query(
        query_texts=[query],
        n_results=1
    )
    
    # If a close match is found (distance < 0.3 means highly similar)
    if results['distances'][0] and results['distances'][0][0] < 0.3:
        return results['documents'][0][0]
    return None

def save_to_cache(query, response):
    # Use a unique ID based on the count
    doc_id = f"doc_{collection.count() + 1}"
    collection.add(
        documents=[response],
        metadatas=[{"query": query}],
        ids=[doc_id]
    )