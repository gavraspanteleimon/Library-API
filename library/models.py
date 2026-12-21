from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    name = models.CharField(max_length=50 , unique=True)
    bio = models.TextField( blank=True , null=True)
    birth_date= models.DateField()

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=50 , unique=True)
    class Meta: verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=50 )
    author = models.ForeignKey(Author , on_delete=models.CASCADE)
    categories = models.ManyToManyField(Category)

    def __str__(self):
        return f" {self.title} from : { self.author}"

class Member(models.Model):
    user = models.OneToOneField(User , on_delete=models.CASCADE , primary_key=True)
    phone = models.CharField(max_length=50)
    address = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.user}"

class Loan(models.Model):
    book = models.ForeignKey(Book , on_delete=models.CASCADE)
    member = models.ForeignKey(Member , on_delete=models.PROTECT)
    loan_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField(null=True , blank=True)
    is_returned = models.BooleanField(default=False)

    def __str__(self):
        return f" {self.book} have been loaned by {self.member}"



