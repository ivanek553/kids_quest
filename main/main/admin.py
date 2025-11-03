from django.contrib import admin

from .models import Employee, Event, Team, Book, Client

admin.site.register(Employee)
admin.site.register(Event)
admin.site.register(Team)
admin.site.register(Book)
admin.site.register(Client)