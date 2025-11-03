"""
Module de gestion du LLM (Large Language Model).
Génère les réponses à partir du contexte.
"""

from typing import List, Dict, Optional
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch


class LLM:
    """
    Modèle de langage pour générer les réponses.
    Utilise un modèle open source (ex: Llama 2, Mistral, etc.).
    """
    
    def __init__(self, model_name: str = "mistralai/Mistral-7B-Instruct-v0.2"):
        """
        Initialise le modèle de langage.
        
        Args:
            model_name: Nom du modèle à utiliser (open source)
        """
        self.model_name = model_name
        self.tokenizer = None
        self.model = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        # TODO: Charger le modèle
        # self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        # self.model = AutoModelForCausalLM.from_pretrained(
        #     model_name,
        #     torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
        #     device_map="auto"
        # )
    
    def generate(self, prompt: str, context: Optional[str] = None, max_length: int = 512) -> str:
        """
        Génère une réponse à partir d'un prompt et d'un contexte optionnel.
        
        Args:
            prompt: Question de l'utilisateur
            context: Contexte extrait des documents (optionnel)
            max_length: Longueur maximale de la réponse
            
        Returns:
            Réponse générée
        """
        # Construire le prompt complet
        if context:
            full_prompt = f"Contexte:\n{context}\n\nQuestion: {prompt}\n\nRéponse:"
        else:
            full_prompt = f"Question: {prompt}\n\nRéponse:"
        
        # TODO: Implémenter la génération
        # inputs = self.tokenizer(full_prompt, return_tensors="pt").to(self.device)
        # outputs = self.model.generate(
        #     **inputs,
        #     max_length=max_length,
        #     temperature=0.7,
        #     do_sample=True
        # )
        # response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        # return response.split("Réponse:")[-1].strip()
        
        raise NotImplementedError("À implémenter avec un modèle open source")
    
    def generate_with_sources(self, prompt: str, documents: List[Dict]) -> Dict:
        """
        Génère une réponse avec les sources utilisées.
        
        Args:
            prompt: Question de l'utilisateur
            documents: Liste de documents pertinents
            
        Returns:
            Dictionnaire avec 'answer' et 'sources'
        """
        # Construire le contexte à partir des documents
        context = "\n\n".join([doc.get('content', '') for doc in documents[:3]])
        
        # Générer la réponse
        answer = self.generate(prompt, context=context)
        
        # Extraire les sources
        sources = [doc.get('metadata', {}).get('source', 'Source inconnue') for doc in documents]
        
        return {
            "answer": answer,
            "sources": list(set(sources))  # Supprimer les doublons
        }

