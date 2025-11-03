"""
Script de collecte de données sur le karité.
Utilise le web scraping et d'autres méthodes pour collecter les données.
"""

import requests
from bs4 import BeautifulSoup
import json
from typing import List, Dict
import time
import os


def scrape_website(url: str, delay: float = 1.0) -> Dict:
    """
    Scrape une page web (respecter robots.txt).
    
    Args:
        url: URL à scraper
        delay: Délai entre les requêtes (secondes)
        
    Returns:
        Dictionnaire avec le contenu extrait
    """
    time.sleep(delay)  # Respecter les serveurs
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extraire le texte principal
        text = soup.get_text(separator=' ', strip=True)
        
        # Extraire le titre
        title = soup.find('title')
        title_text = title.get_text() if title else "Sans titre"
        
        return {
            "title": title_text,
            "content": text,
            "url": url,
            "source": url.split('/')[2] if '/' in url else url
        }
    
    except Exception as e:
        print(f"Erreur lors du scraping de {url}: {e}")
        return None


def collect_from_sources(sources: List[str]) -> List[Dict]:
    """
    Collecte les données depuis une liste de sources.
    
    Args:
        sources: Liste d'URLs à scraper
        
    Returns:
        Liste de documents collectés
    """
    documents = []
    
    for i, url in enumerate(sources, 1):
        print(f"Collecte {i}/{len(sources)}: {url}")
        doc = scrape_website(url)
        if doc:
            doc['id'] = f"doc_{i}"
            doc['category'] = "general"
            documents.append(doc)
    
    return documents


# Sources à explorer (exemples - à compléter)
SOURCES_EXAMPLES = [
    # À compléter avec les vraies sources sur le karité
    # "https://agriculture.gov.bf/...",
    # "https://www.fao.org/...",
]


if __name__ == "__main__":
    print("=== Collecte de données sur le karité ===")
    print("⚠️  Assurez-vous de respecter robots.txt et les conditions d'utilisation")
    
    # TODO: Ajouter vos sources ici
    sources = SOURCES_EXAMPLES
    
    if not sources:
        print("⚠️  Aucune source définie. Ajoutez des URLs dans SOURCES_EXAMPLES")
        print("\nExemples de sources à explorer:")
        print("- Sites gouvernementaux (Ministère de l'Agriculture)")
        print("- Sites d'organisations internationales (FAO)")
        print("- Sites d'ONG")
        print("- Articles scientifiques")
    else:
        documents = collect_from_sources(sources)
        
        # Sauvegarder
        os.makedirs("data", exist_ok=True)
        with open("data/corpus.json", "w", encoding="utf-8") as f:
            json.dump({
                "metadata": {
                    "total_documents": len(documents),
                    "description": "Corpus collecté sur le karité"
                },
                "documents": documents
            }, f, ensure_ascii=False, indent=2)
        
        print(f"\n✅ {len(documents)} documents collectés et sauvegardés dans data/corpus.json")

