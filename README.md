# 🌾 Assistant IA - Le Karité au Burkina Faso

## 📋 Sujet choisi

**Domaine** : Agriculture  
**Sujet spécifique** : Le Karité au Burkina Faso

### Justification

Le karité est l'un des produits agricoles les plus importants du Burkina Faso, avec un impact économique et social majeur. Ce sujet offre :
- **Documentation abondante** : Rapports gouvernementaux, ONG, recherches scientifiques
- **Pertinence locale forte** : Sujet central pour l'économie burkinabè
- **Contenu technique riche** : Production, transformation, commercialisation
- **Impact social** : Rôle majeur des femmes dans la chaîne de valeur

Cet assistant IA permettra de répondre aux questions sur la production, transformation, commercialisation et impact du karité au Burkina Faso.

## 🏗️ Architecture technique

### Pipeline RAG (Retrieval-Augmented Generation)

```
Question Utilisateur
    ↓
[Embeddings] → Transformation en vecteurs
    ↓
[Base Vectorielle] → Recherche de documents pertinents
    ↓
[Documents Contextuels] → Extraction des informations
    ↓
[LLM] → Génération de la réponse
    ↓
Réponse + Sources
```

### Technologies utilisées

#### Modèle d'Embeddings
- **Nom** : [À définir - sentence-transformers recommandé]
- **Licence** : [À compléter]
- **Lien** : [À compléter]

#### Base de données vectorielle
- **Nom** : [À définir - Chroma recommandé]
- **Licence** : [À compléter]
- **Lien** : [À compléter]

#### LLM
- **Nom** : [À définir - Llama 2 ou Mistral recommandé]
- **Licence** : [À compléter]
- **Lien** : [À compléter]

#### Backend
- **Nom** : FastAPI
- **Licence** : MIT
- **Lien** : https://fastapi.tiangolo.com/

#### Frontend
- **Nom** : Streamlit
- **Licence** : Apache 2.0
- **Lien** : https://streamlit.io/

## 🚀 Installation

### Prérequis
- Python 3.9 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone https://github.com/votre-username/votre-projet.git
cd votre-projet
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Préparer les données**
```bash
# Placer vos données dans data/corpus.json
# Voir data/sources.txt pour les sources
```

5. **Lancer l'application**
```bash
# Backend API
uvicorn src.api:app --reload

# Frontend (dans un autre terminal)
streamlit run frontend/app.py
```

## 📊 Résultats d'évaluation

[À compléter après évaluation]

- **Précision Retrieval** : [%]
- **Pertinence Réponse** : [Score /5]
- **Temps de Réponse** : [Moyenne en secondes]

## 📁 Structure du projet

```
karite-assistant-ia/
├── data/                    # Données collectées
│   ├── corpus.json         # Corpus structuré
│   └── sources.txt         # Liste des sources
├── src/                     # Code source principal
│   ├── embeddings.py       # Gestion des embeddings
│   ├── vector_store.py     # Gestion de la base vectorielle
│   ├── llm.py              # Gestion du LLM
│   ├── rag.py              # Pipeline RAG principal
│   ├── data_processing.py  # Traitement des données
│   └── api.py              # API backend
├── frontend/               # Interface utilisateur
│   └── app.py             # Application Streamlit
├── evaluation/             # Tests et évaluation
│   ├── test_questions.json
│   ├── results.json
│   └── analysis.md
└── requirements.txt        # Dépendances Python
```

## 👥 Équipe

[À compléter avec les noms des membres de l'équipe]

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier LICENSE pour plus de détails.

## 🔗 Liens utiles

- [Guide de démarrage](GUIDE_DEMARRAGE_KARITE.md)
- [Documentation complète](docs/)

