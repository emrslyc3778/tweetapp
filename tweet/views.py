from django.shortcuts import render, redirect
from . import models,forms
from django.urls import reverse
from django.contrib.auth.decorators import login_required

def tweet_list(request):
    all_tweets = models.Tweet.objects.all() 
    tweet_dict = {"tweets": all_tweets}  # This would normally be a query to the database
    return render(request, 'tweet/listtweet.html',context=tweet_dict)
@login_required(login_url='/login/')
def add_tweet(request):
    if request.method == "POST":
        nickname = request.POST["nickname"]
        message = request.POST["message"]
        models.Tweet.objects.create(nickname=nickname, message=message)
        return redirect(reverse("tweet:tweet_list"))
    return render(request, 'tweet/addtweet.html')
def addtweetbyform(request):
    form = forms.addTweetForm()
    if request.method == "POST":
        nickname = request.POST["nickname_input"]
        message = request.POST["message_input"]
        models.Tweet.objects.create(nickname=nickname, message=message)
        return redirect(reverse("tweet:tweet_list"))
    else:
        form = forms.addTweetForm()
    return render(request, 'tweet/addtweetbyform.html', {'form': form})
def addtweetbymodelform(request):
    if request.method == "POST":
        form = forms.addTweetModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("tweet:tweet_list"))
    else:
        form = forms.addTweetModelForm()
    return render(request, 'tweet/addtweetbymodelform.html', {'form': form})
# Create your views here.
