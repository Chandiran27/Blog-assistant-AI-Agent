import chromadb
import os
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
import hashlib

class VectorStore:
    """Vector store using ChromaDB for document storage and retrieval"""
    
    def __init__(self, persist_directory: str = "./chroma_db"):
        """
        Initialize ChromaDB vector store
        
        Args:
            persist_directory (str): Directory to persist the database
        """
        self.persist_directory = persist_directory
        self.client = chromadb.PersistentClient(path=persist_directory)
        
        # Create or get collection
        try:
            self.collection = self.client.get_collection("blog_knowledge_base")
        except:
            self.collection = self.client.create_collection(
                name="blog_knowledge_base",
                metadata={"description": "Knowledge base for blog generation"}
            )
        
        # Initialize document counter
        self._load_metadata()
    
    def _load_metadata(self):
        """Load metadata from file"""
        self.metadata_file = os.path.join(self.persist_directory, "metadata.json")
        if os.path.exists(self.metadata_file):
            with open(self.metadata_file, 'r') as f:
                self.metadata = json.load(f)
        else:
            self.metadata = {
                'document_count': 0,
                'total_chunks': 0,
                'created_at': datetime.now().isoformat(),
                'last_updated': datetime.now().isoformat()
            }
            self._save_metadata()
    
    def _save_metadata(self):
        """Save metadata to file"""
        self.metadata['last_updated'] = datetime.now().isoformat()
        with open(self.metadata_file, 'w') as f:
            json.dump(self.metadata, f, indent=2)
    
    def add_document(self, content: str, metadata: Dict[str, Any], chunk_size: int = 1000, overlap: int = 200):
        """
        Add document to vector store with chunking
        
        Args:
            content (str): Document content
            metadata (dict): Document metadata
            chunk_size (int): Size of each chunk
            overlap (int): Overlap between chunks
        """
        if not content.strip():
            raise ValueError("Content cannot be empty")
        
        # Generate document ID
        doc_id = self._generate_doc_id(content, metadata)
        
        # Chunk the content
        chunks = self._chunk_text(content, chunk_size, overlap)
        
        # Prepare data for ChromaDB
        ids = []
        documents = []
        metadatas = []
        
        for i, chunk in enumerate(chunks):
            chunk_id = f"{doc_id}_chunk_{i}"
            ids.append(chunk_id)
            documents.append(chunk)
            
            # Add chunk-specific metadata
            chunk_metadata = metadata.copy()
            chunk_metadata.update({
                'chunk_id': i,
                'total_chunks': len(chunks),
                'chunk_size': len(chunk),
                'added_at': datetime.now().isoformat()
            })
            metadatas.append(chunk_metadata)
        
        # Add to ChromaDB
        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )
        
        # Update metadata
        self.metadata['document_count'] += 1
        self.metadata['total_chunks'] += len(chunks)
        self._save_metadata()
        
        return {
            'doc_id': doc_id,
            'chunks_added': len(chunks),
            'total_chunks': self.metadata['total_chunks']
        }
    
    def search(self, query: str, top_k: int = 5, filter_metadata: Optional[Dict] = None) -> List[Dict[str, Any]]:
        """
        Search for similar documents
        
        Args:
            query (str): Search query
            top_k (int): Number of results to return
            filter_metadata (dict, optional): Metadata filters
            
        Returns:
            list: List of search results
        """
        if not query.strip():
            raise ValueError("Query cannot be empty")
        
        # Prepare where clause for filtering
        where_clause = None
        if filter_metadata:
            where_clause = {}
            for key, value in filter_metadata.items():
                where_clause[key] = value
        
        # Search in ChromaDB
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k,
            where=where_clause
        )
        
        # Format results
        formatted_results = []
        if results['documents'] and results['documents'][0]:
            for i in range(len(results['documents'][0])):
                result = {
                    'content': results['documents'][0][i],
                    'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                    'distance': results['distances'][0][i] if results['distances'] else None,
                    'id': results['ids'][0][i] if results['ids'] else None
                }
                formatted_results.append(result)
        
        return formatted_results
    
    def get_document_count(self) -> int:
        """Get total number of documents"""
        return self.metadata['document_count']
    
    def get_chunk_count(self) -> int:
        """Get total number of chunks"""
        return self.metadata['total_chunks']
    
    def get_collection_stats(self) -> Dict[str, Any]:
        """Get collection statistics"""
        return {
            'document_count': self.metadata['document_count'],
            'total_chunks': self.metadata['total_chunks'],
            'created_at': self.metadata['created_at'],
            'last_updated': self.metadata['last_updated'],
            'collection_name': self.collection.name
        }
    
    def delete_document(self, doc_id: str) -> bool:
        """
        Delete a document and all its chunks
        
        Args:
            doc_id (str): Document ID to delete
            
        Returns:
            bool: True if deleted successfully
        """
        try:
            # Get all chunks for this document
            results = self.collection.get(
                where={"source": {"$contains": doc_id}}
            )
            
            if results['ids']:
                # Delete all chunks
                self.collection.delete(ids=results['ids'])
                
                # Update metadata
                self.metadata['total_chunks'] -= len(results['ids'])
                self._save_metadata()
                
                return True
            
            return False
            
        except Exception as e:
            print(f"Error deleting document: {str(e)}")
            return False
    
    def clear_all(self):
        """Clear all documents from the collection"""
        try:
            # Delete the collection
            self.client.delete_collection("blog_knowledge_base")
            
            # Recreate the collection
            self.collection = self.client.create_collection(
                name="blog_knowledge_base",
                metadata={"description": "Knowledge base for blog generation"}
            )
            
            # Reset metadata
            self.metadata = {
                'document_count': 0,
                'total_chunks': 0,
                'created_at': datetime.now().isoformat(),
                'last_updated': datetime.now().isoformat()
            }
            self._save_metadata()
            
        except Exception as e:
            print(f"Error clearing collection: {str(e)}")
    
    def _chunk_text(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        """
        Split text into overlapping chunks
        
        Args:
            text (str): Text to chunk
            chunk_size (int): Size of each chunk
            overlap (int): Overlap between chunks
            
        Returns:
            list: List of text chunks
        """
        if len(text) <= chunk_size:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            
            # Try to break at sentence boundary
            if end < len(text):
                # Look for sentence endings
                sentence_endings = ['.', '!', '?', '\n\n']
                for ending in sentence_endings:
                    last_ending = text.rfind(ending, start, end)
                    if last_ending > start + chunk_size // 2:  # Only break if it's not too early
                        end = last_ending + 1
                        break
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            start = end - overlap
            if start >= len(text):
                break
        
        return chunks
    
    def _generate_doc_id(self, content: str, metadata: Dict[str, Any]) -> str:
        """
        Generate a unique document ID
        
        Args:
            content (str): Document content
            metadata (dict): Document metadata
            
        Returns:
            str: Unique document ID
        """
        # Create a hash from content and metadata
        hash_input = f"{content[:100]}_{metadata.get('source', '')}_{metadata.get('type', '')}"
        return hashlib.md5(hash_input.encode()).hexdigest()[:12]
    
    def get_documents_by_type(self, doc_type: str) -> List[Dict[str, Any]]:
        """
        Get all documents of a specific type
        
        Args:
            doc_type (str): Type of documents to retrieve
            
        Returns:
            list: List of documents
        """
        try:
            results = self.collection.get(
                where={"type": doc_type}
            )
            
            documents = []
            if results['documents']:
                for i in range(len(results['documents'])):
                    doc = {
                        'content': results['documents'][i],
                        'metadata': results['metadatas'][i] if results['metadatas'] else {},
                        'id': results['ids'][i] if results['ids'] else None
                    }
                    documents.append(doc)
            
            return documents
            
        except Exception as e:
            print(f"Error getting documents by type: {str(e)}")
            return []
    
    def update_document_metadata(self, doc_id: str, new_metadata: Dict[str, Any]) -> bool:
        """
        Update metadata for a document
        
        Args:
            doc_id (str): Document ID
            new_metadata (dict): New metadata
            
        Returns:
            bool: True if updated successfully
        """
        try:
            # Get current document
            results = self.collection.get(
                where={"source": {"$contains": doc_id}}
            )
            
            if results['ids']:
                # Update metadata for all chunks
                for i, chunk_id in enumerate(results['ids']):
                    current_metadata = results['metadatas'][i] if results['metadatas'] else {}
                    updated_metadata = {**current_metadata, **new_metadata}
                    
                    self.collection.update(
                        ids=[chunk_id],
                        metadatas=[updated_metadata]
                    )
                
                return True
            
            return False
            
        except Exception as e:
            print(f"Error updating document metadata: {str(e)}")
            return False
