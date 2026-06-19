import json
import datetime
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from bson import ObjectId
from .db import get_db

# Helper to serialize MongoDB documents to JSON
def serialize_mongo_doc(doc):
    if not doc:
        return None
    doc_copy = doc.copy()
    if '_id' in doc_copy:
        doc_copy['_id'] = str(doc_copy['_id'])
    return doc_copy

def serialize_mongo_docs(docs):
    return [serialize_mongo_doc(doc) for doc in docs]

# Render the frontend Single Page Application (SPA)
def index(request):
    return render(request, 'index.html')

# --- USER AUTHENTICATION API ENDPOINTS ---

@csrf_exempt
def api_signup(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        data = json.loads(request.body)
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')

        if not username or not email or not password:
            return JsonResponse({'error': 'All fields (username, email, password) are required'}, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({'error': 'Username already exists'}, status=400)

        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        # Automatically log in the user
        login(request, user)
        return JsonResponse({
            'message': 'Signup successful',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'is_admin': False
            }
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def api_login(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return JsonResponse({'error': 'Username and password are required'}, status=400)

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return JsonResponse({
                'message': 'Login successful',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'is_admin': user.is_staff or user.is_superuser
                }
            })
        else:
            return JsonResponse({'error': 'Invalid username or password'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def api_logout(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    logout(request)
    return JsonResponse({'message': 'Logged out successfully'})

def api_user(request):
    if request.user.is_authenticated:
        return JsonResponse({
            'authenticated': True,
            'user': {
                'id': request.user.id,
                'username': request.user.username,
                'email': request.user.email,
                'is_admin': request.user.is_staff or request.user.is_superuser
            }
        })
    else:
        return JsonResponse({'authenticated': False})

# --- EVENT API ENDPOINTS ---

def api_events(request):
    db = get_db()
    if db is None:
        return JsonResponse({'error': 'Database connection unavailable'}, status=500)
    try:
        events = list(db.events.find())
        return JsonResponse({'events': serialize_mongo_docs(events)})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def api_event_detail(request, event_id):
    db = get_db()
    if db is None:
        return JsonResponse({'error': 'Database connection unavailable'}, status=500)
    try:
        if not ObjectId.is_valid(event_id):
            return JsonResponse({'error': 'Invalid Event ID format'}, status=400)
        
        event = db.events.find_one({'_id': ObjectId(event_id)})
        if not event:
            return JsonResponse({'error': 'Event not found'}, status=404)
        return JsonResponse({'event': serialize_mongo_doc(event)})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def api_create_event(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
        
    db = get_db()
    if db is None:
        return JsonResponse({'error': 'Database connection unavailable'}, status=500)
        
    try:
        data = json.loads(request.body)
        title = data.get('title')
        description = data.get('description', '')
        date = data.get('date')
        time = data.get('time')
        location = data.get('location')
        capacity = data.get('capacity', 100)

        if not title or not date or not time or not location:
            return JsonResponse({'error': 'Title, date, time, and location are required'}, status=400)

        event_doc = {
            'title': title,
            'description': description,
            'date': date,
            'time': time,
            'location': location,
            'capacity': int(capacity),
            'registered_count': 0,
            'organizer_id': request.user.id
        }

        result = db.events.insert_one(event_doc)
        event_doc['_id'] = str(result.inserted_id)
        
        return JsonResponse({
            'message': 'Event created successfully',
            'event': event_doc
        }, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

# --- REGISTRATION API ENDPOINTS ---

@csrf_exempt
def api_register_event(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
        
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
        
    db = get_db()
    if db is None:
        return JsonResponse({'error': 'Database connection unavailable'}, status=500)
        
    try:
        data = json.loads(request.body)
        event_id = data.get('event_id')
        
        if not event_id or not ObjectId.is_valid(event_id):
            return JsonResponse({'error': 'Valid event_id is required'}, status=400)
            
        # 1. Fetch Event
        event = db.events.find_one({'_id': ObjectId(event_id)})
        if not event:
            return JsonResponse({'error': 'Event not found'}, status=404)
            
        # 2. Check if capacity exceeded
        if event.get('registered_count', 0) >= event.get('capacity', 0):
            return JsonResponse({'error': 'Event is already fully booked'}, status=400)
            
        # 3. Check if user is already registered and status is active
        existing_reg = db.registrations.find_one({
            'user_id': request.user.id,
            'event_id': event_id,
            'status': 'active'
        })
        if existing_reg:
            return JsonResponse({'error': 'You are already registered for this event'}, status=400)
            
        # 4. Insert registration document
        reg_doc = {
            'user_id': request.user.id,
            'event_id': event_id,
            'registered_at': datetime.datetime.utcnow().isoformat(),
            'status': 'active'
        }
        db.registrations.insert_one(reg_doc)
        
        # 5. Increment event registration count
        db.events.update_one(
            {'_id': ObjectId(event_id)},
            {'$inc': {'registered_count': 1}}
        )
        
        return JsonResponse({'message': 'Successfully registered for event'}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def api_my_registrations(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
        
    db = get_db()
    if db is None:
        return JsonResponse({'error': 'Database connection unavailable'}, status=500)
        
    try:
        # Get active registrations for current user
        registrations = list(db.registrations.find({
            'user_id': request.user.id,
            'status': 'active'
        }))
        
        joined_registrations = []
        for reg in registrations:
            reg_serialized = serialize_mongo_doc(reg)
            event_id = reg.get('event_id')
            if ObjectId.is_valid(event_id):
                # Fetch related event details
                event = db.events.find_one({'_id': ObjectId(event_id)})
                reg_serialized['event'] = serialize_mongo_doc(event)
            else:
                reg_serialized['event'] = None
            joined_registrations.append(reg_serialized)
            
        return JsonResponse({'registrations': joined_registrations})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def api_cancel_registration(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
        
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
        
    db = get_db()
    if db is None:
        return JsonResponse({'error': 'Database connection unavailable'}, status=500)
        
    try:
        data = json.loads(request.body)
        registration_id = data.get('registration_id')
        
        if not registration_id or not ObjectId.is_valid(registration_id):
            return JsonResponse({'error': 'Valid registration_id is required'}, status=400)
            
        # 1. Fetch registration
        reg = db.registrations.find_one({'_id': ObjectId(registration_id)})
        if not reg:
            return JsonResponse({'error': 'Registration not found'}, status=404)
            
        # 2. Verify ownership
        if reg.get('user_id') != request.user.id:
            return JsonResponse({'error': 'Unauthorized to cancel this registration'}, status=403)
            
        if reg.get('status') == 'cancelled':
            return JsonResponse({'error': 'Registration is already cancelled'}, status=400)
            
        # 3. Mark as cancelled
        db.registrations.update_one(
            {'_id': ObjectId(registration_id)},
            {'$set': {'status': 'cancelled'}}
        )
        
        # 4. Decrement event registration count
        event_id = reg.get('event_id')
        if ObjectId.is_valid(event_id):
            db.events.update_one(
                {'_id': ObjectId(event_id)},
                {'$inc': {'registered_count': -1}}
            )
            
        return JsonResponse({'message': 'Registration cancelled successfully'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


# --- ADMIN / ORGANIZER ONLY API ENDPOINTS ---

def api_event_registrations(request, event_id):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    if not (request.user.is_staff or request.user.is_superuser):
        return JsonResponse({'error': 'Permission denied'}, status=403)
        
    db = get_db()
    if db is None:
        return JsonResponse({'error': 'Database connection unavailable'}, status=500)
        
    try:
        if not ObjectId.is_valid(event_id):
            return JsonResponse({'error': 'Invalid Event ID format'}, status=400)
            
        # Verify event exists
        event = db.events.find_one({'_id': ObjectId(event_id)})
        if not event:
            return JsonResponse({'error': 'Event not found'}, status=404)
            
        # Get all registrations for this event
        registrations = list(db.registrations.find({
            'event_id': event_id,
            'status': 'active'
        }))
        
        # Populate registrations with user details
        reg_list = []
        for reg in registrations:
            reg_serialized = serialize_mongo_doc(reg)
            user_id = reg.get('user_id')
            try:
                user = User.objects.get(id=user_id)
                reg_serialized['user'] = {
                    'username': user.username,
                    'email': user.email
                }
            except User.DoesNotExist:
                reg_serialized['user'] = {
                    'username': 'Unknown User',
                    'email': 'unknown@example.com'
                }
            reg_list.append(reg_serialized)
            
        return JsonResponse({'registrations': reg_list})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def api_delete_event(request, event_id):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
        
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
        
    if not (request.user.is_staff or request.user.is_superuser):
        return JsonResponse({'error': 'Permission denied'}, status=403)
        
    db = get_db()
    if db is None:
        return JsonResponse({'error': 'Database connection unavailable'}, status=500)
        
    try:
        if not ObjectId.is_valid(event_id):
            return JsonResponse({'error': 'Invalid Event ID format'}, status=400)
            
        # Delete event
        result = db.events.delete_one({'_id': ObjectId(event_id)})
        if result.deleted_count == 0:
            return JsonResponse({'error': 'Event not found'}, status=404)
            
        # Delete/Cancel all registrations for this event
        db.registrations.delete_many({'event_id': event_id})
        
        return JsonResponse({'message': 'Event and associated registrations deleted successfully'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

