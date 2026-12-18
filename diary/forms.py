from django import forms
from .models import DiaryEntry
from django.core.exceptions import ValidationError




class DiaryEntryForm(forms.ModelForm):
    class Meta:
        model = DiaryEntry
        fields = ["category", "title", "content", "photo"]

    def clean_photo(self):
        """Проверка изображения, не более 5мб и расширение"""
        image = self.cleaned_data["photo"]

        if image and image.size > 5 * 1024 * 1024:
            raise ValidationError(
                "Размер изображения не должен превышать 5 МБ."
            )

        if image and image.content_type not in ["image/jpeg", "image/png"]:
            raise ValidationError(
                "Можно загружать только изображения в формате JPEG или PNG"
            )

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

