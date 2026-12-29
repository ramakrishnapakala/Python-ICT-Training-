from django.urls import path
from . views import *
urlpatterns = [
    path('',homepage,name='homepage'),
    path('students/',students,name='students')
]
