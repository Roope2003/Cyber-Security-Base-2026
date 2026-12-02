from django.urls import path
from .views import homePageView, uploadView


urlpatterns = [
    path('', homePageView, name='home'),
    path('upload/',uploadView,name='upload'),
]
