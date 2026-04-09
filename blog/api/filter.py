import django_filters
from core.models import Post
class PostFilter (django_filters.FilterSet):
    author = django_filters.CharFilter(field_name='author__user__username',lookup_expr='icontains')
    category = django_filters.CharFilter(field_name='category__name',lookup_expr='icontains')
    class Meta:
        model = Post
        fields = ['author','category']
