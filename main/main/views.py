from venv import create

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from select import select
from django.utils.dateparse import parse_date
from django.shortcuts import render, redirect
from .forms import BookForm, ClientForm, EventForm, TeamAndEventForm
from .models import Employee, Team, Book, Event
from django.shortcuts import render

def home(res):
    return render(res, 'home.html')
# ret HttpRespinse
#, id
# red = f" {id}"
def employee_id(res, ID):
    employee = Employee.objects.get(id=ID)
    return render(res, 'employees.html', {'employee': employee})

def employee_info(res):
    employees = Employee.objects.all()
    return render(res, 'all_names_of_employees.html', {'employees': employees})

def employee_list(res):
    query = res.GET.get('q')
    team_filter = res.GET.get('team')
    teams = Team.objects.all()
    employees = Employee.objects.all()
    if query:
        employees = employees.filter(name__icontains=query)
    if team_filter:
        employees = employees.filter(team__id=team_filter)
    return render(res, 'employee_list.html', {'employees': employees, 'teams': teams, 'select_team': team_filter})

def book(res):
    query = res.GET.get('book')
    if query:
        book = Book.objects.filter(title__icontains=query)
    else:
        book = Book.objects.all()
    return render(res, 'book.html', {'book': book})

def search_books_by_price(res):
    query = res.GET.get('price')
    if query:
        books = Book.objects.filter(price__lte=query)
    else:
        books = Book.objects.all()
    return render(res, 'search_books_by_price.html', {'books': books})

def book_create(res):
    if res.method == 'POST':
        form = BookForm(res.POST)
        if form.is_valid():
            form.save()
    else:
        form = BookForm()
    return render(res, 'book_form.html', {'form': form})

def client_create(res):
    if res.method == 'POST':
        form = ClientForm(res.POST)
        if form.is_valid():
            form.save()
    else:
        form = ClientForm()
    return render(res, 'client_form.html', {'form': form})


@login_required
def event_create(res):
    if res.method == 'POST':
        form = EventForm(res.POST)
        if form.is_valid():
            form.save()
    else:
        form = EventForm()
    return render(res, 'event_form.html', {'form': form})

@login_required
def assign_team_event(res):
    if res.method == 'POST':
        form = TeamAndEventForm(res.POST)
        if form.is_valid():
            team = form.cleaned_data['team']
            event = form.cleaned_data['event']
            team.event = event
            team.save()
            return redirect('home')
    else:
        form = TeamAndEventForm()
    return render(res, 'link_team_event.html', {'form': form})

def event_list(res):
    #В Django в модуле django.utils.dateparse есть функция parse_date(), которая принимает текст и конвертирует его в тип даты.
    # date = parse_date(res.GET.get('data'))
    date = res.GET.get('date')
    # date = parse_date(date)
    print(date)
    if date:
        event = Event.objects.filter(data__date=date)
        print(f"!!!  {event}")
    else:
        event = Event.objects.all()
    return render(res, 'event_list.html', {'event': event})