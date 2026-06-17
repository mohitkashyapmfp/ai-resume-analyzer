from pymongo import MongoClient

client = MongoClient(
    "mongodb://localhost:27017"
)

db = client["ai_resume_analyzer"]

resume_collection = db["resume_analysis"]