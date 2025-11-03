"""
Module de traitement des données.
Nettoie, normalise et structure les données collectées.
"""

import json
from typing import List, Dict
import re


def clean_text(text: str) -> str:
    """
    Nettoie un texte en supprimant les caractères indésirables.
    
    Args:
        text: Texte à nettoyer
        
    Returns:
        Texte nettoyé
    """
    # Supprimer les espaces multiples
    text = re.sub(r'\s+', ' ', text)
    # Supprimer les caractères de contrôle
    text = text.strip()
    return text


def normalize_document(doc: Dict) -> Dict:
    """
    Normalise un document pour qu'il respecte le format attendu.
    
    Args:
        doc: Document à normaliser
        
    Returns:
        Document normalisé
    """
    normalized = {
        "id": str(doc.get("id", "")),
        "title": doc.get("title", ""),
        "content": clean_text(doc.get("content", "")),
        "source": doc.get("source", "Source inconnue"),
        "url": doc.get("url", ""),
        "category": doc.get("category", "general"),
        "date": doc.get("date", ""),
        "metadata": doc.get("metadata", {})
    }
    return normalized


def load_corpus(file_path: str = "data/corpus.json") -> List[Dict]:
    """
    Charge le corpus depuis un fichier JSON.
    
    Args:
        file_path: Chemin vers le fichier corpus.json
        
    Returns:
        Liste de documents
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            documents = data.get('documents', [])
            return [normalize_document(doc) for doc in documents]
    except FileNotFoundError:
        print(f"Fichier {file_path} non trouvé. Créez-le avec vos données.")
        return []
    except json.JSONDecodeError:
        print(f"Erreur de décodage JSON dans {file_path}")
        return []


def save_corpus(documents: List[Dict], file_path: str = "data/corpus.json"):
    """
    Sauvegarde le corpus dans un fichier JSON.
    
    Args:
        documents: Liste de documents à sauvegarder
        file_path: Chemin vers le fichier de sortie
    """
    data = {
        "metadata": {
            "total_documents": len(documents),
            "description": "Corpus de documents sur le karité au Burkina Faso"
        },
        "documents": [normalize_document(doc) for doc in documents]
    }
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

