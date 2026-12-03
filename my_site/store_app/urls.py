from rest_framework import routers
from django.urls import path, include
from .views import (UserProfileViewSet ,CategoryListAPIView,CategoryDetailAPIView, SubCategoryListAPIView,
                    SubCategoryDetailAPIView, ProductListAPIView,ProductDetailAPIView,ProductImageViewsSet,
                    ReviewViewsSet, CartViewsSet,CartItemViewsSet,RegisterView,LoginView,LogoutView)

router = routers.SimpleRouter()

router.register(r'user', UserProfileViewSet)
router.register(r'review', ReviewViewsSet)


urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('cart/', CartViewsSet.as_view(), name='cart_detail'),
    path('cart_items/', CartItemViewsSet.as_view({'get':'list', 'post': 'create'})),
    path('cart_items /<int:pk>/', CartItemViewsSet.as_view({'put': 'update', 'delete': 'destroy'})),
]
