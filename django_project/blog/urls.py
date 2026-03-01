from django.urls import path
from . import views
from .views import (
    PostListView, PostDetailView, PostCreateView, 
    PostUpdateView, PostDeleteView, UserPostListView,
    CategoryListView
)


urlpatterns = [
    # Home and Posts
    path('', views.home, name='blog-home'),
    path('posts/', PostListView.as_view(), name='post-list'),
    path('user/<str:username>', UserPostListView.as_view(), name='user-posts'),
    
    # Post Detail, Create, Update, Delete
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('post/new/', PostCreateView.as_view(), name='post-create'),
    path('post/<int:pk>/update', PostUpdateView.as_view(), name='post-update'),
    path('post/<int:pk>/delete', PostDeleteView.as_view(), name='post-delete'),
    
    # Comments
    path('post/<int:pk>/comment/', views.comment_create, name='comment-create'),
    path('comment/<int:pk>/delete/', views.comment_delete, name='comment-delete'),
    
    # Likes
    path('post/<int:pk>/like/', views.like_post, name='like-post'),
    
    # Categories
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('category/<str:slug>/', views.category_posts, name='category-posts'),
    
    # Search
    path('search/', views.search, name='search'),
    
    # About
    path('about/', views.about, name='blog-about'),
]
