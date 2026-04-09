from rest_framework import serializers
from django.contrib.auth import get_user_model
from core.models import Author, Category, Post

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    account_option = (
    ('A','Author') ,
    ('V','Viewer')
    )
    password = serializers.CharField(write_only=True)
    account_chosen = serializers.ChoiceField(choices=account_option)

    class Meta:
        model = User
        fields = ('username' , 'email' , 'password','account_chosen')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user


# Author
class AuthorSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username',read_only=True)
    class Meta:
        model = Author
        fields = ('__all__')

    def validate_bio(self, value):
        if len(value) < 10:
            raise serializers.ValidationError('Please write more than 10 char')
        return value


# category
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = (
            'id', 'name', 'slug'
        )


# posts

class PostSerializer(serializers.ModelSerializer):
    # author_posts = serializers.HyperlinkedIdentityField(
    #     view_name='author-posts',
    #     read_only=True,
    #     source='author'
    # )
    category = serializers.SlugRelatedField(
        queryset= Category.objects.all(),
        slug_field='name'
    )
    author = serializers.SlugRelatedField(
        queryset=Author.objects.all(),
        slug_field='user__username'
    )

    class Meta:
        model = Post
        fields = (
            'id',
            'title',
            'content',
            'author',
            'slug',
            'category',
            'status',
            'created_at',
            'updated_at',
            'published',
            # 'author_posts'
        )
