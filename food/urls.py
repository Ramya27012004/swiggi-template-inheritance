from django.urls import path
from food.views import *
app_names='food'
urlpatterns=[

    path('food/',food,name='food'),
    path('dummy/',dummy,name='dummy'),
    ]