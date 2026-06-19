import sys
from pymongo import MongoClient
from django.conf import settings

# MongoDB connection configuration
MONGO_URI = getattr(settings, 'MONGO_URI', 'mongodb://localhost:27017/')
DB_NAME = getattr(settings, 'MONGO_DB_NAME', 'event_registration_db')

try:
    # Set a short timeout of 2 seconds for initial connection check
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
    # Trigger a call to check if MongoDB is alive
    client.server_info()
    db = client[DB_NAME]
    print(f"Successfully connected to MongoDB database: {DB_NAME}")
except Exception as e:
    print(f"WARNING: Could not connect to MongoDB at {MONGO_URI}. Ensure MongoDB is running. Error: {e}", file=sys.stderr)
    db = None

def get_db():
    """
    Returns the MongoDB database instance.
    """
    return db
