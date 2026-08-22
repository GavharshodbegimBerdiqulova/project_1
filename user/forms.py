import re

from django import forms
from django.contrib.auth import authenticate

from .models import CustomUser


class SignUpForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Password"
    )

    password_confirm = forms.CharField(
        widget=forms.PasswordInput,
        label="Confirm password"
    )

    class Meta:
        model = CustomUser
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "password",
        ]

    def clean_username(self):
        username = self.cleaned_data["username"]

        if len(username) < 3:
            raise forms.ValidationError(
                "Username kamida 3 ta belgidan iborat bo'lishi kerak!"
            )

        if CustomUser.objects.filter(username=username).exists():
            raise forms.ValidationError(
                "Bu username allaqachon mavjud!"
            )

        return username

    def clean_email(self):
        email = self.cleaned_data["email"]

        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "Bu email allaqachon ro'yxatdan o'tgan!"
            )

        return email

    def clean_first_name(self):
        first_name = self.cleaned_data["first_name"]

        if len(first_name) < 2:
            raise forms.ValidationError(
                "Ism kamida 2 ta belgidan iborat bo'lishi kerak!"
            )

        if not first_name.isalpha():
            raise forms.ValidationError(
                "Ism faqat harflardan iborat bo'lishi kerak!"
            )

        return first_name

    def clean_last_name(self):
        last_name = self.cleaned_data["last_name"]

        if len(last_name) < 2:
            raise forms.ValidationError(
                "Familiya kamida 2 ta belgidan iborat bo'lishi kerak!"
            )

        if not last_name.isalpha():
            raise forms.ValidationError(
                "Familiya faqat harflardan iborat bo'lishi kerak!"
            )

        return last_name

    def clean_phone_number(self):
        phone = self.cleaned_data["phone_number"]

        if phone:
            allowed = "+0123456789 -()"

            if any(char not in allowed for char in phone):
                raise forms.ValidationError(
                    "Telefon raqam noto'g'ri kiritildi!"
                )

            digits = "".join(
                char for char in phone
                if char.isdigit()
            )

            if len(digits) < 9:
                raise forms.ValidationError(
                    "Telefon raqam kamida 9 ta raqamdan iborat bo'lishi kerak!"
                )

        return phone

    def clean_password(self):
        password = self.cleaned_data["password"]

        if len(password) < 8:
            raise forms.ValidationError(
                "Parol kamida 8 ta belgidan iborat bo'lishi kerak!"
            )

        if not re.search(r"[A-Z]", password):
            raise forms.ValidationError(
                "Parolda kamida 1 ta katta harf bo'lishi kerak!"
            )

        if not re.search(r"[a-z]", password):
            raise forms.ValidationError(
                "Parolda kamida 1 ta kichik harf bo'lishi kerak!"
            )

        if not re.search(r"\d", password):
            raise forms.ValidationError(
                "Parolda kamida 1 ta son bo'lishi kerak!"
            )

        return password

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password and password_confirm:
            if password != password_confirm:
                raise forms.ValidationError(
                    "Parollar bir xil emas!"
                )

        return cleaned_data


class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        label="Username"
    )

    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Password"
    )

    def clean(self):
        cleaned_data = super().clean()

        username = cleaned_data.get("username")
        password = cleaned_data.get("password")

        if username and password:
            user = authenticate(
                username=username,
                password=password
            )

            if user is None:
                raise forms.ValidationError(
                    "Username yoki password noto'g'ri!"
                )

            if not user.is_active:
                raise forms.ValidationError(
                    "Bu account aktiv emas!"
                )

            cleaned_data["user"] = user

        return cleaned_data


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = [
            "first_name",
            "last_name",
            "email",
            "phone_number",
        ]

    def clean_first_name(self):
        first_name = self.cleaned_data["first_name"]

        if len(first_name) < 2:
            raise forms.ValidationError(
                "Ism kamida 2 ta belgidan iborat bo'lishi kerak!"
            )

        if not first_name.isalpha():
            raise forms.ValidationError(
                "Ism faqat harflardan iborat bo'lishi kerak!"
            )

        return first_name

    def clean_last_name(self):
        last_name = self.cleaned_data["last_name"]

        if len(last_name) < 2:
            raise forms.ValidationError(
                "Familiya kamida 2 ta belgidan iborat bo'lishi kerak!"
            )

        if not last_name.isalpha():
            raise forms.ValidationError(
                "Familiya faqat harflardan iborat bo'lishi kerak!"
            )

        return last_name

    def clean_email(self):
        email = self.cleaned_data["email"]

        if CustomUser.objects.filter(
            email=email
        ).exclude(
            id=self.instance.id
        ).exists():
            raise forms.ValidationError(
                "Bu email boshqa userga tegishli!"
            )

        return email

    def clean_phone_number(self):
        phone = self.cleaned_data["phone_number"]

        if phone:
            allowed = "+0123456789 -()"

            if any(char not in allowed for char in phone):
                raise forms.ValidationError(
                    "Telefon raqam noto'g'ri kiritildi!"
                )

            digits = "".join(
                char for char in phone
                if char.isdigit()
            )

            if len(digits) < 9:
                raise forms.ValidationError(
                    "Telefon raqam kamida 9 ta raqamdan iborat bo'lishi kerak!"
                )

        return phone


class PasswordChangeForm(forms.Form):
    old_password = forms.CharField(
        widget=forms.PasswordInput,
        label="Old password"
    )

    new_password = forms.CharField(
        widget=forms.PasswordInput,
        label="New password"
    )

    new_password_confirm = forms.CharField(
        widget=forms.PasswordInput,
        label="Confirm new password"
    )

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_old_password(self):
        old_password = self.cleaned_data["old_password"]

        if not self.user.check_password(old_password):
            raise forms.ValidationError(
                "Eski parol noto'g'ri!"
            )

        return old_password

    def clean_new_password(self):
        new_password = self.cleaned_data["new_password"]

        if len(new_password) < 8:
            raise forms.ValidationError(
                "Yangi parol kamida 8 ta belgidan iborat bo'lishi kerak!"
            )

        if not re.search(r"[A-Z]", new_password):
            raise forms.ValidationError(
                "Yangi parolda kamida 1 ta katta harf bo'lishi kerak!"
            )

        if not re.search(r"[a-z]", new_password):
            raise forms.ValidationError(
                "Yangi parolda kamida 1 ta kichik harf bo'lishi kerak!"
            )

        if not re.search(r"\d", new_password):
            raise forms.ValidationError(
                "Yangi parolda kamida 1 ta son bo'lishi kerak!"
            )

        return new_password

    def clean(self):
        cleaned_data = super().clean()

        new_password = cleaned_data.get("new_password")
        new_password_confirm = cleaned_data.get(
            "new_password_confirm"
        )

        if new_password and new_password_confirm:
            if new_password != new_password_confirm:
                raise forms.ValidationError(
                    "Yangi parollar bir xil emas!"
                )

        return cleaned_data