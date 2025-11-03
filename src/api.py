"""
API Backend avec FastAPI pour l'Assistant IA sur le Karité.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from src.rag import RAGSystem

# Initialiser FastAPI
app = FastAPI(
    title="Assistant IA - Le Karité au Burkina Faso",
    description="API pour un système RAG répondant aux questions sur le karité",
    version="1.0.0"
)

# CORS pour permettre les requêtes depuis le frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, spécifier les origines autorisées
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialiser le système RAG (à charger une seule fois)
rag_system = None


class QuestionRequest(BaseModel):
    """Modèle pour une requête de question."""
    question: str
    n_documents: Optional[int] = 5


class AnswerResponse(BaseModel):
    """Modèle pour une réponse."""
    answer: str
    sources: List[str]
    documents: List[dict]


@app.on_event("startup")
async def startup_event():
    """Initialise le système RAG au démarrage."""
    global rag_system
    try:
        rag_system = RAGSystem()
        # TODO: Initialiser avec les données
        # rag_system.initialize()
        print("Système RAG initialisé")
    except Exception as e:
        print(f"Erreur lors de l'initialisation: {e}")
        print("Le système sera initialisé au premier appel")


@app.get("/")
async def root():
    """Endpoint de santé."""
    return {
        "message": "Assistant IA - Le Karité au Burkina Faso",
        "status": "running",
        "version": "1.0.0"
    }


@app.post("/query", response_model=AnswerResponse)
async def query(request: QuestionRequest):
    """
    Endpoint principal pour poser une question.
    
    Args:
        request: Requête contenant la question
        
    Returns:
        Réponse avec la réponse générée et les sources
    """
    if not rag_system:
        raise HTTPException(status_code=503, detail="Système RAG non initialisé")
    
    try:
        result = rag_system.query(
            question=request.question,
            n_documents=request.n_documents
        )
        return AnswerResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors du traitement: {str(e)}")


@app.get("/health")
async def health():
    """Endpoint de santé pour vérifier le statut."""
    return {
        "status": "healthy",
        "rag_initialized": rag_system is not None
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

