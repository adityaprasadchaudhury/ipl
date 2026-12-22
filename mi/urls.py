from django.urls import path
from mi.views import *
appname='something'

urlpatterns = [
    path('captain/',captain,name='captain'),
     path('vicecaptain/',vicecaptain,name='vicecaptain'),
    
]
