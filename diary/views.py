from datetime import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import DiaryEntryForm
from .models import DiaryEntry


class DiaryEntryListView(LoginRequiredMixin, ListView):
    """Контроллер просмотра списка записей в дневнике"""

    model = DiaryEntry
    template_name = "diary/entry_list.html"
    context_object_name = "entries"
    paginate_by = 3

    def get_queryset(self):
        queryset = DiaryEntry.objects.filter(owner=self.request.user)
        q = self.request.GET.get("q")
        if q:
            queryset = queryset.filter(title__icontains=q) | queryset.filter(
                content__icontains=q
            )
        ordering = self.request.GET.get("ordering") or "-created_at"
        return queryset.order_by(ordering)


class DiaryEntryDetailView(LoginRequiredMixin, DetailView):
    """Контроллер просмотра записи"""

    model = DiaryEntry
    template_name = "diary/entry_detail.html"
    context_object_name = "entry"

    def get_queryset(self):
        return DiaryEntry.objects.filter(owner=self.request.user)


class DiaryEntryCreateView(LoginRequiredMixin, CreateView):
    """Контроллер создания новой записи"""

    model = DiaryEntry
    form_class = DiaryEntryForm
    template_name = "diary/create.html"
    success_url = reverse_lazy("diary:entry_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class DiaryEntryUpdateView(LoginRequiredMixin, UpdateView):
    """Контроллер редактирования ранее созданной записи"""

    model = DiaryEntry
    form_class = DiaryEntryForm
    template_name = "diary/create.html"
    success_url = reverse_lazy("diary:entry_list")

    def get_queryset(self):
        return DiaryEntry.objects.filter(owner=self.request.user)


class DiaryEntryDeleteView(LoginRequiredMixin, DeleteView):
    """Контроллер удаления ранее созданной записи"""

    model = DiaryEntry
    template_name = "diary/entry_confirm_delete.html"
    success_url = reverse_lazy("diary:entry_list")

    def get_queryset(self):
        return DiaryEntry.objects.filter(owner=self.request.user)


class FavoriteEntriesView(LoginRequiredMixin, ListView):
    """Контроллер списка избранных записей"""

    model = DiaryEntry
    template_name = "diary/favorites.html"
    context_object_name = "entries"
    paginate_by = 3

    def get_queryset(self):
        return DiaryEntry.objects.filter(owner=self.request.user, is_favorite=True)


def greetings(request):
    """Функция приветствия пользователя в зависимости от времени суток"""
    hour = datetime.now().hour

    if 6 <= hour < 12:
        greeting = "Доброе утро!"
    elif 12 <= hour < 18:
        greeting = "Добрый день!"
    elif 18 <= hour < 23:
        greeting = "Добрый вечер!"
    else:
        greeting = "Доброй ночи!"

    if request.user.is_authenticated:
        entries = DiaryEntry.objects.filter(owner=request.user)
        total_entries = entries.count()
        favorites_count = entries.filter(is_favorite=True).count()
        last_entries = entries[:3]

    else:
        total_entries = 0
        favorites_count = 0
        last_entries = DiaryEntry.objects.none()

    context = {
        "greeting": greeting,
        "entries": last_entries,
        "total_entries": total_entries,
        "favorites_count": favorites_count,
    }

    return render(request, "diary/index.html", context)
