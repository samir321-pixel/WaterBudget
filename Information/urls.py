from django.urls import path
from Information import views
urlpatterns = [
    path('information/rice/',views.RiceView,name="Rice"),
    path('information/sugarcane/',views.SugarCaneView,name="SugarCane"),
    path('information/tomato/',views.TomatoView,name="Tomato"),
    path('information/mango/',views.MangoView,name="Mango"),
    ]