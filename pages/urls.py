from django.urls import path

from pages.views import (
    about_view,
    contact_view,
    home_view,
    product_create_view,
    produit_detail_view,
)

urlpatterns = [
    path("", home_view, name="home"),
    path("contact/", contact_view, name="contact"),
    path("about/", about_view, name="about"),
    path("products/<int:produit_id>/", produit_detail_view, name="product-detail"),
    path("products/create/", product_create_view, name="product-create"),
]
