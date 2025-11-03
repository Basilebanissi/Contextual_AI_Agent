# 🌾 GUIDE DE DÉMARRAGE - DOMAINE : LE KARITÉ AU BURKINA FASO

## 🎯 Pourquoi le Karité ?

### ✅ Avantages de ce choix :
1. **Documentation très abondante** : Ministères, ONG, FAO, recherches scientifiques
2. **500+ documents facilement atteignables** : Rapports, guides, articles
3. **Sujet économique majeur** : Impact fort sur l'économie burkinabè
4. **Contenu technique riche** : Production → Transformation → Commercialisation
5. **Questions variées possibles** : Techniques, économiques, sociales, culturelles

---

## 📚 SOURCES DE DONNÉES À EXPLORER

### 1. Sources gouvernementales
- **Ministère de l'Agriculture et des Aménagements Hydrauliques**
  - Site web officiel
  - Rapports annuels
  - Guides techniques

### 2. Organisations internationales
- **FAO (Food and Agriculture Organization)**
  - Rapports sur le karité
  - Statistiques mondiales
  - Guides de production

- **IFAD (International Fund for Agricultural Development)**
  - Projets de développement
  - Études de cas

### 3. ONG et organisations de développement
- **Oxfam**
- **Action contre la Faim**
- **CARE International**
- **Projets de développement locaux**

### 4. Recherche scientifique
- **INERA (Institut de l'Environnement et de Recherches Agricoles)**
- Articles scientifiques sur le karité
- Thèses universitaires

### 5. Organisations professionnelles
- **Unions de productrices de karité**
- **Coopératives**
- Sites web d'organisations paysannes

### 6. Documentation en ligne
- Wikipedia (fr + en)
- Sites web spécialisés agriculture
- Blogs et articles de presse

---

## 📝 THÉMATIQUES À COUVRIR

### 1. Production du karité
- Zones de production au Burkina Faso
- Saison de récolte
- Techniques de cueillette
- Rendement et productivité
- Conditions climatiques optimales

### 2. Transformation traditionnelle
- Étapes de transformation
- Techniques de production du beurre
- Méthodes traditionnelles
- Outils utilisés
- Conservation

### 3. Transformation moderne
- Unités de transformation
- Technologies modernes
- Processus industriels
- Qualité et normes

### 4. Commercialisation
- Marchés locaux
- Exportation
- Prix et valorisation
- Chaîne de valeur
- Débouchés (cosmétique, alimentaire)

### 5. Impact économique et social
- Contribution à l'économie
- Emploi et revenus
- Rôle des femmes
- Coopératives et organisations

### 6. Aspects techniques
- Composition chimique
- Propriétés nutritionnelles
- Utilisations (alimentaire, cosmétique, médicinal)
- Conservation et stockage

### 7. Défis et opportunités
- Difficultés rencontrées
- Opportunités de développement
- Innovations
- Projets de recherche

---

## 🔍 QUESTIONS TYPES À PRÉPARER (20 questions pour l'évaluation)

### Questions techniques :
1. "Quelle est la saison de récolte du karité au Burkina Faso ?"
2. "Comment transformer le karité en beurre traditionnellement ?"
3. "Quelles sont les zones principales de production au Burkina Faso ?"
4. "Quel est le rendement moyen d'un arbre de karité ?"
5. "Quelles sont les étapes de transformation du karité ?"

### Questions économiques :
6. "Quel est le prix moyen du karité sur le marché burkinabè ?"
7. "Quels sont les principaux pays importateurs de karité burkinabè ?"
8. "Quelle est la contribution du karité à l'économie du Burkina Faso ?"
9. "Comment fonctionne la chaîne de valeur du karité ?"
10. "Quels sont les débouchés du karité transformé ?"

### Questions sociales :
11. "Quel est le rôle des femmes dans la production de karité ?"
12. "Comment fonctionnent les coopératives de productrices de karité ?"
13. "Quel est l'impact social de la production de karité ?"
14. "Quelles organisations soutiennent les productrices de karité ?"

### Questions pratiques :
15. "Où peut-on acheter du beurre de karité au Burkina Faso ?"
16. "Comment conserver le beurre de karité ?"
17. "Quelles sont les propriétés du beurre de karité ?"
18. "Quelles sont les utilisations du beurre de karité ?"
19. "Quels sont les avantages nutritionnels du karité ?"
20. "Quelles sont les normes de qualité pour le karité exporté ?"

---

## 🚀 PLAN D'ACTION IMMÉDIAT

### Semaine 1 : Collecte de données

**Jour 1-2 : Recherche initiale**
- [ ] Identifier les sites web clés (ministères, ONG, FAO)
- [ ] Créer une liste de sources potentielles
- [ ] Tester l'accessibilité des données

**Jour 3-5 : Collecte active**
- [ ] Web scraping de sites gouvernementaux
- [ ] Téléchargement de PDFs officiels
- [ ] Collecte d'articles et de rapports
- [ ] Compilation de données

**Jour 6-7 : Nettoyage et structuration**
- [ ] Nettoyer les données collectées
- [ ] Normaliser le format
- [ ] Créer `data/corpus.json`
- [ ] Créer `data/sources.txt`

### Objectif : Minimum 500 documents/articles/pages

---

## 📊 STRUCTURE DES DONNÉES

### Format `data/corpus.json` recommandé :

```json
{
  "documents": [
    {
      "id": 1,
      "title": "Guide de production du karité",
      "content": "...",
      "source": "Ministère de l'Agriculture",
      "url": "https://...",
      "category": "production",
      "date": "2024"
    }
  ]
}
```

### Catégories suggérées :
- `production` : Production du karité
- `transformation` : Transformation en beurre
- `commercialisation` : Marchés et ventes
- `economique` : Impact économique
- `social` : Aspect social
- `technique` : Informations techniques
- `nutrition` : Propriétés nutritionnelles

---

## 🛠️ OUTILS RECOMMANDÉS POUR LA COLLECTE

### Web Scraping (Open Source) :
- **BeautifulSoup** (Python) - Simple et efficace
- **Scrapy** (Python) - Plus puissant pour gros volumes
- **Selenium** (si JavaScript nécessaire)

### Téléchargement PDFs :
- **requests** (Python) - Pour télécharger
- **PyPDF2** ou **pypdf** - Pour extraire le texte

### APIs publiques :
- APIs gouvernementales (si disponibles)
- APIs de recherche (Google Scholar, etc.)

---

## ✅ CHECKLIST DE DÉMARRAGE

### Avant de commencer :
- [ ] Lire l'analyse des domaines (ANALYSE_DOMAINES.md)
- [ ] Valider le choix avec votre équipe
- [ ] Vérifier la disponibilité des données (test 30 min)

### Démarrage :
- [ ] Créer le repository GitHub
- [ ] Créer la structure de dossiers
- [ ] Installer les outils de collecte
- [ ] Commencer la recherche de sources
- [ ] Lancer la collecte de données

---

## 💡 CONSEILS

1. **Commencez large** : Collectez tout ce qui parle du karité
2. **Filtrez ensuite** : Gardez seulement ce qui est pertinent
3. **Documentez vos sources** : Important pour la crédibilité
4. **Respectez robots.txt** : Éthique du web scraping
5. **Vérifiez la qualité** : Préférez les sources officielles

---

## 📞 PROCHAINES ÉTAPES

Une fois les données collectées :
1. → Passer à l'Étape 3 : Système RAG (voir GUIDE_STEP_BY_STEP.md)
2. → Choisir les technologies open source
3. → Implémenter le pipeline

---

**Bon courage avec votre projet sur le Karité ! 🌾**

Si vous préférez un autre domaine, consultez ANALYSE_DOMAINES.md pour les autres options.

