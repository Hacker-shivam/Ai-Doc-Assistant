from django.urls import path
from . import views

app_name = "assistant"

urlpatterns = [
    path("", views.home, name="index"),
    path("predict/", views.predict_disease, name="predict"),
]
