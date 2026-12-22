from django.urls import path

from theming.api import GetTheme

urlpatterns = [
    path("theme/<str:subdomain>", GetTheme.as_view(), name="v2_api_get_theme"),
]
