from django.shortcuts import render,redirect

# Create your views here.



from django.views.generic import View
from django.urls import reverse_lazy
from .models import Product
from .forms import ProductForm


class DashboardView(View):

    def get(self, request, *args, **kwargs):

        return render(request,'base.html')



# Admin Add Product
class ProductCreateView(View):
    
    def get(self, request, *args, **kwargs):
        form = ProductForm()
        return render(request, "products/product_add.html", {"form": form})

    def post(self, request, *args, **kwargs):
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("product-list")

        return render(request, "products/product_add.html", {"form": form})


# Customer view products
class ProductListView(View):

    def get(self, request, *args, **kwargs):
        products = Product.objects.filter(active_status=True)
        return render(request, "products/product_list.html", {"products": products})

