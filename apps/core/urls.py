from django.urls import path

from . import views

# Namespace for this app's URLs - lets us write {% url 'core:home' %} in templates
# without naming collisions when multiple apps have a 'home' URL
app_name = "core"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
]
