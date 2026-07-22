from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),

    path(
        'photo/<int:id>/',
        views.photo_detail,
        name='photo_detail'
    ),

    path(
        'add/',
        views.add_photo,
        name='add_photo'
    ),

    path(
        'photo/<int:id>/edit/',
        views.edit_photo,
        name='edit_photo'
    ),

    path(
        'photo/<int:id>/delete/',
        views.delete_photo,
        name='delete_photo'
    ),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="gallery/login.html"
        ),
        name="login"
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="home"),
        name="logout"
    ),
    path(
        "register/",
        views.register,
        name="register"
    ),
]