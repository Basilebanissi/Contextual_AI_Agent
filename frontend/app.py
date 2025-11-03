"""
Interface utilisateur Streamlit pour l'Assistant IA sur le Karité.
"""

import streamlit as st
import requests
from typing import Dict, List

# Configuration de la page
st.set_page_config(
    page_title="Assistant IA - Le Karité au Burkina Faso",
    page_icon="🌾",
    layout="wide"
)

# Titre de l'application
st.title("🌾 Assistant IA - Le Karité au Burkina Faso")
st.markdown("Posez vos questions sur la production, transformation et commercialisation du karité au Burkina Faso")

# Configuration de l'API
API_URL = st.sidebar.text_input(
    "URL de l'API",
    value="http://localhost:8000",
    help="URL du backend FastAPI"
)

# Sidebar avec informations
st.sidebar.markdown("### ℹ️ À propos")
st.sidebar.markdown("""
Cet assistant IA utilise un système RAG (Retrieval-Augmented Generation) 
100% open source pour répondre à vos questions sur le karité.

**Technologies utilisées :**
- Modèles d'embeddings open source
- Base de données vectorielle (ChromaDB)
- LLM open source
""")

# Zone de saisie de la question
question = st.text_input(
    "Posez votre question :",
    placeholder="Ex: Quelle est la saison de récolte du karité au Burkina Faso ?",
    key="question_input"
)

# Bouton pour envoyer la question
if st.button("Poser la question", type="primary"):
    if not question:
        st.warning("Veuillez entrer une question")
    else:
        with st.spinner("Recherche en cours..."):
            try:
                # Appel à l'API
                response = requests.post(
                    f"{API_URL}/query",
                    json={"question": question, "n_documents": 5},
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Afficher la réponse
                    st.markdown("### 💬 Réponse")
                    st.markdown(result.get("answer", "Aucune réponse générée"))
                    
                    # Afficher les sources
                    if result.get("sources"):
                        st.markdown("### 📚 Sources")
                        for i, source in enumerate(result.get("sources", []), 1):
                            st.markdown(f"{i}. {source}")
                    
                    # Afficher les documents pertinents (dans un expander)
                    if result.get("documents"):
                        with st.expander("📄 Documents utilisés (détails)"):
                            for i, doc in enumerate(result.get("documents", [])[:3], 1):
                                st.markdown(f"**Document {i}**")
                                st.markdown(f"*Source*: {doc.get('metadata', {}).get('source', 'Inconnu')}")
                                st.markdown(f"*Extrait*: {doc.get('content', '')[:200]}...")
                                st.divider()
                
                else:
                    st.error(f"Erreur API: {response.status_code} - {response.text}")
            
            except requests.exceptions.ConnectionError:
                st.error("❌ Impossible de se connecter à l'API. Assurez-vous que le backend est démarré.")
                st.info("Pour démarrer le backend: `uvicorn src.api:app --reload`")
            
            except Exception as e:
                st.error(f"Erreur: {str(e)}")

# Section d'exemples de questions
st.markdown("---")
st.markdown("### 💡 Exemples de questions")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    **Production**
    - Quelle est la saison de récolte du karité ?
    - Quelles sont les zones de production principales ?
    """)

with col2:
    st.markdown("""
    **Transformation**
    - Comment transformer le karité en beurre ?
    - Quelles sont les techniques traditionnelles ?
    """)

with col3:
    st.markdown("""
    **Commercialisation**
    - Quels sont les prix du karité ?
    - Où peut-on acheter du beurre de karité ?
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Assistant IA développé pour le Hackathon SN 2025</p>
    <p>100% Open Source</p>
</div>
""", unsafe_allow_html=True)

