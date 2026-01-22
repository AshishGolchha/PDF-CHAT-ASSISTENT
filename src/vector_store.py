from app.extensions import supabase
from src.gemini_client import get_embedding


def add_to_vector_db(pdf_id: str, user_id: str, chunks: list[str]):
    """
    Save chunks + embeddings into Supabase table: pdf_chunks
    """
    rows = []
    for chunk in chunks:
        emb = get_embedding(chunk)

        rows.append({
            "pdf_id": pdf_id,
            "user_id": user_id,
            "content": chunk,
            "embedding": emb
        })

    # bulk insert
    if rows:
        supabase.table("pdf_chunks").insert(rows).execute()


def search_in_vector_db(pdf_id: str, query: str, top_k: int = 6):
    """
    Search using Supabase RPC function: match_pdf_chunks
    Returns: [{text, similarity}]
    """
    query_emb = get_embedding(query)

    res = supabase.rpc("match_pdf_chunks", {
        "query_embedding": query_emb,
        "match_pdf_id": pdf_id,
        "match_count": top_k
    }).execute()

    results = []
    if res.data:
        for row in res.data:
            results.append({
                "text": row["content"],
                "similarity": row["similarity"]
            })

    return results
