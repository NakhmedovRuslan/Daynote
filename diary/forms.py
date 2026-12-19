
from django import forms
from .models import DiaryEntry
from django.core.exceptions import ValidationError


class DiaryEntryForm(forms.ModelForm):
    is_favorite = forms.BooleanField(
        label="Добавить в избранное",
        required=False,
    )

    class Meta:
        model = DiaryEntry
        fields = ["category", "title", "content", "photo", "is_favorite"]

    def clean_photo(self):
        """Проверка изображения, не более 5мб и расширение"""
        image = self.cleaned_data.get("photo")

        if image and hasattr(image, "content_type"):
            if image.content_type not in ["image/jpeg", "image/png"]:
                raise forms.ValidationError("Допустимы только JPG и PNG")

        if image and image.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Размер изображения не должен превышать 5 МБ")

        return image

    def __init__(self, *args, **kwargs):
        """Стилизация"""
        super(DiaryEntryForm, self).__init__(*args, **kwargs)

        self.fields["category"].widget.attrs.update({
            "class": "form-select"
        })

        self.fields["title"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Заголовок"
        })

        self.fields["content"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Содержимое"
        })

        self.fields["photo"].widget.attrs.update({
            "class": "form-control"
        })
