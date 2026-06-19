import os
import sys
import django

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'event_system.settings')
django.setup()

from django.contrib.auth.models import User
from events.db import get_db

def setup_all():
    print("Setting up database and mock data with India locations...")

    # 1. Create a default organizer/admin user
    admin_username = 'admin'
    admin_email = 'admin@example.com'
    admin_pass = 'admin123'
    
    user, created = User.objects.get_or_create(username=admin_username, defaults={'email': admin_email})
    if created:
        user.set_password(admin_pass)
        user.is_superuser = True
        user.is_staff = True
        user.save()
        print(f"Created default superuser/organizer account: '{admin_username}' with password '{admin_pass}'")
    else:
        print(f"Superuser account '{admin_username}' already exists.")

    # 2. Get MongoDB handle
    db = get_db()
    if db is None:
        print("ERROR: MongoDB database connection not available. Could not insert mock events.")
        return

    # 3. Clear existing events & registrations to start fresh
    db.events.delete_many({})
    db.registrations.delete_many({})
    print("Cleared existing events and registrations collections in MongoDB.")

    # 4. Insert mock events with Indian Locations
    mock_events = [
        {
            'title': 'India Tech Innovators Summit 2026',
            'description': 'Join leading technologists, developers, and industry visionaries to explore the next generation of AI, cloud architecture, and quantum computing. Features keynotes, interactive panel discussions, and developer networking zones.',
            'date': '2026-07-24',
            'time': '09:00',
            'location': 'KTPO Convention Centre, Bengaluru, Karnataka',
            'capacity': 250,
            'registered_count': 0,
            'organizer_id': user.id
        },
        {
            'title': 'Mumbai AI Developer Conference',
            'description': 'A hands-on technical workshop focused on building real-world projects using advanced Large Language Models, agentic frameworks, and retrieval-augmented generation. Learn from engineers working at the cutting edge of AI.',
            'date': '2026-08-12',
            'time': '10:00',
            'location': 'NESCO Exhibition Centre, Mumbai, Maharashtra',
            'capacity': 400,
            'registered_count': 0,
            'organizer_id': user.id
        },
        {
            'title': 'Delhi Design & UX Bootcamp',
            'description': 'Dive deep into modern visual design systems, micro-interactions, accessibility guidelines, and human-computer interface design. Perfect for designers, frontend engineers, and product managers who want to build products people love.',
            'date': '2026-09-05',
            'time': '14:00',
            'location': 'India Habitat Centre, New Delhi, Delhi',
            'capacity': 100,
            'registered_count': 0,
            'organizer_id': user.id
        },
        {
            'title': 'Hyderabad Web3 & Blockchain Hackathon',
            'description': 'A 48-hour competitive sprint to design and build novel smart contracts and decentralized applications on EVM networks. Over $50k in sponsor bounties, direct feedback from VC panels, and post-hackathon mentorship.',
            'date': '2026-10-16',
            'time': '18:00',
            'location': 'T-Hub, Hyderabad, Telangana',
            'capacity': 150,
            'registered_count': 0,
            'organizer_id': user.id
        }
    ]

    result = db.events.insert_many(mock_events)
    print(f"Successfully inserted {len(result.inserted_ids)} Indian mock events into MongoDB.")
    print("Database setup complete!")

if __name__ == '__main__':
    setup_all()
