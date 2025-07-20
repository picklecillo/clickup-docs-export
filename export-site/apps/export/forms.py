from django import forms


class ExportForm(forms.Form):
    workspace_id = forms.CharField(
        min_length=8,
        max_length=10,
        label="Workspace ID",
        required=True,
    )
    api_token = forms.CharField(
        label="ClickUp API Token",
        min_length=40,
        required=True,
    )
