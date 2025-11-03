"""
URL configuration for main project.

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
from django.urls import path, include

from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('employee_info/', views.employee_info, name='employee_info'),
    path('employee_id/<int:ID>', views.employee_id, name='employee'),
    path('employee_list/', views.employee_list, name='employees'),
    path('book/', views.book, name='book'),
    path('search_books_by_price/', views.search_books_by_price, name='search_books_by_price'),
    path('book_create/', views.book_create, name='book_create'),
    path('client_create/', views.client_create, name='client_create'),
    path('event_create/', views.event_create, name='event_create'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('assign-team-event/', views.assign_team_event, name='assign_team_event'),
    path('event_list/', views.event_list, name='event_list'),
    # <li>{{ name.name }}</li>
]