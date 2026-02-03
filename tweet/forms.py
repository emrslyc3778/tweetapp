from django import forms
from django.forms import ModelForm
from tweet.models import Tweet

class addTweetForm(forms.Form):
    nickname_input = forms.CharField(max_length=10, label='Nickname')
    message_input = forms.CharField(max_length=50, label='Message', widget=forms.Textarea)

class addTweetModelForm(ModelForm):
    class Meta:        
        model = Tweet
        fields = ['nickname', 'message']