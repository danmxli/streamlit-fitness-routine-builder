import json
import os
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

def embed_exercises():
    """
    Reads exercise texts from a JSON file, generates embeddings using `Open`AI,
    and stores them in a Chroma vector store.
    """
    if "OPENAI_API_KEY" not in os.environ:
        print("Error: OPENAI_API_KEY environment variable not set.")
        return

    try:
        with open('exercise_texts.json', 'r') as f:
            exercise_texts = json.load(f)
    except FileNotFoundError:
        print("Error: exercise_texts.json not found. Run the text construction script first.")
        return

    if not exercise_texts:
        print("No exercise texts found to embed.")
        return

    print(f"Found {len(exercise_texts)} exercise texts to embed.")

    # init embedding model
    embedding_model = OpenAIEmbeddings(model="text-embedding-ada-002")

    # create and persist the vector store
    print("Creating and persisting vector store... This may take a while.")
    vectordb = Chroma.from_texts(
        texts=exercise_texts,
        embedding=embedding_model,
        collection_name="fitness_exercises",
        persist_directory="./chroma_db"
    )
    vectordb.persist()

    print("Successfully created and persisted the vector store in './chroma_db'.")

if __name__ == "__main__":
    embed_exercises()
