from django.urls import path
from .views import PostListview, PostDetailview, PostCreateview, PostUpdateview, PostDeleteView  # Correct capital V
from . import views

urlpatterns = [
    path('', PostListview.as_view(), name='blog-home'),
    path('about/', views.about, name='blog-about'),
    path('post/<int:pk>/', PostDetailview.as_view(), name='post-detail'),
    path('post/new/', PostCreateview.as_view(), name='post-create'),
    path('post/<int:pk>/update', PostUpdateview.as_view(), name='post-update'),
    path('post/<int:pk>/delete', PostDeleteView.as_view(), name='post-delete'),  # <-- Fixed here
]

