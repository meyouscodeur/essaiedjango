from django.shortcuts import render

from pages.forms import CreateProduitForm
from produits.models import Produit


def product_create_view(request):
    form = CreateProduitForm(request.POST or None)
    message = ""
    if form.is_valid():
        form.save()
        message = "Produit créé avec succès !"
        form = CreateProduitForm()
    context = {"form": form, "message": message}
    return render(request, "produits/create.html", context)


def produit_detail_view(request, produit_id):
    obj = Produit.objects.get(id=produit_id)
    context = {"produit": obj}
    return render(request, "produits/detail.html", context)


# Create your views here.
def home_view(request, *args, **kwargs):
    object_list = Produit.objects.all()
    print(request.user)
    return render(request, "home.html", {"object_list": object_list})


def contact_view(request, *args, **kwargs):
    print(request.user)
    return render(request, "contact.html", {})


def about_view(request, *args, **kwargs):
    print(request.user)
    return render(request, "about.html", {})
