from django.urls import path
from . import views

urlpatterns = [
    # path('greet/<str:name>', views.greet_user),
    path('greet/<str:name>/', views.greet),
    path('greet/', views.greet),
    path('datetime/', views.get_datetime)
]
