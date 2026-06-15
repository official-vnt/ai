from app.core.database import chroma_client

class MemoryManager:
    """
    Manages Long-Term Semantic Memory (ChromaDB) and Short-Term Context.
    """
    def __init__(self):
        # Create or get the collection for long term semantic memory
        self.collection = chroma_client.get_or_create_collection(name="alex_long_term_memory")

    async def save_fact(self, user_id: str, fact_text: str):
        """
        Saves a fact into ChromaDB for semantic search later.
        """
        doc_id = f"{user_id}_{hash(fact_text)}"
        self.collection.add(
            documents=[fact_text],
            metadatas=[{"user_id": user_id, "type": "fact"}],
            ids=[doc_id]
        )
        print(f"Fact saved: {fact_text}")

    async def recall_context(self, user_id: str, query: str, n_results: int = 3) -> list[str]:
        """
        Searches ChromaDB for relevant past facts.
        """
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results,
            where={"user_id": user_id}
        )
        if results['documents']:
            return results['documents'][0]
        return []

memory_manager = MemoryManager()
