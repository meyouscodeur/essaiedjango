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
        widget=forms.Textarea(
            attrs={
                "rows": 5,
                "cols": 50,
                "placeholder": "Write your note...",
                "class": "form-control",
                "help_text": "Enter a description for the product.",
            }
        ),
        required=False,
    )
    prix = forms.DecimalField(label="Prix", max_digits=10, decimal_places=2)
    actif = forms.BooleanField(label="Actif", required=False)

    def clean_nom(self):
        nom = self.cleaned_data.get("nom")
        if len(nom) < 5:
            raise forms.ValidationError("Le nom doit contenir au moins 5 caractères.")
        return nom

    def clean_description(self):
        description = self.cleaned_data.get("description")
        if description and len(description) < 10:
            raise forms.ValidationError(
                "La description doit contenir au moins 10 caractères."
            )
        return description

    def clean_prix(self):
        prix = self.cleaned_data.get("prix")
        if prix is not None and prix <= 0:
            raise forms.ValidationError("Le prix doit être supérieur à zéro.")
        return prix
