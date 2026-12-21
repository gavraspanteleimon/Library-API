from rest_framework.routers import DefaultRouter
from .views import AuthorViewSet,BookViewSet,CategoryViewSet,MemberViewSet,LoanViewSet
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
    path ( 'toekn/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
] +router.urls
