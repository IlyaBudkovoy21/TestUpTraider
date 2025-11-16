from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
    path('about/history/', TemplateView.as_view(template_name='history.html'), name='history'),
    path('about/team/', TemplateView.as_view(template_name='team.html'), name='team'),
    path('services/', TemplateView.as_view(template_name='services.html'), name='services'),
    path('contacts/', TemplateView.as_view(template_name='contacts.html'), name='contacts'),
    path('rules/', TemplateView.as_view(template_name='rules.html'), name='rules'),
]