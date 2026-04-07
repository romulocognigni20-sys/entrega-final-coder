from django.urls import path
from .views import PagesListView, PageDetailView, crear_page, editar_page, eliminar_page

urlpatterns = [
    path('', PagesListView.as_view(), name='pages'),
    path('<int:pk>/', PageDetailView.as_view(), name='page_detail'),
    path('crear/', crear_page, name='crear_page'),
    path('editar/<int:id>/', editar_page, name='editar_page'),
    path('eliminar/<int:id>/', eliminar_page, name='eliminar_page'),
]