"""Vector database setup for RAG with Chroma."""
import logging
from typing import Optional
import chromadb
from chromadb.config import Settings as ChromaSettings
from app.config import settings

logger = logging.getLogger(__name__)

# Global vector store instance
vector_store: Optional[chromadb.Client] = None
collection: Optional[chromadb.Collection] = None


async def initialize_vector_db():
    """Initialize Chroma vector database."""
    global vector_store, collection
    try:
        # Create persistent client
        chroma_settings = ChromaSettings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=settings.VECTOR_DB_PATH,
            anonymized_telemetry=False,
        )
        
        vector_store = chromadb.Client(chroma_settings)
        
        # Get or create collection for yoga knowledge
        collection = vector_store.get_or_create_collection(
            name="yoga_knowledge",
            metadata={"hnsw:space": "cosine"}
        )
        
        logger.info("Vector database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize vector database: {e}")
        raise


def get_vector_store() -> chromadb.Client:
    """Get vector store instance."""
    if vector_store is None:
        raise RuntimeError("Vector store not initialized. Call initialize_vector_db first.")
    return vector_store


def get_collection() -> chromadb.Collection:
    """Get vector collection instance."""
    if collection is None:
        raise RuntimeError("Collection not initialized. Call initialize_vector_db first.")
    return collection


async def add_documents_to_vector_db(documents: list[dict]):
    """Add documents to vector database."""
    try:
        collection.add(
            documents=[doc["content"] for doc in documents],
            metadatas=[{"source": doc.get("source", "unknown")} for doc in documents],
            ids=[doc.get("id", f"doc_{i}") for i, doc in enumerate(documents)]
        )
        logger.info(f"Added {len(documents)} documents to vector database")
    except Exception as e:
        logger.error(f"Failed to add documents to vector database: {e}")
        raise
