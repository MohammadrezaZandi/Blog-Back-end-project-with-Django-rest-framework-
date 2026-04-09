from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework import generics
from core.models import Author, Category, Post

from .filter import PostFilter
from .serializers import AuthorSerializer, CategorySerializer, PostSerializer , RegisterSerializer

# Register
class RegisterCreateApiView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

# Authors views
class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAdminUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ('bio', 'user')
    search_fields = ['bio', 'user__username']
    ordering_fields = ['user__username']

# Post views

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.select_related('author__user', 'category')
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, DjangoFilterBackend, filters.OrderingFilter]
    search_fields = ['title', 'author__user__username', 'category__name']
    filterset_class = PostFilter
    ordering_fields = ['title']

    def get_permissions(self):
        self.permission_classes = [AllowAny]
        if self.request.method != 'GET':
            self.permission_classes = [IsAdminUser]
        return super().get_permissions()

    @action(methods=['GET'], detail=False, permission_classes=[IsAdminUser])
    def pending(self, request):
        posts = self.get_queryset().filter(status=Post.StatusChoices.Pending)
        serializer = self.get_serializer(posts, many=True)
        return Response(serializer.data)

    @action(methods=['GET'], detail=False , url_path='my-posts' , permission_classes=[IsAuthenticated])
    def my_posts(self,request):
        myPosts = self.get_queryset().filter(author__user=request.user)
        serializer = self.get_serializer(myPosts,many=True)
        return Response(serializer.data)

# category

# class CategoryDetailUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer
#     lookup_field = 'slug'
