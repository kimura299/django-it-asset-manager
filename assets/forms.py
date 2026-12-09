
from django import forms
from .models import Asset


class AssetForm(forms.ModelForm):

    class Meta:
        model = Asset

        fields = [
            "name",
            "category",
            "ip_address",
            "os",
            "status",
            "description",
        ]

        labels = {
            "name": "資産名",
            "category": "資産種別",
            "ip_address": "IPアドレス",
            "os": "OS",
            "status": "稼働状態",
            "description": "備考",
        }

        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "category": forms.Select(
                attrs={"class": "form-select"}
            ),
            "ip_address": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "os": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "status": forms.Select(
                attrs={"class": "form-select"}
            ),
            "description": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}
            ),
        }
