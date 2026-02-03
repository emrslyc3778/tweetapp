
from django.urls import path
from . import views

app_name = 'tweet'
urlpatterns = [
    path('', views.tweet_list, name='tweet_list'),
    path('add/', views.add_tweet, name='add_tweet'),
    path('addform/', views.addtweetbyform, name='add_tweet_by_form'),
    path('addmodelform/', views.addtweetbymodelform, name='add_tweet_by_model_form'),
]