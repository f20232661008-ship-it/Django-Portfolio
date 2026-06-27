"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django_distill import distill_path
from bio.views import home_portfolio

def get_index_input():
    # Distill requires an iterable for generating static routes
    return [None]

urlpatterns = [
    path('admin/', admin.site.urls),
    # Use distill_path instead of standard path for the home page
    distill_path('', home_portfolio, name='home', distill_func=get_index_input, distill_file='index.html'),
]