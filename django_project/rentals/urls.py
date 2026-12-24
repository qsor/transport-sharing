from django.urls import path
from . import views

urlpatterns = [
    path('finish/<int:session_id>/', views.finish_rent, name='finish_rent'),
]
