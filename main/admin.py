from django.contrib import admin
from main.models import Product, Category, Users, House

class HouseInline(admin.TabularInline):
    model = House
    extra = 1


@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "name",
        "surname",
        "age",
        "phone",
        "email",
        "birth_date",
    ]

    search_fields = [
        "id",
        "name",
        "surname",
        "phone",
        "email",
    ]

    inlines = [HouseInline]


@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "name",
        "address",
        "user",
    ]

    search_fields = [
        "name",
        "address",
        "user__name",
        "user__surname",
    ]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["id", "name"]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "in_stock"]
    list_editable = ["price", "in_stock"]
    search_fields = ["id", "name", "category"]
    list_filter = ["category", "in_stock"]
