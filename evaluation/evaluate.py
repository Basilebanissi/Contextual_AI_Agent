"""
Script d'évaluation du système RAG.
Calcule les métriques de performance.
"""

import json
import requests
from typing import List, Dict
import time
from datetime import datetime


def load_test_questions(file_path: str = "evaluation/test_questions.json") -> List[Dict]:
    """Charge les questions de test."""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data.get('questions', [])


def evaluate_question(question: str, expected_answer: str, api_url: str = "http://localhost:8000") -> Dict:
    """
    Évalue une question unique.
    
    Returns:
        Dictionnaire avec les métriques
    """
    start_time = time.time()
    
    try:
        response = requests.post(
            f"{api_url}/query",
            json={"question": question, "n_documents": 5},
            timeout=30
        )
        
        response_time = time.time() - start_time
        
        if response.status_code == 200:
            result = response.json()
            answer = result.get("answer", "")
            sources = result.get("sources", [])
            documents = result.get("documents", [])
            
            # Calculer la pertinence (simplifié - à améliorer)
            # Pour l'instant, on vérifie juste si la réponse n'est pas vide
            relevance_score = 3 if answer else 0  # Score sur 5 (à améliorer avec une vraie évaluation)
            
            return {
                "question": question,
                "expected_answer": expected_answer,
                "generated_answer": answer,
                "response_time": response_time,
                "relevance_score": relevance_score,
                "num_sources": len(sources),
                "num_documents": len(documents),
                "status": "success"
            }
        else:
            return {
                "question": question,
                "expected_answer": expected_answer,
                "response_time": response_time,
                "status": "error",
                "error": f"HTTP {response.status_code}"
            }
    
    except Exception as e:
        response_time = time.time() - start_time
        return {
            "question": question,
            "expected_answer": expected_answer,
            "response_time": response_time,
            "status": "error",
            "error": str(e)
        }


def evaluate_system(api_url: str = "http://localhost:8000") -> Dict:
    """
    Évalue le système complet avec toutes les questions de test.
    
    Returns:
        Dictionnaire avec les résultats d'évaluation
    """
    questions = load_test_questions()
    results = []
    
    print(f"Évaluation de {len(questions)} questions...")
    
    for i, q in enumerate(questions, 1):
        print(f"Question {i}/{len(questions)}: {q['question'][:50]}...")
        result = evaluate_question(q['question'], q.get('expected_answer', ''), api_url)
        results.append(result)
    
    # Calculer les métriques globales
    successful = [r for r in results if r.get('status') == 'success']
    avg_response_time = sum(r['response_time'] for r in successful) / len(successful) if successful else 0
    avg_relevance = sum(r.get('relevance_score', 0) for r in successful) / len(successful) if successful else 0
    success_rate = len(successful) / len(results) * 100 if results else 0
    
    evaluation_results = {
        "timestamp": datetime.now().isoformat(),
        "total_questions": len(questions),
        "successful_queries": len(successful),
        "failed_queries": len(results) - len(successful),
        "success_rate": f"{success_rate:.2f}%",
        "average_response_time": f"{avg_response_time:.2f}s",
        "average_relevance_score": f"{avg_relevance:.2f}/5",
        "results": results
    }
    
    # Sauvegarder les résultats
    with open("evaluation/results.json", "w", encoding="utf-8") as f:
        json.dump(evaluation_results, f, ensure_ascii=False, indent=2)
    
    return evaluation_results


if __name__ == "__main__":
    print("=== Évaluation du système RAG ===")
    results = evaluate_system()
    
    print("\n=== Résultats ===")
    print(f"Taux de succès: {results['success_rate']}")
    print(f"Temps de réponse moyen: {results['average_response_time']}")
    print(f"Score de pertinence moyen: {results['average_relevance_score']}")
    print(f"\nRésultats détaillés sauvegardés dans evaluation/results.json")

