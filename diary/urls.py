from django.urls import path

from .views import (
    DiaryEntryCreateView,
    DiaryEntryDeleteView,
    DiaryEntryDetailView,
    DiaryEntryListView,
    DiaryEntryUpdateView,
    FavoriteEntriesView,
    greetings,
)

app_name = "diary"

urlpatterns = [
    path("", greetings, name="index"),
    path("entry/", DiaryEntryListView.as_view(), name="entry_list"),
    path("entry/<int:pk>/", DiaryEntryDetailView.as_view(), name="entry_detail"),
    path("favorites/", FavoriteEntriesView.as_view(), name="favorite_list"),
    path("create/", DiaryEntryCreateView.as_view(), name="entry_create"),
    path("update/<int:pk>/", DiaryEntryUpdateView.as_view(), name="entry_update"),
    path("delete/<int:pk>/", DiaryEntryDeleteView.as_view(), name="entry_delete"),
]
