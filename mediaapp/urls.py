from django.urls import path
from . import views

app_name = 'mediaapp'

urlpatterns = [
    path('upload/', views.upload_file, name='upload'),
    path('delete/<int:pk>/', views.delete_file, name='delete'),
    path('', views.file_list, name='file_list'),
]
