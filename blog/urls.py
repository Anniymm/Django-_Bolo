from django.urls import path
from .views import (
    PostListView, PostDetailView,
    PostCreateView, PostUpdateView, PostDeleteView,
    CommentDeleteView,
)

app_name = 'blog'

urlpatterns = [
    path('',                         PostListView.as_view(),      name='post_list'),
    path('post/new/',                PostCreateView.as_view(),    name='post_create'),
    path('post/<int:pk>/',           PostDetailView.as_view(),    name='post_detail'),
    path('post/<int:pk>/edit/',      PostUpdateView.as_view(),    name='post_update'),
    path('post/<int:pk>/delete/',    PostDeleteView.as_view(),    name='post_delete'),
    path('comment/<int:pk>/delete/', CommentDeleteView.as_view(), name='comment_delete'),
]