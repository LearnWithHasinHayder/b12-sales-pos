from django.urls import path
from . import views

app_name = 'mediaapp'

urlpatterns = [
    path('', views.file_list, name='file_list'), #mediaapp:file_list
    path('upload/', views.upload_file, name='upload'),#mediaapp:upload
    path('delete/<int:pk>/', views.delete_file, name='delete'),#mediaapp:delete
]
