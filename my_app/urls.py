
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.DashboardView.as_view(), name="dashboard"),

    
    path("add/", views.ProductCreateView.as_view(), name="product-add"),
    path("list/",views.ProductListView.as_view(), name="product-list"),
]


