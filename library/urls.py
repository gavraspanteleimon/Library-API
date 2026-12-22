from rest_framework.routers import DefaultRouter
from .views import AuthorViewSet,BookViewSet,CategoryViewSet,MemberViewSet,LoanViewSet,MemberRegistrationViewSet
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
from django.urls import path

router = DefaultRouter()
router.register(r'author',AuthorViewSet)
router.register(r'book',BookViewSet)
router.register(r'category',CategoryViewSet)
router.register(r'member',MemberViewSet)
router.register(r'loan',LoanViewSet)

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/',MemberRegistrationViewSet.as_view(), name='member-register'),
    
] +router.urls
