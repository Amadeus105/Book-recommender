# 📚 Book Recommendation System

A machine learning-powered book recommendation system built with Python, FastAPI, and React. It uses TF-IDF content-based filtering to recommend similar books, and Llama 3 (via Ollama) for natural language AI search.

---

## Demo
Search by title/author, click any book to get similar recommendations, or use the ✨ AI mode to describe what you want to read in plain English.

---

## Tech Stack
- **Frontend:** React 18, Vite, Tailwind CSS, Axios
- **Backend:** FastAPI, Uvicorn, SQLAlchemy, SQLite
- **ML:** scikit-learn (TF-IDF + Cosine Similarity)
- **AI:** Llama 3 via Ollama (runs locally, no API key needed)
- **Dataset:** [Kaggle Books Dataset](https://www.kaggle.com/datasets/abdallahwagih/books-dataset) — 6,800+ books

---

## How It Works
- **Click a book** → TF-IDF cosine similarity finds the most similar books based on title, author, genre, and description
- **Type a mood/query in AI mode** → Llama 3 reads the catalog and picks the best matches for your request

---

## Setup & Installation

### Prerequisites
- Python 3.11
- Node.js 18+
- [Ollama](https://ollama.com) installed and running

### 1. Clone the repo
```bash
git clone https://github.com/Amadeus105/Book-recommender.git
cd Book-recommender
```

### 2. Download the dataset
Download `books.csv` from [Kaggle](https://www.kaggle.com/datasets/abdallahwagih/books-dataset) and place it in the `data/` folder.

### 3. Set up the backend
```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r backend/requirements.txt
cd backend
python preprocess.py         # builds the database and similarity matrix
uvicorn main:app --reload --port 8000
```

### 4. Set up the frontend
```bash
cd frontend
npm install
npm run dev
```

### 5. Start Ollama
```bash
ollama pull llama3
ollama serve
```

Open http://localhost:5173 in your browser.

---

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/books` | List all books |
| GET | `/books/search?q=...` | Search by title, author, genre |
| GET | `/books/{id}` | Get a single book |
| GET | `/recommend/{id}` | Get similar books (TF-IDF) |
| POST | `/recommend/llm` | AI natural language recommendations |

API docs available at http://localhost:8000/docs

---

## Project Structure
```
book-recommender/
├── data/               ← Place books.csv here
├── backend/
│   ├── main.py         ← FastAPI app
│   ├── recommender.py  ← TF-IDF engine
│   ├── preprocess.py   ← Data cleaning + DB setup
│   ├── llm.py          ← Ollama integration
│   └── models.py       ← Database models
└── frontend/
    └── src/
        ├── App.jsx
        ├── api.js
        └── components/
```

---

## Notes
- `similarity_matrix.pkl` and `books.db` are not included in the repo — run `python preprocess.py` to generate them locally
- The AI search requires Ollama to be running in the background
- Llama 3 runs entirely on your local machine — no API key or internet connection needed for AI features
