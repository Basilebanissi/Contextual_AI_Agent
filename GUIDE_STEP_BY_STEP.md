# 🚀 GUIDE ÉTAPE PAR ÉTAPE - HACKATHON SN 2025

## 📋 INFORMATIONS GÉNÉRALES

- **Organisateur** : MTDPCE
- **Objectif** : Présélectionner les équipes pour le Hackathon Final
- **Taille équipe** : 3 personnes maximum (participation des filles encouragée)
- **Deadline** : **05 novembre 2025** ⚠️
- **Challenge** : "Assistant IA Contextuel 100% Open Source"

---

## 🎯 LE CHALLENGE EN UN COUP D'ŒIL

Vous devez développer un **système d'IA** qui répond à des questions en utilisant **EXCLUSIVEMENT des technologies open source** sur **un sujet burkinabè** de votre choix.

---

## ✅ ÉTAPE 1 : CHOISIR VOTRE DOMAINE (Semaine 1)

### Action à faire :
Sélectionnez un sujet burkinabè documentable parmi :

- 🌾 **Agriculture** (karité, coton, mil)
- 🏥 **Santé** (maladies tropicales, plantes médicinales)
- 📚 **Éducation** (système, formations)
- 🎨 **Culture** (artisanat, musique, traditions)
- 💼 **Entrepreneuriat** (création d'entreprise, fiscalité)
- 🏛️ **Administration** (procédures administratives)
- 🗺️ **Tourisme** (sites touristiques, patrimoine)

### Critères de sélection :
- ✅ Information accessible en ligne
- ✅ Pertinence locale (Burkina Faso)
- ✅ Suffisamment de contenu disponible (minimum 500 documents)

### Livrable :
- [ ] Document de 1 page justifiant votre choix de domaine

---

## 📊 ÉTAPE 2 : COLLECTER LES DONNÉES (Semaines 1-2)

### Objectif :
Collecter **minimum 500 documents/articles/pages web** sur votre sujet

### Méthodes autorisées :
- ✅ **Web scraping** (respecter robots.txt)
- ✅ Téléchargement de PDFs officiels
- ✅ APIs publiques
- ✅ Compilation manuelle
- ✅ Nettoyage et normalisation des données

### Livrables à créer :
1. **`data/corpus.json`** : Corpus de données structuré
2. **`data/sources.txt`** : Liste des sources utilisées

### Checklist :
- [ ] Collecter au moins 500 documents
- [ ] Nettoyer les données (supprimer doublons, normaliser le format)
- [ ] Documenter toutes les sources
- [ ] Créer le fichier `data/corpus.json`
- [ ] Créer le fichier `data/sources.txt`

---

## 🤖 ÉTAPE 3 : SYSTÈME RAG - 100% OPEN SOURCE (Semaines 2-3)

Vous devez intégrer **3 composants essentiels**, tous open source :

### A. Modèle d'Embeddings (Transformation texte → vecteurs)

**Critères à rechercher :**
- ✅ Open source avec licence libre
- ✅ Multilingue (support français)
- ✅ Léger (pour fonctionner en local)
- ✅ Bien documenté

**Suggestions à explorer :**
- Sentence-BERT (SBERT)
- Multilingual-E5
- LaBSE
- CamemBERT

### B. Base de Données Vectorielle

**Critères :**
- ✅ 100% open source
- ✅ Installation locale possible
- ✅ Recherche par similarité efficace
- ✅ Indexation rapide

**Suggestions :**
- **Chroma** (recommandé pour débutants)
- **FAISS** (Facebook AI Similarity Search)
- **Weaviate** (open source)
- **Milvus** (plus complexe mais puissant)
- **Qdrant** (performant)

### C. Grand Modèle de Langage (LLM)

**Critères :**
- ✅ Open source
- ✅ Exécutable localement OU via API gratuite
- ✅ Bonne performance en français
- ✅ Licence libre

**Suggestions :**
- **Llama 2/3** (Meta) - via Hugging Face
- **Mistral AI** (modèles open source)
- **Zephyr** (Hugging Face)
- **Falcon** (Technology Innovation Institute)

**Pipeline RAG :**
```
Question → Embeddings → Recherche vectorielle → Documents pertinents → LLM → Réponse + Sources
```

### Checklist :
- [ ] Choisir et installer le modèle d'embeddings
- [ ] Choisir et installer la base de données vectorielle
- [ ] Indexer les documents dans la base vectorielle
- [ ] Choisir et configurer le LLM
- [ ] Implémenter le pipeline RAG complet
- [ ] Tester le système end-to-end

---

## 💻 ÉTAPE 4 : INTERFACE UTILISABLE (Semaine 3)

### Backend API (choisir un) :
- ✅ **FastAPI** (recommandé - moderne et rapide)
- ✅ Flask

### Frontend (choisir un) :
- ✅ **Streamlit** (recommandé - très simple)
- ✅ **Gradio** (excellent pour prototypes IA)
- ✅ HTML/CSS/JS vanilla

### Bonus points :
- [ ] Déploiement en ligne (Railway, Render, HuggingFace Spaces)
- [ ] Interface responsive et moderne

### Checklist :
- [ ] Créer l'API backend avec endpoints clairs
- [ ] Développer l'interface frontend
- [ ] Connecter frontend et backend
- [ ] Tester l'interface utilisateur
- [ ] (Bonus) Déployer en ligne

---

## 📈 ÉTAPE 5 : ÉVALUATION DU SYSTÈME (Semaine 3-4)

### Dataset de test :
Créer **20 questions** avec réponses attendues sur votre sujet

### Métriques à calculer :
- ✅ **Précision Retrieval** : % de documents pertinents retournés
- ✅ **Pertinence Réponse** : Score /5 pour chaque réponse
- ✅ **Temps de Réponse** : Temps moyen de traitement

### Livrables :
- [ ] Fichier `evaluation/test_questions.json`
- [ ] Fichier `evaluation/results.json`
- [ ] Document `evaluation/analysis.md` avec analyse des résultats

### Checklist :
- [ ] Créer 20 questions de test
- [ ] Tester le système avec ces questions
- [ ] Calculer les métriques
- [ ] Analyser les résultats
- [ ] Documenter les améliorations possibles

---

## 📦 ÉTAPE 6 : LIVRABLES FINAUX (Semaine 4)

### Structure du Repository GitHub :

```
votre-projet/
├── README.md              # Obligatoire (2 pages max)
├── LICENSE                # OBLIGATOIRE (MIT ou Apache 2.0)
├── requirements.txt       # Dépendances Python
├── data/
│   ├── corpus.json        # Corpus de données
│   └── sources.txt        # Sources des données
├── src/
│   ├── rag_system.py      # Code RAG principal
│   └── api.py             # API backend
├── frontend/
│   └── ...                # Interface utilisateur
└── evaluation/
    ├── test_questions.json
    ├── results.json
    └── analysis.md
```

### README.md obligatoire doit contenir :

1. **Sujet choisi et justification**
2. **Architecture technique** (schéma recommandé)
3. **Technologies open source utilisées** (avec liens vers licences)
4. **Instructions d'installation**
5. **Résultats d'évaluation**

### Checklist :
- [ ] Repository GitHub PUBLIC créé
- [ ] Structure de dossiers complète
- [ ] README.md détaillé (2 pages max)
- [ ] LICENSE file (MIT ou Apache 2.0)
- [ ] requirements.txt complet
- [ ] Code commenté et propre
- [ ] Commits Git progressifs et clairs

---

## 📊 GRILLE D'ÉVALUATION (100 points)

### Points principaux :
- **Qualité données** (collecte + nettoyage) : **20 pts**
- **Système RAG** (embeddings + recherche + génération) : **35 pts**
- **Interface utilisateur** (fonctionnelle + design) : **10 pts**
- **Évaluation** (tests + métriques + analyse) : **15 pts**
- **Documentation** (README + code commenté) : **10 pts**
- **Respect 100% open source** : **5 pts**
- **Créativité** : **5 pts**

### Bonus :
- ✅ Déployé en ligne : **+5 pts**
- ✅ Vidéo démo : **+5 pts**
- ✅ Tests automatisés : **+3 pts**
- ✅ Support multilingue (français + langue locale) : **+5 pts**

---

## ✅ RÈGLES IMPORTANTES

### ✅ AUTORISÉ ET ENCOURAGÉ :
- ChatGPT, Claude, Copilot comme assistants de développement
- **TOUTES** bibliothèques/frameworks OPEN SOURCE
- Modèles IA open source (Llama, Mistral, BERT, etc.)
- Outils de développement open source
- APIs gratuites avec limites documentées

### ⚠️ OBLIGATOIRE :
- **PRIVILÉGIER L'OPEN SOURCE** dans TOUS vos choix
- Documenter chaque technologie (nom + licence + lien)
- Fichier LICENSE dans votre repo
- Comprendre CHAQUE ligne de code
- Commits Git progressifs
- Respecter les licences des outils utilisés

### ❌ INTERDIT :
- APIs propriétaires payantes sans alternative open source
- Plagiat de projets existants
- Code non compris (copier-coller aveugle)
- Masquer l'usage de solutions propriétaires
- Oublier de citer les licences

---

## 🎤 PRÉSENTATION & ENTRETIEN TECHNIQUE (ÉLIMINATOIRE)

**10 minutes par équipe :**

1. **Expliquez votre pipeline RAG** (3 min)
2. **Pourquoi ces technologies open source ?** (2 min)
3. **Expliquez cette fonction de votre code** (3 min)
4. **Modifiez ce paramètre en direct** (2 min)

⚠️ **Attention** : Incapacité à expliquer = **DISQUALIFICATION**

### Préparation :
- [ ] Préparer une présentation claire du pipeline
- [ ] Être capable d'expliquer chaque choix technologique
- [ ] Connaître votre code par cœur
- [ ] S'entraîner à modifier le code en direct

---

## 🎯 STRATÉGIE GAGNANTE

1. ✅ **Commencez simple** : Pipeline basique fonctionnel d'abord
2. ✅ **Documentez pendant le développement** : Ne pas attendre la fin
3. ✅ **Testez en continu** : Vérifier à chaque étape
4. ✅ **Commits Git réguliers** : Montrer la progression

---

## ⚠️ PIÈGES À ÉVITER

- ❌ Sujet trop large (restez focalisé)
- ❌ Sur-ingénierie (simplicité d'abord)
- ❌ Pas de LICENSE file (obligatoire !)
- ❌ Documentation absente (critique pour l'évaluation)

---

## 🌟 POURQUOI L'OPEN SOURCE ?

- **Souveraineté technologique** : Vous contrôlez votre code
- **Apprentissage** : Accès au code source
- **Pérennité** : Pas de dépendance à des services payants
- **Transparence** : Reproductibilité scientifique
- **Communauté** : Contribution au bien commun

---

## 📅 TIMELINE RECOMMANDÉE

### Semaine 1 :
- Choix du domaine
- Début de collecte de données

### Semaine 2 :
- Fin de collecte de données
- Début implémentation RAG

### Semaine 3 :
- Finalisation système RAG
- Développement interface
- Début évaluation

### Semaine 4 :
- Finalisation évaluation
- Documentation complète
- Préparation présentation

---

## 🚀 COMMENCER MAINTENANT

1. **Réunissez votre équipe** (max 3 personnes)
2. **Choisissez votre domaine** (Agriculture, Santé, Éducation, etc.)
3. **Créez votre repository GitHub** (public)
4. **Suivez ce guide étape par étape**

---

**Bonne chance à tous ! Que le meilleur système open source gagne ! 🏆**

