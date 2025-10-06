from django.urls import path
from . import views

urlpatterns = [
    path("", views.EventView.as_view()),
    path("confirmation", views.confirmation),
    path("participants/", views.ParticipantListView.as_view(), name="participants_list"),
    path("participants/<int:pk>/edit/", views.ParticpantUpdateView.as_view(), name="edit_participant"),
    path("participants/<int:pk>/delete/", views.ParticipantDeleteView.as_view(), name="delete_participant"),
]