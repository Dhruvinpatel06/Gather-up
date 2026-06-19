import os
from pymongo import MongoClient
import json
from bson import ObjectId

class MongoEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, ObjectId):
            return str(obj)
        return super().default(obj)

def show_database():
    client = MongoClient('mongodb://localhost:27017/')
    db = client['event_registration_db']
    
    print("==================================================")
    print("      DATABASE: event_registration_db")
    print("==================================================")
    
    # 1. Show Events Collection
    events = list(db.events.find())
    print(f"\n[COLLECTION: events] ({len(events)} documents)")
    print("--------------------------------------------------")
    if not events:
        print("[Empty]")
    for idx, event in enumerate(events, 1):
        print(f"Event #{idx}:")
        print(json.dumps(event, cls=MongoEncoder, indent=2))
        print("-" * 30)

    # 2. Show Registrations Collection
    regs = list(db.registrations.find())
    print(f"\n[COLLECTION: registrations] ({len(regs)} documents)")
    print("--------------------------------------------------")
    if not regs:
        print("[Empty] (Register for an event on the website to see tickets here!)")
    for idx, reg in enumerate(regs, 1):
        print(f"Registration #{idx}:")
        print(json.dumps(reg, cls=MongoEncoder, indent=2))
        print("-" * 30)

if __name__ == '__main__':
    show_database()
