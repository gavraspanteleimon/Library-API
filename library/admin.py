from django.contrib import admin
from .models import Author,Book,Category,Loan,Member

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name' , 'birth_date']
    search_fields = [ 'name']

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title' , 'author__name']
    search_fields = ['title' ,'author__name' , 'categories__name']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = [ 'user__username' , 'phone' , 'address']
    search_fields = ['user__username']

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = [ 'book__title', 'member__user__username' , 'is_returned' , 'loan_date' , 'return_date' ]
    search_fields = [ 'book__title' , 'member__user_username' , 'is_returned']
