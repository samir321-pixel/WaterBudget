from django import forms
class PredictorForm(forms.Form):
    pre_monsoon=forms.FloatField(label="Pre-Monsoon",required=True)
    pre_monsoon.widget.attrs.update({'autofocus':'autofocus'})
    monsoon=forms.FloatField(label="Monsoon",required=True)
    post_monsoon_rabi=forms.FloatField(label="Post-monsoon-Rabi",required=True)
    post_monsoon_kharif=forms.FloatField(label="Post-monsoon-Kharif",required=True)
    