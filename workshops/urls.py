from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.workshop_list, name="workshop_list"),
    path("workshop/<int:pk>/", views.workshop_detail, name="workshop_detail"),
    path("add/", views.add_workshop, name="add_workshop"),
    path("edit/<int:pk>/", views.edit_workshop, name="edit_workshop"),
    path("delete/<int:pk>/", views.delete_workshop, name="delete_workshop"),
    path("proposal/", views.submit_proposal, name="submit_proposal"),
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="workshops/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
]
