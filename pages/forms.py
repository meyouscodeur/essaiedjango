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


class PureProductForm(forms.Form):
    nom = forms.CharField(
        label="Nom",
        max_length=120,
        min_length=2,
    )
    description = forms.CharField(
        label="Description",
        widget=forms.Textarea,
        required=False,
        initial="Description du produit",
    )
    prix = forms.DecimalField(label="Prix", max_digits=10, decimal_places=2)
    actif = forms.BooleanField(label="Actif", required=False)
