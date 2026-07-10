from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns=[
    path('',views.listTask, name='listTask'),
    path('add/', views.create_form, name ='create_form'),
    path('toggle/<int:task_id>/', views.toggle_status, name= "toggle_status"),
    path("delete/<int:task_id>/", views.delete_task, name ='delete_task'),
    path("edit/<int:task_id>/", views.edit_task, name="edit_task"),
    path("login/",auth_views.LoginView.as_view(template_name="login.html"),name="login"),
    path("logout/",auth_views.LogoutView.as_view(next_page="login"),name="logout"), 
    path("register/", views.register, name="register")

]