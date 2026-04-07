#cambio de contraseña
from django.urls import path
from django.contrib.auth import views as auth_views

urlpatterns = [
    path(
        'password/',
        auth_views.PasswordChangeView.as_view(
            template_name='accounts/cambiar_password.html'
        ),
        name='cambiar_password'
    ),

    path(
        'password_done/',
        auth_views.PasswordChangeDoneView.as_view(
            template_name='accounts/cambiar_password_done.html'
        ),
        name='password_done'
    ),
]