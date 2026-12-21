from rest_framework import serializers
from .models import Author,Book,Category,Member,Loan

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['name' , 'bio' , 'birth_date']

class BookSerializer(serializers.ModelSerializer): 
    author = serializers.SlugRelatedField(  #SlugRelatedField(slug_field='name') → διαβάζει το όνομα
        slug_field = 'name' ,
        queryset = Author.objects.all()
    )
    categories = serializers.SlugRelatedField(
        slug_field = 'name',
        queryset = Category.objects.all() ,
        many = True
    )
    class Meta:
        model = Book
        fields = ['id' , 'title' , 'author' , 'categories']


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']

class MemberSerializer(serializers.ModelSerializer):
    #ftiaxnoume to attribute username pou den uparxei mesa sto member gia na to deiksoume sto swagger
    username = serializers.CharField(source ='user', read_only=True) 
  
    class Meta:
        model = Member
        
        fields = ['user' , 'username', 'phone' , 'address']
        

class LoanSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source = 'book.title', read_only=True)  #CharField → το κάνει όλο κείμενο (__str__)
    member_name = serializers.CharField(source = 'member.user.username' , read_only=True)
    loan_id = serializers.IntegerField(source = 'id' , read_only=True)
    book_id = serializers.PrimaryKeyRelatedField(source = 'book' , queryset = Book.objects.all()) #PrimaryKeyRelatedField → διαβάζει τον αριθμό
    member_id = serializers.PrimaryKeyRelatedField(source = 'member' , queryset = Member.objects.all())
   
    class Meta:
        model = Loan
        fields = ['loan_id','book_id','book_title' , 'member_id','member_name' , 'loan_date' , 'return_date' , 'is_returned' ]