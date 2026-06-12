from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.event_registration_view, name='event_registration'),
    path('register/success/', views.registration_success_view, name='registration_success'),
]