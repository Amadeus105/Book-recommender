import requests, json, re
from sqlalchemy.orm import Session
from models import Book

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL      = "llama3"

def recommend_via_llm(query: str, db: Session, n: int = 5):
    all_books = db.query(Book).all()
    catalog = "\n".join([
        f'{b.id}. "{b.title}" by {b.authors} | {b.categories} | Rating: {b.average_rating}'
        for b in all_books[:500]
    ])

    query_lower = query.lower()
    keywords = ["romance", "fiction", "thriller", "fantasy", "sci-fi",
                "mystery", "history", "self-help", "biography"]

    # Filter catalog to matching genre if keyword found in query
    filtered = all_books
    for kw in keywords:
        if kw in query_lower:
            filtered = [b for b in all_books if kw in (b.categories or "").lower()]
            if len(filtered) < 10:
                filtered = all_books  # fallback if too few results
            break

    catalog = "\n".join([
        f'{b.id}. "{b.title}" by {b.authors} | {b.categories} | Rating: {b.average_rating}'
        for b in filtered[:300]
    ])

    prompt = (
        f"You are a book recommendation engine. Your ONLY job is to return a JSON array of book IDs.\n"
        f"User request: \"{query}\"\n"
        f"Rules:\n"
        f"- Only pick books that STRONGLY match the user request\n"
        f"- If the user asks for romance, only pick books where categories contain romance\n"
        f"- If the user asks for a genre, ONLY pick books from that genre\n"
        f"- Return EXACTLY {n} book IDs\n"
        f"- Your entire response must be ONLY a JSON array like [12, 45, 99, 3, 77] — nothing else\n"
        f"- Do NOT explain, do NOT add text before or after the array\n\n"
        f"Book catalog:\n{catalog}"
    )

    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })

    data = response.json()

    if "response" in data:
        text = data["response"]
    elif "message" in data:
        text = data["message"]["content"]
    else:
        raise ValueError(f"Unexpected Ollama response: {data}")

    # Extract the array and clean it up
    match = re.search(r'\[[\d\s,]+\]', text)
    if not match:
        # Try broader match
        match = re.search(r'\[.*?\]', text, re.DOTALL)
    if not match:
        raise ValueError(f"No JSON array found in response: {text}")

    raw = match.group()
    # Remove trailing commas before closing bracket (e.g. [1, 2, 3,] → [1, 2, 3])
    raw = re.sub(r',\s*\]', ']', raw)
    # Remove any non-numeric characters except brackets and commas
    raw = re.sub(r'[^\d,\[\]]', '', raw)

    ids = json.loads(raw)
    ids = [i for i in ids if i]  # remove any zeros or empty values
    return db.query(Book).filter(Book.id.in_(ids)).all()