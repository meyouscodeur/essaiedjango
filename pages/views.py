from django.shortcuts import render

from produits.models import Produit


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
