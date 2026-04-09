from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter

urlpatterns = [
    # category
    # path('category/', views.CategoryListCreateAPIView.as_view()),
    # path('category-view/<str:slug>',views.CategoryDetailUpdateDelete.as_view()),
    path('register',views.RegisterCreateApiView.as_view())
]
router = DefaultRouter()
router.register('authors', views.AuthorViewSet)
router.register('posts',views.PostViewSet)

urlpatterns += router.urls