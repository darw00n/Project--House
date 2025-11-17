from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import uuid
import structlog

from app.core.config import settings

logger = structlog.get_logger()


class KnowledgeBaseService:
    """
    Service for managing the knowledge base using ChromaDB for vector storage
    and semantic search.
    """

    def __init__(self):
        self.chroma_client = chromadb.HttpClient(
            host=settings.CHROMA_HOST,
            port=settings.CHROMA_PORT,
            settings=Settings(anonymized_telemetry=False)
        )
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.logger = logger.bind(service="knowledge_base")

    def get_or_create_collection(self, project_id: str):
        """Get or create a ChromaDB collection for a project."""
        collection_name = f"project_{project_id.replace('-', '_')}"

        try:
            collection = self.chroma_client.get_or_create_collection(
                name=collection_name,
                metadata={"project_id": project_id}
            )
            return collection
        except Exception as e:
            self.logger.error("collection_creation_failed", error=str(e))
            raise

    async def add_document(
        self,
        project_id: str,
        document_id: str,
        content: str,
        metadata: Dict[str, Any]
    ) -> str:
        """
        Add a document to the knowledge base.

        Args:
            project_id: Project identifier
            document_id: Unique document identifier
            content: Document content (will be chunked)
            metadata: Document metadata

        Returns:
            Vector ID
        """
        try:
            collection = self.get_or_create_collection(project_id)

            # Chunk the content
            chunks = self._chunk_content(content)

            # Generate embeddings
            embeddings = self.embedding_model.encode(chunks).tolist()

            # Create IDs for each chunk
            chunk_ids = [
                f"{document_id}_chunk_{i}"
                for i in range(len(chunks))
            ]

            # Add metadata to each chunk
            metadatas = [
                {
                    **metadata,
                    "document_id": document_id,
                    "chunk_index": i,
                    "total_chunks": len(chunks)
                }
                for i in range(len(chunks))
            ]

            # Add to collection
            collection.add(
                ids=chunk_ids,
                embeddings=embeddings,
                documents=chunks,
                metadatas=metadatas
            )

            self.logger.info(
                "document_added",
                document_id=document_id,
                chunks=len(chunks)
            )

            return document_id

        except Exception as e:
            self.logger.error("document_add_failed", error=str(e))
            raise

    async def search(
        self,
        project_id: str,
        query: str,
        n_results: int = 5,
        filter_metadata: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Search the knowledge base semantically.

        Args:
            project_id: Project identifier
            query: Search query
            n_results: Number of results to return
            filter_metadata: Optional metadata filters

        Returns:
            List of search results with content and metadata
        """
        try:
            collection = self.get_or_create_collection(project_id)

            # Generate query embedding
            query_embedding = self.embedding_model.encode([query])[0].tolist()

            # Search
            results = collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=filter_metadata if filter_metadata else None
            )

            # Format results
            formatted_results = []
            if results['ids'] and len(results['ids']) > 0:
                for i, doc_id in enumerate(results['ids'][0]):
                    formatted_results.append({
                        "id": doc_id,
                        "content": results['documents'][0][i],
                        "metadata": results['metadatas'][0][i],
                        "distance": results['distances'][0][i] if 'distances' in results else None
                    })

            self.logger.info(
                "search_completed",
                query=query,
                results_count=len(formatted_results)
            )

            return formatted_results

        except Exception as e:
            self.logger.error("search_failed", error=str(e))
            return []

    async def delete_document(
        self,
        project_id: str,
        document_id: str
    ) -> bool:
        """
        Delete a document from the knowledge base.

        Args:
            project_id: Project identifier
            document_id: Document identifier

        Returns:
            Success status
        """
        try:
            collection = self.get_or_create_collection(project_id)

            # Get all chunk IDs for this document
            results = collection.get(
                where={"document_id": document_id}
            )

            if results['ids']:
                collection.delete(ids=results['ids'])

                self.logger.info(
                    "document_deleted",
                    document_id=document_id,
                    chunks_deleted=len(results['ids'])
                )

            return True

        except Exception as e:
            self.logger.error("document_delete_failed", error=str(e))
            return False

    async def get_relevant_context(
        self,
        project_id: str,
        query: str,
        max_chunks: int = 10,
        document_types: Optional[List[str]] = None
    ) -> List[str]:
        """
        Get relevant context for AI agents.

        Args:
            project_id: Project identifier
            query: Query or context needed
            max_chunks: Maximum number of chunks to return
            document_types: Filter by document types

        Returns:
            List of relevant text chunks
        """
        filter_metadata = None
        if document_types:
            filter_metadata = {"document_type": {"$in": document_types}}

        results = await self.search(
            project_id=project_id,
            query=query,
            n_results=max_chunks,
            filter_metadata=filter_metadata
        )

        # Extract just the content
        return [result["content"] for result in results]

    def _chunk_content(
        self,
        content: str,
        chunk_size: int = 1000,
        overlap: int = 200
    ) -> List[str]:
        """
        Chunk content into smaller pieces for embedding.

        Args:
            content: Content to chunk
            chunk_size: Target chunk size in characters
            overlap: Overlap between chunks

        Returns:
            List of content chunks
        """
        if len(content) <= chunk_size:
            return [content]

        chunks = []
        start = 0

        while start < len(content):
            end = start + chunk_size

            # Try to break at sentence boundary
            if end < len(content):
                # Look for sentence endings
                for delimiter in ['. ', '.\n', '! ', '!\n', '? ', '?\n']:
                    last_delimiter = content[start:end].rfind(delimiter)
                    if last_delimiter > chunk_size * 0.5:  # At least 50% through chunk
                        end = start + last_delimiter + len(delimiter)
                        break

            chunks.append(content[start:end].strip())

            # Move start forward with overlap
            start = end - overlap if end < len(content) else end

        return chunks

    async def update_document(
        self,
        project_id: str,
        document_id: str,
        content: str,
        metadata: Dict[str, Any]
    ) -> str:
        """
        Update an existing document (delete and re-add).

        Args:
            project_id: Project identifier
            document_id: Document identifier
            content: New content
            metadata: New metadata

        Returns:
            Vector ID
        """
        # Delete old version
        await self.delete_document(project_id, document_id)

        # Add new version
        return await self.add_document(project_id, document_id, content, metadata)

    async def get_document_stats(self, project_id: str) -> Dict[str, Any]:
        """
        Get statistics about documents in the knowledge base.

        Args:
            project_id: Project identifier

        Returns:
            Statistics dictionary
        """
        try:
            collection = self.get_or_create_collection(project_id)
            count = collection.count()

            # Get unique documents (not chunks)
            all_data = collection.get()
            unique_docs = set()
            if all_data['metadatas']:
                unique_docs = {
                    meta.get('document_id')
                    for meta in all_data['metadatas']
                    if meta.get('document_id')
                }

            return {
                "total_chunks": count,
                "total_documents": len(unique_docs),
                "collection_name": collection.name
            }

        except Exception as e:
            self.logger.error("stats_retrieval_failed", error=str(e))
            return {
                "total_chunks": 0,
                "total_documents": 0,
                "error": str(e)
            }


# Global instance
knowledge_base_service = KnowledgeBaseService()
