from django.urls import include, path


urlpatterns = [
    path("", include("collective.urls")),
]