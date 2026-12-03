from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    UserProfile, Category, SubCategory,
    Product, ProductImage, Review, Cart, CartItem
)
from modeltranslation.admin import TranslationAdmin,TranslationInlineModelAdmin

class ProductImageInlane(admin.TabularInline):
    model = ProductImage
    extra = 1

class SubCategoryInlane(admin.TabularInline, TranslationInlineModelAdmin):
    model = SubCategory
    extra = 1


@admin.register(Product)
class AllAdmin(TranslationAdmin):
    inlines = [ProductImageInlane]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }
@admin.register(Category)
class AllAdmin(TranslationAdmin):
    inlines = [SubCategoryInlane]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


admin.site.register(UserProfile)
admin.site.register(ProductImage)
admin.site.register(Review)
admin.site.register(Cart)
admin.site.register(CartItem)