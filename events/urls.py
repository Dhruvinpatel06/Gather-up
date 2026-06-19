from django.urls import path
from . import views

urlpatterns = [
    # Frontend Single Page Application
    path('', views.index, name='index'),

    # Authentication Endpoints
    path('api/auth/signup/', views.api_signup, name='api_signup'),
    path('api/auth/login/', views.api_login, name='api_login'),
    path('api/auth/logout/', views.api_logout, name='api_logout'),
    path('api/auth/user/', views.api_user, name='api_user'),

    # Event Management Endpoints
    path('api/events/', views.api_events, name='api_events'),
    path('api/events/create/', views.api_create_event, name='api_create_event'),
    path('api/events/<str:event_id>/', views.api_event_detail, name='api_event_detail'),
    path('api/events/<str:event_id>/registrations/', views.api_event_registrations, name='api_event_registrations'),
    path('api/events/<str:event_id>/delete/', views.api_delete_event, name='api_delete_event'),

    # Registration Endpoints
    path('api/registrations/register/', views.api_register_event, name='api_register_event'),
    path('api/registrations/my/', views.api_my_registrations, name='api_my_registrations'),
    path('api/registrations/cancel/', views.api_cancel_registration, name='api_cancel_registration'),
]
