from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    pages = models.IntegerField()
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.title


class Event(models.Model):
    name = models.CharField(max_length=100)
    data = models.DateTimeField()
    description = models.TextField()
    cost = models.DecimalField(max_digits=9, decimal_places=2)

    def __str__(self):
        return self.name

class Team(models.Model):
    name = models.CharField(max_length=100)
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    office = models.CharField(max_length=100)
    description = models.TextField()
    event = models.ForeignKey(Event, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    post = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    def __str__(self):
        return self.name



class Client(models.Model):
    name = models.CharField(max_length=100)
    data = models.DateField()
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    discount = models.DecimalField(max_digits=5, decimal_places=2)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.name