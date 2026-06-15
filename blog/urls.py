from django.urls import path
from . import views
from .views import register

urlpatterns = [
  path('', views.post_list , name='post_list'),
  path('create/', views.create_post, name='create_post'),
  path('<int:post_id>/', views.post_detail, name='post_detail'),
  path('<int:post_id>/edit/', views.edit_post, name='edit_post'),
  path('<int:post_id>/delete/', views.delete_post, name='delete_post'),
  path("register/", register, name="register"),
  path("login/", views.login_user, name="login"),
  path("logout/", views.logout_user, name="logout"),

  

] 