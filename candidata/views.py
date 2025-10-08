from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Actividad, Propuesta

def home(request):
    """Vista para la página de inicio."""
    return render(request, 'candidata/home.html')

class ActividadListView(ListView):
    """Vista para listar todas las actividades."""
    model = Actividad
    template_name = 'candidata/actividad_list.html'
    context_object_name = 'actividades'

class ActividadDetailView(DetailView):
    """Vista para mostrar el detalle de una actividad."""
    model = Actividad
    template_name = 'candidata/actividad_detail.html'
    context_object_name = 'actividad'

class PropuestaListView(ListView):
    """Vista para listar todas las propuestas."""
    model = Propuesta
    template_name = 'candidata/propuesta_list.html'
    context_object_name = 'propuestas'
