# Assistant conversationnel local avec Ollama

Assistant conversationnel développé en Python avec Streamlit. Il utilise un modèle
de langage (LLM) exécuté **localement** grâce à Ollama, sans API externe payante.
Projet réalisé par El Hadji Cheikh Oumar Faye dans le cadre du mini-projet Python LLM et Ollama.

**Nom :** El Hadji Cheikh Oumar Faye  
**Pseudo GitHub :** `elhadjicheikhouomarfaye-ctrl`

## Fonctionnalités

- Conversation avec un LLM local, avec plusieurs échanges successifs
- Historique conservé : le modèle se souvient du contexte de la conversation
- Choix du modèle parmi ceux installés dans Ollama
- Prompt système modifiable pour définir le comportement de l'assistant
- Réinitialisation de la conversation
- Gestion des erreurs (Ollama éteint, modèle introuvable, délai dépassé)

## Aperçu

![Interface de l'application](screenshots/interface.png)

## Le modèle utilisé : Llama 3.2 (3B)

| Caractéristique | Valeur |
|---|---|
| Éditeur | Meta |
| Architecture | Llama |
| Paramètres | 3,2 milliards |
| Fenêtre de contexte | 131 072 tokens |
| Dimension des embeddings | 3072 |
| Quantification | Q4_K_M (poids compressés en 4 bits) |
| Taille sur disque | environ 2 Go |
| Capacités | génération de texte, appel d'outils |
| Licence | Llama 3.2 Community License |

**Pourquoi ce choix ?** Llama 3.2 3B offre un bon équilibre entre performances
et consommation de ressources : il reste utilisable sur une machine modeste,
généralement sans carte graphique dédiée, tout en offrant un bon niveau de
compréhension du français pour sa taille. Son exécution locale permet aussi
de tester une application conversationnelle sans dépendre d'une API externe.

**Limites observées lors de mes tests :**
- Les exemples de code sont corrects, mais les résultats annotés en commentaire
  sont parfois faux (par exemple pour l'inversion de "Bonjour").
- Quelques fautes de français et des affirmations approximatives.
- Sans prompt système, il peut traduire une phrase au lieu d'y répondre :
  c'est ce qui justifie l'ajout d'un prompt système.

## Prérequis

- Python 3.10 ou plus récent
- [Ollama](https://ollama.com) installé et lancé
- Git

## Installation

```bash
git clone https://github.com/elhadjicheikhouomarfaye-ctrl/mini-projet-llm-ollama.git
cd mini-projet-llm-ollama
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux / macOS
pip install -r requirements.txt
ollama pull llama3.2
```

## Lancement

Vérifie qu'Ollama tourne, puis :

```bash
streamlit run app.py
```

L'application s'ouvre sur http://localhost:8501.

## Structure du projet

```
mini-projet-llm-ollama/
├── app.py            # Interface Streamlit
├── llm.py            # Communication avec l'API HTTP d'Ollama
├── config.py         # Paramètres (URL, modèle par défaut, prompt système)
├── requirements.txt
├── utils/
│   └── history.py    # Gestion de l'historique des échanges
└── screenshots/
```

## Fonctionnement

L'API d'Ollama n'a pas de mémoire : à chaque question, l'application renvoie
l'historique complet (messages `system`, `user` et `assistant`) à l'endpoint
`POST /api/chat`. L'historique est stocké dans `st.session_state`, la mémoire
de Streamlit entre deux interactions.

## Améliorations possibles

- Ajouter le streaming pour afficher progressivement les réponses du modèle.
- Ajouter un réglage de la température dans l'interface Streamlit.
- Permettre l'export de l'historique des conversations.
- Sauvegarder les conversations entre les sessions de l'application.