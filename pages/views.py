from django.shortcuts import render

from pages.forms import PureProductForm

# from pages.forms import CreateProduitForm
from produits.models import Produit

# def product_create_view(request):
#     form = CreateProduitForm(request.POST or None)
#     message = ""
#     if form.is_valid():
#         form.save()
#         message = "Produit créé avec succès !"
#         form = CreateProduitForm()
#     context = {"form": form, "message": message}
#     return render(request, "produits/create.html", context)


# def product_create_view(request):
#     message = ""
#     if request.method == "POST":
#         nom = request.POST.get("nom")
#         description = request.POST.get("description")
#         prix = request.POST.get("prix")
#         actif = request.POST.get("actif") == "on"

#         # produit = Produit(nom=nom, description=description, prix=prix, actif=actif)
#         # produit.save()

#         Produit.objects.create(nom=nom, description=description, prix=prix, actif=actif)
#         message = "Produit créé avec succès !"

#     context = {"message": message}
#     return render(request, "produits/create.html", context)


def product_create_view(request):
    message = ""
    data_initial = {"nom": "John", "description": "Doe", "prix": 6000, "actif": False}
    if request.method == "POST":
        form = PureProductForm(request.POST or None, initial=data_initial)
        if form.is_valid():
            nom = form.cleaned_data["nom"]
            description = form.cleaned_data["description"]
            prix = form.cleaned_data["prix"]
            actif = form.cleaned_data["actif"]

            Produit.objects.create(
                nom=nom, description=description, prix=prix, actif=actif
            )
            message = "Produit créé avec succès !"
            form = PureProductForm()  # Reset the form after successful submission
    else:
        form = PureProductForm()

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
