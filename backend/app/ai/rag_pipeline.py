"""RAG (Retrieval-Augmented Generation) pipeline for yoga knowledge."""
import logging
from typing import Optional, List
from app.database.vector_db import get_collection

logger = logging.getLogger(__name__)


class YogaRAGPipeline:
    """Retrieval-Augmented Generation pipeline for yoga knowledge."""

    def __init__(self):
        """Initialize RAG pipeline."""
        self.collection = get_collection()

    async def search_knowledge_base(
        self,
        query: str,
        top_k: int = 5,
        filters: Optional[dict] = None,
    ) -> List[dict]:
        """
        Search the yoga knowledge base.
        
        Args:
            query: Search query
            top_k: Number of results to return
            filters: Optional filters (e.g., difficulty level, pose name)
            
        Returns:
            List of similar documents from knowledge base
        """
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=top_k,
                where=filters if filters else {},
            )

            if not results or not results["documents"]:
                logger.warning(f"No results found for query: {query}")
                return []

            # Format results
            formatted_results = []
            for i, doc in enumerate(results["documents"][0]):
                formatted_results.append({
                    "content": doc,
                    "metadata": results["metadatas"][0][i] if results["metadatas"] else {},
                    "distance": results["distances"][0][i] if results["distances"] else None,
                })

            return formatted_results

        except Exception as e:
            logger.error(f"Error searching knowledge base: {e}")
            raise

    async def find_poses_for_goal(
        self,
        goal: str,
        difficulty_level: Optional[str] = None,
        limit: int = 10,
    ) -> List[dict]:
        """
        Find yoga poses suitable for a specific goal.
        
        Args:
            goal: Fitness or wellness goal (e.g., "back pain relief")
            difficulty_level: Optional difficulty filter
            limit: Maximum number of poses to return
            
        Returns:
            List of matching poses
        """
        try:
            filters = {}
            if difficulty_level:
                filters["difficulty_level"] = difficulty_level

            query = f"Yoga poses for {goal}"
            results = await self.search_knowledge_base(query, top_k=limit, filters=filters)
            return results

        except Exception as e:
            logger.error(f"Error finding poses for goal: {e}")
            raise

    async def get_pose_modifications(self, pose_name: str) -> dict:
        """
        Get modifications for a specific pose.
        
        Args:
            pose_name: Name of the yoga pose
            
        Returns:
            Dictionary with modifications and alternatives
        """
        try:
            query = f"Modifications and alternatives for {pose_name}"
            results = await self.search_knowledge_base(query, top_k=3)
            
            return {
                "pose": pose_name,
                "modifications": results,
                "search_performed": True,
            }

        except Exception as e:
            logger.error(f"Error getting pose modifications: {e}")
            raise

    async def injury_safe_poses(
        self,
        injury: str,
        limit: int = 10,
    ) -> dict:
        """
        Get safe yoga poses for someone with an injury.
        
        Args:
            injury: Type of injury or limitation
            limit: Maximum number of poses to return
            
        Returns:
            Dictionary with safe poses and poses to avoid
        """
        try:
            safe_query = f"Safe yoga poses for {injury} injury"
            avoid_query = f"Yoga poses to avoid with {injury} injury"

            safe_results = await self.search_knowledge_base(safe_query, top_k=limit)
            avoid_results = await self.search_knowledge_base(avoid_query, top_k=5)

            return {
                "injury": injury,
                "safe_poses": safe_results,
                "poses_to_avoid": avoid_results,
            }

        except Exception as e:
            logger.error(f"Error getting injury-safe poses: {e}")
            raise

    async def add_yoga_knowledge(self, documents: List[dict]) -> bool:
        """
        Add yoga knowledge documents to the vector database.
        
        Args:
            documents: List of documents with 'content', 'id', and optional 'metadata'
            
        Returns:
            True if successful
        """
        try:
            doc_texts = [doc.get("content", "") for doc in documents]
            doc_ids = [doc.get("id", f"doc_{i}") for i, doc in enumerate(documents)]
            doc_metadatas = [doc.get("metadata", {}) for doc in documents]

            self.collection.add(
                documents=doc_texts,
                ids=doc_ids,
                metadatas=doc_metadatas,
            )

            logger.info(f"Added {len(documents)} documents to knowledge base")
            return True

        except Exception as e:
            logger.error(f"Error adding yoga knowledge: {e}")
            raise

    async def search_by_difficulty(
        self,
        difficulty_level: str,
        limit: int = 10,
    ) -> List[dict]:
        """
        Search yoga poses by difficulty level.
        
        Args:
            difficulty_level: beginner, intermediate, or advanced
            limit: Maximum number of results
            
        Returns:
            List of poses at that difficulty level
        """
        try:
            filters = {"difficulty_level": difficulty_level}
            query = f"{difficulty_level} level yoga poses"
            results = await self.search_knowledge_base(query, top_k=limit, filters=filters)
            return results

        except Exception as e:
            logger.error(f"Error searching by difficulty: {e}")
            raise
