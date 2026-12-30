from django_filters.rest_framework import DjangoFilterBackend  # Exact filters, like ?name=Tolkien
from rest_framework import generics, viewsets  # Ready-made views
from rest_framework.filters import OrderingFilter, SearchFilter  # Sorting and searching
from rest_framework.permissions import AllowAny, IsAuthenticated  # Ready-made guards

from .models import Author, Book, Category, Loan, Member  # Our tables
from .permissions import IsAdminOrReadOnly  # Our own guard
from .serializers import (  # Our translators between Python and JSON
    AuthorSerializer,  # For the authors
    BookSerializer,  # For the books
    CategorySerializer,  # For the categories
    LoanSerializer,  # For the loans
    MemberRegistrationSerializer,  # For the registration
    MemberSerializer,  # For the members
)  # End of the list


class AuthorViewSet(viewsets.ModelViewSet):  # Everything about authors
    queryset = Author.objects.order_by('name')  # All the authors, A to Z
    serializer_class = AuthorSerializer  # The translator
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]  # Log in to read, staff to edit
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]  # The three tools
    filterset_fields = ['name', 'birth_date']  # Exact match
    search_fields = ['name']  # Finds a part of a word
    ordering_fields = ['name', 'birth_date']  # Allowed sorting


class BookViewSet(viewsets.ModelViewSet):  # Everything about books
    queryset = Book.objects.order_by('title')  # All the books, A to Z
    serializer_class = BookSerializer  # The translator
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]  # Log in to read, staff to edit
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]  # The three tools
    filterset_fields = ['title', 'author__name', 'categories__name']  # Exact match
    search_fields = ['title', 'author__name']  # The __ goes from the book to the author's name
    ordering_fields = ['title', 'author__name']  # Allowed sorting


class CategoryViewSet(viewsets.ModelViewSet):  # Everything about categories
    queryset = Category.objects.order_by('name')  # All the categories, A to Z
    serializer_class = CategorySerializer  # The translator
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]  # Log in to read, staff to edit
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]  # The three tools
    filterset_fields = ['name']  # Exact match
    search_fields = ['name']  # Finds a part of a word
    ordering_fields = ['name']  # Allowed sorting


class MemberViewSet(viewsets.ModelViewSet):  # Everything about members
    queryset = Member.objects.all()  # The router needs this to find the name
    serializer_class = MemberSerializer  # The translator
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]  # Log in to read, staff to edit
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]  # The three tools
    filterset_fields = ['user__username', 'phone']  # Exact match
    search_fields = ['user__username', 'phone']  # Finds a part of a word
    ordering_fields = ['user__username', 'phone']  # Allowed sorting

    def get_queryset(self):  # Decide which members this user can see
        user = self.request.user  # Who is asking
        members = Member.objects.order_by('user__username')  # All the members, A to Z
        if user.is_staff:  # The librarian
            return members  # Sees everyone
        return members.filter(user=user)  # Everyone else sees only themselves


class LoanViewSet(viewsets.ModelViewSet):  # Everything about loans
    queryset = Loan.objects.all()  # The router needs this to find the name
    serializer_class = LoanSerializer  # The translator
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]  # Log in to read, staff to edit
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]  # The three tools
    filterset_fields = ['loan_date', 'return_date', 'book__title', 'is_returned']  # Exact match
    search_fields = ['member__user__username', 'book__title']  # Search only inside text
    ordering_fields = ['loan_date', 'return_date', 'book__title']  # Allowed sorting

    def get_queryset(self):  # Decide which loans this user can see
        user = self.request.user  # Who is asking
        loans = Loan.objects.order_by('-loan_date')  # All the loans, newest first
        if user.is_staff:  # The librarian
            return loans  # Sees everything
        return loans.filter(member__user=user)  # Everyone else sees only their own


class MemberRegistrationViewSet(generics.CreateAPIView):  # Only makes new members
    serializer_class = MemberRegistrationSerializer  # The translator
    permission_classes = [AllowAny]  # Open to everyone, a new member has no login yet