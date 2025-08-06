from app.db.mongo_clients import statute_collection

def search_statutes(user_query: str, limit: int = 5):
    query = {
        "$or": [
            {"Statute_Name": {"$regex": user_query, "$options": "i"}},
            {"Section": {"$regex": user_query, "$options": "i"}},
            {"Definition": {"$regex": user_query, "$options": "i"}},
            {"Statute_RAG_Content": {"$regex": user_query, "$options": "i"}},
        ]
    }

    results = list(statute_collection.find(query).limit(limit))
    return results
