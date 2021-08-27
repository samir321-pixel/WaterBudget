from django.urls import path
from waterbudgetapp import views,EstimateView
urlpatterns = [
    path('add/data/waterbudget/',views.WaterBudgetAddDataView.as_view(),name="WaterBudgetAddData"),
    path('village/',views.villageSelectFunctionView,name="VillageSelect"), #this path is for selecting villageList
    path('temprainloader/',views.TempRainFunctionView,name="TempRainLoader"), #this path is for loading temp_rain form
    path('add/data/waterbudget/estimate/',EstimateView.EstimatewaterBudget.as_view(),name="EstimateWaterBudget"),
    ]