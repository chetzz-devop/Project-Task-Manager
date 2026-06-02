from django.contrib import admin
from django.urls import path, include
from .import views
urlpatterns = [
    path('projects/', views.viewpage, name='viewpage'),
    # urls.py
    path('addtask/<int:project_id>/', views.Addtask, name='addtask'),
    path('displayprojcet/', views.displayTaskProject, name='displayTaskProject'),
    path('editproject/<int:id>/', views.editproject, name='editproject'),
    path('delproject/<int:pk>/', views.Deleteproject.as_view(), name='Deleteproject'),
    path('edittask/<int:pk>/', views.updatetask.as_view(), name='updatetask'),
    path('deltask/<int:pk>/', views.Deletetask.as_view(), name='Deletetask'),



]
