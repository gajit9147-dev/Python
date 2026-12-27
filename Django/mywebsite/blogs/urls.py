from django.urls import path

from . import views

urlpatterns=[
    path('allpost', views.blogsposts)

]