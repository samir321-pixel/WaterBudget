from django.urls import path
from CropRecommendation import views 
urlpatterns = [
    path('croprecommend/',views.cropRecommendorView,name="CropRecommend"),
    ]