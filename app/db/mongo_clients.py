from pymongo import MongoClient # type: ignore

# Replace with your MongoDB connection string if different
client = MongoClient("mongodb://localhost:27017")

# Access the database and collection
db = client["lawgpt"]
statute_collection = db["statutes"]
