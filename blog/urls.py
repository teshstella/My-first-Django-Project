from django.urls import path
from . import views

#register our view action as routes
urlpatterns = [
    #root route
    path("", views.home, name="home")
]
