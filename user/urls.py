from django.urls import path

from .views import (
    SignUpView,
    LoginView,
    LogoutView,
    ProfileView,
    ProfileUpdateView,
    PasswordChangeView,
)


urlpatterns = [
    path(
        "signup/",
        SignUpView.as_view(),
        name="signup"
    ),

    path(
        "login/",
        LoginView.as_view(),
        name="login"
    ),

    path(
        "logout/",
        LogoutView.as_view(),
        name="logout"
    ),

    path(
        "profile/",
        ProfileView.as_view(),
        name="profile"
    ),

    path(
        "profile/update/",
        ProfileUpdateView.as_view(),
        name="profile-update"
    ),

    path(
        "password/change/",
        PasswordChangeView.as_view(),
        name="password-change"
    ),
]