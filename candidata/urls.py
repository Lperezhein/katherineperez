from django.urls import path
from .views import home, ActividadListView, ActividadDetailView, PropuestaListView

app_name = 'candidata'

urlpatterns = [
    path('', home, name='home'),
    path('actividades/', ActividadListView.as_view(), name='actividad_list'),
    path('actividades/<int:pk>/', ActividadDetailView.as_view(), name='actividad_detail'),
    path('propuestas/', PropuestaListView.as_view(), name='propuesta_list'),
]