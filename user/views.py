from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.views import View

from .forms import (
    SignUpForm,
    LoginForm,
    ProfileUpdateForm,
    PasswordChangeForm,
)


class SignUpView(View):
    def get(self, request):
        form = SignUpForm()

        return render(
            request,
            "users/signup.html",
            {"form": form}
        )

    def post(self, request):
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)

            # Passwordni hash qilib saqlash
            user.set_password(
                form.cleaned_data["password"]
            )

            user.save()

            # Registerdan keyin avtomatik login qilish
            login(request, user)

            return redirect("profile")

        return render(
            request,
            "users/signup.html",
            {"form": form}
        )


class LoginView(View):
    def get(self, request):
        form = LoginForm()

        return render(
            request,
            "users/login.html",
            {"form": form}
        )

    def post(self, request):
        form = LoginForm(request.POST)

        if form.is_valid():
            user = form.cleaned_data["user"]

            login(request, user)

            return redirect("profile")

        return render(
            request,
            "users/login.html",
            {"form": form}
        )


class LogoutView(LoginRequiredMixin, View):
    def post(self, request):
        logout(request)

        return redirect("login")


class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        return render(
            request,
            "users/profile.html",
            {"user": request.user}
        )


class ProfileUpdateView(LoginRequiredMixin, View):
    def get(self, request):
        form = ProfileUpdateForm(
            instance=request.user
        )

        return render(
            request,
            "users/profile_update.html",
            {"form": form}
        )

    def post(self, request):
        form = ProfileUpdateForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()

            return redirect("profile")

        return render(
            request,
            "users/profile_update.html",
            {"form": form}
        )


class PasswordChangeView(LoginRequiredMixin, View):
    def get(self, request):
        form = PasswordChangeForm(
            request.user
        )

        return render(
            request,
            "users/password_change.html",
            {"form": form}
        )

    def post(self, request):
        form = PasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():
            user = request.user

            user.set_password(
                form.cleaned_data["new_password"]
            )

            user.save()

            # Password o'zgargandan keyin
            # userni qayta login qilish
            login(request, user)

            return redirect("profile")

        return render(
            request,
            "users/password_change.html",
            {"form": form}
        )



        