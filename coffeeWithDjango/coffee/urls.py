from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path('', TemplateView.as_view(template_name='coffee/all_coffee.html'), name='all_coffee'),
]
