from django import forms

from produits.models import Produit


class CreateProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = [  # noqa: RUF012
            "nom",
            "description",
            "prix",
            "actif",
        ]
