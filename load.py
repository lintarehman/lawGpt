import json
from app.db.mongo_clients import statute_collection

# Step 1: Load raw data
with open("data/Copy.statutues_09-july-2025.JSON", "r", encoding="utf-8") as f:
    raw_data = json.load(f)

# Step 2: Remove MongoDB export-style _id fields
cleaned_data = []
for record in raw_data:
    if "_id" in record and isinstance(record["_id"], dict) and "$oid" in record["_id"]:
        del record["_id"]
    cleaned_data.append(record)

# Step 3: Optional: Clear old data
statute_collection.delete_many({})

# Step 4: Insert cleaned data
statute_collection.insert_many(cleaned_data)

print(f"✅ Successfully inserted {len(cleaned_data)} statutes into MongoDB.")
