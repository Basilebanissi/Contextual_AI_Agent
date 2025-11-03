"""
Module principal du système RAG (Retrieval-Augmented Generation).
Orchestre le pipeline complet : Question → Embeddings → Recherche → LLM → Réponse
"""

from typing import Dict, List, Optional
from src.embeddings import EmbeddingModel
from src.vector_store import VectorStore
from src.llm import LLM


class RAGSystem:
    """
    Système RAG complet pour répondre aux questions sur le karité.
    """
    
    def __init__(
        self,
        embedding_model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
        vector_store_path: str = "./chroma_db",
        llm_model_name: str = "mistralai/Mistral-7B-Instruct-v0.2"
    ):
        """
        Initialise le système RAG.
        
        Args:
            embedding_model_name: Nom du modèle d'embeddings
            vector_store_path: Chemin de la base vectorielle
            llm_model_name: Nom du modèle LLM
        """
        self.embedding_model = EmbeddingModel(embedding_model_name)
        self.vector_store = VectorStore(collection_name="karite_documents", persist_directory=vector_store_path)
        self.llm = LLM(model_name=llm_model_name)
    
    def query(self, question: str, n_documents: int = 5) -> Dict:
        """
        Répond à une question en utilisant le système RAG.
        
        Args:
            question: Question de l'utilisateur
            n_documents: Nombre de documents à récupérer pour le contexte
            
        Returns:
            Dictionnaire avec 'answer', 'sources', 'documents'
        """
        # 1. Transformer la question en vecteur
        question_embedding = self.embedding_model.encode_single(question)
        
        # 2. Rechercher les documents pertinents
        relevant_docs = self.vector_store.search(
            query_embedding=question_embedding.tolist(),
            n_results=n_documents
        )
        
        # 3. Générer la réponse avec le LLM
        result = self.llm.generate_with_sources(question, relevant_docs)
        
        # 4. Ajouter les documents pour référence
        result['documents'] = relevant_docs
        
        return result
    
    def initialize(self, documents_path: str = "data/corpus.json"):
        """
        Initialise le système en chargeant les documents.
        
        Args:
            documents_path: Chemin vers le fichier corpus.json
        """
        # TODO: Charger les documents et les indexer
        # import json
        # with open(documents_path, 'r', encoding='utf-8') as f:
        #     data = json.load(f)
        #     documents = data['documents']
        # 
        # # Générer les embeddings
        # texts = [doc['content'] for doc in documents]
        # embeddings = self.embedding_model.encode(texts)
        # 
        # # Ajouter à la base vectorielle
        # self.vector_store.add_documents(documents, embeddings.tolist())
        raise NotImplementedError("À implémenter")

