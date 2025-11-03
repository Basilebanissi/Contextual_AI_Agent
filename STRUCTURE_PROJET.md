# 📁 STRUCTURE DE PROJET RECOMMANDÉE

## Structure de dossiers à créer :

```
votre-projet-hackathon/
│
├── README.md                    # Documentation principale (OBLIGATOIRE)
├── LICENSE                      # Fichier de licence (OBLIGATOIRE - MIT ou Apache 2.0)
├── requirements.txt             # Dépendances Python
├── .gitignore                   # Fichiers à ignorer dans Git
│
├── data/                        # Données collectées
│   ├── corpus.json              # Corpus structuré (OBLIGATOIRE)
│   ├── sources.txt              # Liste des sources (OBLIGATOIRE)
│   └── raw/                     # Données brutes (optionnel)
│       └── ...
│
├── src/                         # Code source principal
│   ├── __init__.py
│   ├── embeddings.py            # Gestion des embeddings
│   ├── vector_store.py          # Gestion de la base vectorielle
│   ├── llm.py                   # Gestion du LLM
│   ├── rag.py                   # Pipeline RAG principal
│   ├── data_processing.py       # Traitement des données
│   └── api.py                   # API backend (FastAPI ou Flask)
│
├── frontend/                    # Interface utilisateur
│   ├── app.py                   # Si Streamlit
│   ├── interface.py             # Si Gradio
│   └── static/                  # Si HTML/CSS/JS
│       ├── index.html
│       ├── style.css
│       └── script.js
│
├── evaluation/                  # Tests et évaluation
│   ├── test_questions.json      # 20 questions de test (OBLIGATOIRE)
│   ├── results.json             # Résultats des tests
│   ├── analysis.md              # Analyse des résultats
│   └── evaluate.py              # Script d'évaluation
│
├── scripts/                     # Scripts utilitaires (optionnel)
│   ├── collect_data.py          # Script de collecte de données
│   ├── process_data.py          # Script de traitement
│   └── setup.py                 # Script d'installation
│
└── docs/                        # Documentation supplémentaire (optionnel)
    ├── architecture.md          # Schéma d'architecture
    └── api_documentation.md     # Documentation de l'API
```

## Fichiers essentiels à créer :

### 1. README.md (Template)

```markdown
# [Nom de votre projet]

## 📋 Sujet choisi
[Votre domaine : Agriculture, Santé, Éducation, etc.]

### Justification
[Pourquoi avez-vous choisi ce sujet ?]

## 🏗️ Architecture technique

### Pipeline RAG
[Schéma ou description du pipeline]

### Technologies utilisées

#### Modèle d'Embeddings
- **Nom** : [ex: sentence-transformers]
- **Licence** : [ex: Apache 2.0]
- **Lien** : [URL]

#### Base de données vectorielle
- **Nom** : [ex: Chroma]
- **Licence** : [ex: Apache 2.0]
- **Lien** : [URL]

#### LLM
- **Nom** : [ex: Llama 2]
- **Licence** : [ex: Llama 2 Community License]
- **Lien** : [URL]

#### Backend
- **Nom** : [ex: FastAPI]
- **Licence** : [ex: MIT]
- **Lien** : [URL]

#### Frontend
- **Nom** : [ex: Streamlit]
- **Licence** : [ex: Apache 2.0]
- **Lien** : [URL]

## 🚀 Installation

```bash
# Instructions d'installation
```

## 📊 Résultats d'évaluation

[Inclure les métriques et analyses]

## 👥 Équipe
[Noms des membres]
```

### 2. LICENSE (Template MIT)

```
MIT License

Copyright (c) 2025 [Votre nom/équipe]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### 3. requirements.txt (Exemple)

```
# Modèle d'embeddings
sentence-transformers>=2.2.0

# Base de données vectorielle
chromadb>=0.4.0

# LLM
transformers>=4.30.0
torch>=2.0.0

# API Backend
fastapi>=0.100.0
uvicorn>=0.23.0

# Frontend
streamlit>=1.25.0

# Traitement de données
pandas>=2.0.0
numpy>=1.24.0

# Web scraping (si utilisé)
beautifulsoup4>=4.12.0
requests>=2.31.0

# Utilitaires
python-dotenv>=1.0.0
pydantic>=2.0.0
```

### 4. .gitignore

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
dist/
*.egg-info/

# IDEs
.vscode/
.idea/
*.swp
*.swo

# Environnement
.env
.env.local

# Données (si trop volumineuses)
data/raw/*.pdf
data/raw/*.html
*.db
*.sqlite

# Modèles (si trop volumineux)
models/*.bin
models/*.safetensors

# Logs
*.log
logs/
```

### 5. evaluation/test_questions.json (Exemple)

```json
{
  "questions": [
    {
      "id": 1,
      "question": "Quelle est la saison de récolte du karité au Burkina Faso ?",
      "expected_answer": "La récolte du karité se fait généralement entre juin et septembre.",
      "category": "agriculture"
    },
    {
      "id": 2,
      "question": "...",
      "expected_answer": "...",
      "category": "..."
    }
  ]
}
```

## Commandes Git essentielles

```bash
# Initialiser le repository
git init

# Ajouter le remote
git remote add origin https://github.com/votre-username/votre-projet.git

# Premiers fichiers
git add .
git commit -m "Initial commit: Structure du projet"

# Créer branches pour organisation
git checkout -b feature/data-collection
git checkout -b feature/rag-system
git checkout -b feature/frontend

# Commits réguliers
git add .
git commit -m "Description claire du changement"
git push origin main
```

