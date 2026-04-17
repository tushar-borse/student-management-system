from django.urls import path 
from .views import home
from .views import about
from .views import test
from .views import tushar


urlpatterns=[
    path('', home),
    path('about/', about, name='about'),
    path('test/', test, name='test'),
    path('tushar/', tushar, name='tushar'),

] 