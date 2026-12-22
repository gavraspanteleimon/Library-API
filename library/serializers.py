from rest_framework import serializers
from .models import Author,Book,Category,Member,Loan
from django.contrib.auth.models import User #django ready-made user table
from rest_framework.validators import UniqueValidator
from django.db import transaction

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


# Plain Serializer (not ModelSerializer): the form mixes fields from 2 tables, User and Member
class MemberRegistrationSerializer(serializers.Serializer):
    username =serializers.CharField(validators =[UniqueValidator(queryset=User.objects.all())]) 
    ## goes to User table, must not already exist

    password = serializers.CharField(write_only=True) # we accept it but never show it back

    phone = serializers.CharField() # goes to the member table

    address = serializers.CharField(required= False , allow_blank=True) #optional , can be empty

#Runs on POST , after all fields are checked. validated_data= a dict with the clean data
    @transaction.atomic
    def create(self, validated_data):
        username = validated_data.pop('username') #take the username OUT of the dict and keep it
        password = validated_data.pop('password') # same as username

        user = User.objects.create_user(username=username , password=password) #make user ,password gets hashed
        member = Member.objects.create(user=user , **validated_data) #make the Member with what is left , 
        #phone and address
        return member # give back the new member

     # Decides what the answer (JSON) looks like
    def to_representation(self,instance): #instance = the member we just made
        return {
            'id':instance.user.id, 
            'username': instance.user.username, #go from member to its user, read the username
            'phone' : instance.phone , #directly from member
            'address' : instance.address , #directly from member
        }

         