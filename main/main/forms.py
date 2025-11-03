from django import forms

from .models import Book, Client, Event, Team


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'pages', 'price']
class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'data', 'phone', 'email', 'discount', 'city']
class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'data', 'description', 'cost']
        widgets = {"data": forms.DateInput(attrs={'type': 'datetime-local'})}
class TeamAndEventForm(forms.Form):
    team = forms.ModelChoiceField(queryset=Team.objects.all(), label="Выберите команду")
    event = forms.ModelChoiceField(queryset=Event.objects.all(), label="Выберите мероприятие")