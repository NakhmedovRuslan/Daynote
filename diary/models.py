from django.db import models


class DiaryEntry(models.Model):
    """Модель записи в дневнике"""

    class Category(models.TextChoices):
        PERSONAL = "personal", "Личное"
        WORK = "work", "Работа"
        TRAVEL = "travel", "Путешествия"
        FAMILY = "family", "Семья"
        THOUGHTS = "thoughts", "Мысли"
        OTHER = "other", "Другое"

    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.PERSONAL,
        verbose_name="Категория",
    )

    title = models.CharField(max_length=150, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Содержимое")
    photo = models.ImageField(
        upload_to="diary_photo/", verbose_name="Фото", blank=True, null=True
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    is_favorite = models.BooleanField("Избранное", default=False)
    owner = models.ForeignKey(
        "users.CustomUser",
        on_delete=models.CASCADE,
        related_name="diary_entries",
        verbose_name="Автор",
    )

    class Meta:
        verbose_name = "Запись в дневнике"
        verbose_name_plural = "Записи в дневнике"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
