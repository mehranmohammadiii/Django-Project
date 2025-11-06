from django.urls import path
from . import views
from django.views.generic import TemplateView
from django.views.generic.base import RedirectView

app_name = 'blog'

urlpatterns = [
    path("", views.HomePageView.as_view(),name='index'),
    # path("go-to-django/",RedirectView.as_view(url="https://www.djangoproject.com/",),),
    path("go-to-django/",RedirectView.as_view(pattern_name='blog:index',),),
    path("go-to-django2/",views.TestRedirectView.as_view(),),



]