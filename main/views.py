from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count


from main.models import House, Product, Category


@login_required(login_url="login")
def main_page(request):
    houses = House.objects.select_related("user").order_by("-id")
    products = Product.objects.select_related("category").order_by("-in_stock", "name")
    categories = Category.objects.annotate(products_count=Count("product")).order_by("name")

    context = {
        "houses": houses,
        "products": products,
        "categories": categories,
        "in_stock_count": products.filter(in_stock=True).count(),
    }
    return render(request, "index.html", context)