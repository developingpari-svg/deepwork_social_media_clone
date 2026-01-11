from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                    # Home page showing all posts
    path('create/', views.create_post, name='create_post'), # Create a new post
    path('edit/<int:pk>/', views.edit_post, name='edit_post'), # Edit a post
    path('delete/<int:pk>/', views.delete_post, name='delete_post'), # Delete a post
]
