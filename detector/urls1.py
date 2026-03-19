from django.urls import path
from .views import home, accuracy_page

urlpatterns = [
    path("", home, name="home"),               # Home page
    path("accuracy/", accuracy_page, name="accuracy"),  # Accuracy page
]
