from django.urls import path
from groundwater import views
urlpatterns = [
    path('information/groundwater/',views.GroundWaterView.as_view(),name="GroundWater"),
    ]