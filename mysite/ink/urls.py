from django.urls import path

from .views import (
    HomeView,
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    AboutView,
    CustomLoginView,
    CustomLogoutView,
    register,
)

app_name = 'ink'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('writings/', PostListView.as_view(), name='post_list'),
    path('writings/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('writings/new/', PostCreateView.as_view(), name='post_create'),
    path('writings/<int:pk>/edit/', PostUpdateView.as_view(), name='post_edit'),
    path('writings/<int:pk>/delete/', PostDeleteView.as_view(), name='post_delete'),
    path('about/', AboutView.as_view(), name='about'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('register/', register, name='register'),
]
