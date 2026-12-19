from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import CustomUserManager


class CustomUser(AbstractUser):
    username = None
    objects = CustomUserManager()

    email = models.EmailField("Электронная почта", unique=True, null=False, blank=False)
    first_name = models.CharField("Имя", max_length=100, null=False, blank=False)
    last_name = models.CharField("Фамилия", max_length=100, null=False, blank=False)
    birth_date = models.DateField("Дата рождения",null=False, blank=False)
    avatar = models.ImageField("Аватар", upload_to="avatars/", null=True, blank=True)
    is_banned = models.BooleanField("Заблокированный пользователь", default=False)
    email_verified = models.BooleanField("Подтвержденный email", default=False)
    date_register = models.DateTimeField("Дата регистрации", auto_now_add=True)
    token = models.CharField(
        max_length=100, verbose_name="Токен", blank=True, null=True
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name", "birth_date"]

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"