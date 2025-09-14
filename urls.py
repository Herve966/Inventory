from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # ... your other URLs ...
    path('login/', include('django.contrib.auth.urls')),

    # Home / Dashboard
    path('', include('home.urls')),  # The home app will display dashboard with links to other apps

    # Customer Management
    path('customers/', include('Customer.urls')),

    # Product Management
    path('products/', include('Product.urls')),

    # Supplier Management
    path('suppliers/', include('Suppliers.urls')),

    # Sales Management
    path('sales/', include('Sale.urls')),

    # Sale Items Management
    path('sale-items/', include('SaleItem.urls')),

    # Purchase Orders Management
    path('purchases/', include('PurchaseOrder.urls')),

    # Purchase Items Management
    path('purchase-items/', include('PurchaseItem.urls')),
]
