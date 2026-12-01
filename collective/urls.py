from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("spaces/", views.spaces, name="spaces"),
    path("gatherings/", views.gatherings, name="gatherings"),
    path("roadmap/", views.roadmap, name="roadmap"),
    path("contact/", views.contact, name="contact"),
]