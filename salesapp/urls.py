from django.urls import path
from . import views

app_name = "salesapp"

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_page, name="login"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
]