from django.urls import path
from mart.views import *
app_names='mart'
urlpatterns=[
    
    path('mart/',mart,name='mart'),
    path('dummy/',dummy,name='dummy'),
    ]