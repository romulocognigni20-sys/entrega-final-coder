from django.urls import path
from .views import registro
from django.urls import path
from .views import perfil, editar_perfil
from .views import logout_view
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('registro/', registro),
    path('perfil/', perfil),
    path('editar/', editar_perfil),
    path('logout/', logout_view, name='logout'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('login/', LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]