import os
from typing import List
from openai import OpenAI

# Assuming OPENAI_API_KEY is in the environment
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", ""))

def generate_embeddings(texts: List[str], model: str = "text-embedding-3-small") -> List[List[float]]:
    """
    Generates embeddings for a list of texts using OpenAI's API.
    Handles basic batching. OpenAI's API handles up to 2048 texts per batch generally,
    but it's good to chunk if we have many.
    """
    if not texts:
        return []
        
    embeddings = []
    batch_size = 500
    
    for i in range(0, len(texts), batch_size):
        batch_texts = texts[i:i+batch_size]
        try:
            response = client.embeddings.create(
                input=batch_texts,
                model=model
            )
            # Response contains a list of embedding objects in order
            batch_embeddings = [data.embedding for data in response.data]
            embeddings.extend(batch_embeddings)
        except Exception as e:
            print(f"Error generating embeddings: {e}")
            # If a batch fails, we append None or empty lists to maintain index parity,
            # but ideally we should retry. For now, raise.
            raise e
            
    return embeddings

def generate_embedding(text: str, model: str = "text-embedding-3-small") -> List[float]:
    """
    Generate embedding for a single text.
    """
    return generate_embeddings([text], model=model)[0]
