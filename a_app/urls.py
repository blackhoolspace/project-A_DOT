"""
URL configuration for a_dot project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index, name='index'),
    path('', views.about, name='about'),
    path('log', views.logu, name='login'),
    path('for', views.forgot, name='forgot'),
    path('car', views.cart, name='cart'),
    path('sho', views.shop, name='shop'),
    path('res', views.reset, name='reset'),
    path('reg', views.register, name='register'),
    path('blo', views.blog, name='blog'),
    path('sin', views.product, name='single_product'),
    path('con', views.contact, name='contact'),
]
