from django.urls import path
from csk.views import *
appname='something'

urlpatterns = [
    path('captain/',captain,name='captain'),
     path('vicecaptain/',vicecaptain,name='vicecaptain'),
    
]

