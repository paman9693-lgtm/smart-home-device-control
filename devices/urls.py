from django.urls import path

from . import views

app_name = 'devices'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('device/<int:pk>/state/', views.set_device_state, name='set_device_state'),
]
