from rest_framework import viewsets , generics
from .models import Author,Book,Category,Member,Loan
from .serializers import BookSerializer,AuthorSerializer,CategorySerializer,MemberSerializer,LoanSerializer,MemberRegistrationSerializer
from rest_framework.permissions import IsAuthenticated , AllowAny
from .permissions import IsAdminOrReadOnly
from rest_framework.filters import OrderingFilter,SearchFilter
from django_filters.rest_framework import DjangoFilterBackend

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes =  [IsAuthenticated ,IsAdminOrReadOnly]

    filter_backends = [DjangoFilterBackend , SearchFilter, OrderingFilter]

    filterset_fields = ['name','birth_date']  # ακριβές ταίριασμα

    search_fields = ['name']  # ψάχνει κομμάτι λέξης

    ordering_fields = ['birth_date']  # επιτρεπτές ταξινομήσεις



class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes =  [IsAuthenticated ,IsAdminOrReadOnly]

    filter_backends = [DjangoFilterBackend , SearchFilter, OrderingFilter] 

    filterset_fields = ['title','author__name','categories__name'] # ακριβές ταίριασμα

    search_fields = ['title','author__name']  # ψάχνει κομμάτι λέξης
    # 'author' is a ForeignKey (it stores only the author's id), so we can't search text in it directly.
    # 'author__name' (double underscore) = follow the FK into the Author table and search its 'name' field.
   
    ordering_fields = ['category','author','title'] # επιτρεπτές ταξινομήσεις


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes =  [IsAuthenticated ,IsAdminOrReadOnly]

    filter_backends = [DjangoFilterBackend , SearchFilter, OrderingFilter] 

    filterset_fields = ['name']

    search_fields = ['name']

    ordering_fields = ['name']
  

class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
    permission_classes =  [IsAuthenticated ,IsAdminOrReadOnly]

    filter_backends = [DjangoFilterBackend , SearchFilter, OrderingFilter] 

    filterset_fields = ['user__username','phone']
    
    search_fields = ['user__username','phone']
    
    ordering_fields = ['user__username','phone']



    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Member.objects.all()
        return Member.objects.filter(user=user)


class LoanViewSet(viewsets.ModelViewSet):
    queryset = Loan.objects.all()
    serializer_class = LoanSerializer
    permission_classes =  [IsAuthenticated ,IsAdminOrReadOnly]

    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]

    filterset_fields = ['loan_date','return_date','book__title',"is_returned"] #extract filters, yes/no fits here

    search_fields = ['member__user__username','book__title']

    ordering_fields = ['loan_date','return_date','book__title']

    def get_queryset(self):
        user = self.request.user
        if user.is_staff: 
            return Loan.objects.all()
        return Loan.objects.filter(member__user= user)

class MemberRegistrationViewSet(generics.CreateAPIView):

    serializer_class =MemberRegistrationSerializer

    permission_classes = [AllowAny]

