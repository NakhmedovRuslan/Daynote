from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    birth_date = forms.DateField(
        label="Дата рождения",
        input_formats=["%d.%m.%Y"],
        widget=forms.DateInput(
            format="%d.%m.%Y",
            attrs={
                "class": "form-control",
                "placeholder": "ДД.ММ.ГГГГ",
                "type": "text",
            },
        ),
    )

    class Meta:
        model = CustomUser
        fields = ("email", "first_name", "last_name", "birth_date", "avatar")

    def __init__(self, *args, **kwargs):
        """Форма для регистрации"""
        super(CustomUserCreationForm, self).__init__(*args, **kwargs)

        self.fields["email"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "email@example.com",
            }
        )
        self.fields["email"].help_text = (
            "После регистрации на указанный email будет направлено письмо с подтверждением"
        )

        self.fields["first_name"].widget.attrs.update(
            {
                "class": "form-control",
            }
        )

        self.fields["last_name"].widget.attrs.update(
            {
                "class": "form-control",
            }
        )

        self.fields["avatar"].widget.attrs.update({"class": "form-control"})

        self.fields["password1"].widget.attrs.update(
            {
                "class": "form-control"
            }
        )

        self.fields["password2"].widget.attrs.update(
            {
                "class": "form-control"
            }
        )
        self.fields["password2"].help_text = ""


class CustomAuthenticationForm(AuthenticationForm):
    """Форма для логина"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "Email"
        self.fields["username"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "email@example.com",
                "autofocus": True,
            }
        )
        self.fields["password"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "Пароль",
            }
        )

    def clean(self):
        """Проверка подтвержденной почты при логине"""
        cleaned_data = super().clean()

        user = CustomUser.objects.filter(
            email=cleaned_data.get("username")
        ).first()

        if user and not user.email_verified:
            raise forms.ValidationError(
                "Необходимо подтвердить электронную почту указанную при регистрации"
            )

        return cleaned_data



class CustomUserChangeForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ["first_name", "last_name", "birth_date", "avatar"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})