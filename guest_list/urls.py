from django.urls import path
from . import views

urlpatterns = [
    path("new-guest/", views.GuestView.as_view(), name="new-guest"),
    path("guest-list/", views.GuestListView.as_view(), name="guest-list"),
    path("guest/<int:pk>/review/", views.GuestReview.as_view(), name="review")
]
