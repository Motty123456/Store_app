from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField



class UserProfile(AbstractUser):
    STATUS_CHOICES = (
    ('gold','gold'),
    ('silver','silver'),
    ('bronze','bronze'),
    ('simple','simple'),
    )
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(16), MaxValueValidator(88)],
                                           null=True, blank=True)
    profile_image = models.ImageField(upload_to='profile/')
    phone_number = PhoneNumberField(region='KG')
    status = models.CharField(max_length=32,choices=STATUS_CHOICES, default='simple')
    date_register = models.DateField(auto_now_add=True)

    def __str__(self):
        full_name = f'{self.first_name} {self.last_name}'.strip()
        return full_name or self.username



class Category(models.Model):
    category_name = models.CharField(max_length=32,unique=True)
    category_image  = models.ImageField(upload_to='category_photo/')

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category_sub')
    sub_category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.sub_category_name


class Product(models.Model):
    product_name = models.CharField(max_length=100)
    price = models.PositiveSmallIntegerField()
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='subcategory_product')
    product_type = models.BooleanField()
    article = models.PositiveIntegerField(unique=True)
    descriptions = models.TextField()
    video = models.FileField(upload_to='video_product/')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name

    def get_average_rating(self):
        ratings = self.review_product.all()
        if ratings.exists():
            return sum(i.rating for i in ratings) / ratings.count()
        return 0

    def get_count_people(self):
        return self.review_product.count()


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='photo_product')
    image = models.ImageField(upload_to='product_photo/')

    def __str__(self):
        return self.product.product_name


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE, related_name='review_product')
    rating = models.PositiveIntegerField(choices=((i, str(i)) for i in range(1, 6)),
                                         null=True, blank=True)
    comment = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} {self.product.product_name}'


class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'

    def get_total_price(self):
        return sum([i.get_total_price() for i in self.items.all()])


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default= 1)

    def __str__(self):
        return f'{self.product}, {self.quantity}'

    def get_total_price(self):
        return self.quantity * self.product.price


