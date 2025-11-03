"""
Module de gestion des embeddings pour le système RAG.
Transforme le texte en vecteurs pour la recherche de similarité.
"""

from typing import List
import numpy as np


class EmbeddingModel:
    """
    Modèle d'embeddings pour transformer le texte en vecteurs.
    À implémenter avec un modèle open source (ex: sentence-transformers).
    """
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Initialise le modèle d'embeddings.
        
        Args:
            model_name: Nom du modèle à utiliser (open source)
        """
        self.model_name = model_name
        self.model = None
        # TODO: Charger le modèle ici
        # from sentence_transformers import SentenceTransformer
        # self.model = SentenceTransformer(model_name)
    
    def encode(self, texts: List[str]) -> np.ndarray:
        """
        Transforme une liste de textes en vecteurs.
        
        Args:
            texts: Liste de textes à encoder
            
        Returns:
            Array numpy de vecteurs
        """
        # TODO: Implémenter l'encodage
        # return self.model.encode(texts)
        raise NotImplementedError("À implémenter avec un modèle open source")
    
    def encode_single(self, text: str) -> np.ndarray:
        """
        Transforme un seul texte en vecteur.
        
        Args:
            text: Texte à encoder
            
        Returns:
            Vecteur numpy
        """
        return self.encode([text])[0]

