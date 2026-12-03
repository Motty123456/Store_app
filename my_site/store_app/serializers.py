from rest_framework import serializers
from .models import UserProfile, Category,SubCategory,Product, ProductImage,Review,Cart,CartItem
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','last_name']


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_name','category_image']

class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['sub_category_name']

class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id','sub_category_name']

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']

class ProductListSerializer(serializers.ModelSerializer):
    subcategory = SubCategorySerializer()
    photo_product = ProductImageSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ['id','product_name','subcategory','price','product_type','photo_product','average_rating','count_people']

    def get_average_rating(self,obj):
        return obj.get_average_rating()

    def get_count_people(self,obj):
        return obj.get_count_people()

class SubCategoryDetailSerializer(serializers.ModelSerializer):
    subcategory_product = ProductListSerializer(many=True, read_only=True)
    class Meta:
        model = SubCategory
        fields = ['sub_category_name','subcategory_product']

class CategoryDetailSerializer(serializers.ModelSerializer):
    category_sub = SubCategorySerializer(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['category_name', 'category_sub']

class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileNameSerializer()
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    class Meta:
        model = Review
        fields = ['id','user','created_date','rating','comment']

class ProductDetailSerializer(serializers.ModelSerializer):
    subcategory = SubCategorySerializer()
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    photo_product = ProductImageSerializer(many=True, read_only=True)
    review_product = ReviewSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ['product_name','price','subcategory','average_rating','count_people',
                  'product_type','article','descriptions','created_date','video','photo_product','review_product']

    def get_average_rating(self,obj):
        return obj.get_average_rating()

    def get_count_people(self,obj):
        return obj.get_count_people()


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(),
                                                    write_only=True, source='product')
    total_price = serializers.SerializerMethodField()
    class Meta:
        model = CartItem
        fields = ['id','product','product_id','quantity','total_price']

    def get_total_price(self,obj):
        return obj.get_total_price()

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True,read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id','user','items','total_price']

    def get_total_price(self,obj):
        return obj.get_total_price()


