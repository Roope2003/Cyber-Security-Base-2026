from django.urls import path
from .views import homePageView, uploadView, imageView, deleteView
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', homePageView, name='home'),
    path('upload/',uploadView,name='upload'),
    path('login/', LoginView.as_view(template_name='pages/login.html')),
    path('logout/', LogoutView.as_view(next_page='/')),    
    path('image/<int:imageid>', imageView, name='image' ),
    path("delete/", deleteView, name="delete"),
]
