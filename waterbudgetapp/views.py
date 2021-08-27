from django.views.generic.base import View
from django.shortcuts import render, redirect
from waterbudgetadmin.models import Taluka, Village
from django.http.response import HttpResponse
import datetime
from waterbudgetapp.models import Rainfall, Temperature
##ALL FUNCTION VIEWS DEFINED HERE
'''
This function view is used to dynamically display the village names in village list select option
linked to ajax
ajax-filename : ajaxVillageLoader.js
'''
##################function view starts here####################
def villageSelectFunctionView(request):
    if request.method =="POST":
        talukaName = request.POST['talukaSelectField']
        templateName = "villageSelect.html"
        villageList = Village.objects.filter(taluka_name_id=talukaName)
        context = {"villageList":villageList,}
        templatePage = render(request,templateName,context)
        return HttpResponse(templatePage)
########################################################
def listCreator(listObject):
    newList = list()
    for tempList in listObject :
        for data in tempList :
            newList.append(data)
    return newList
########################################################
def TempRainFunctionView(request):
    if request.method == "POST" :
        templateName = "RainfallTemperatureFrame.html"
        talukaName = request.POST['talukaSelectField']
        villageName = request.POST['villageSelectField']
        year = request.POST['yearSelectField']
        village_id = Village.objects.filter(village_name = villageName).values('id')[0]['id'] #extracted village id
        check_temp_status = Temperature.objects.filter(taluka_name = talukaName,village_id = village_id,year = year).exists()
        check_rain_status = Rainfall.objects.filter(taluka_name = talukaName,village_id = village_id,year = year).exists()
        if check_temp_status == True and check_rain_status==True:
            tempObject = Temperature.objects.filter(taluka_name = talukaName,village_id = village_id,year = year).values_list('January','February','March','April','May','June','July','August','September','October','November','December')
            temperatureList = listCreator(tempObject)
            rainObject = Rainfall.objects.filter(taluka_name = talukaName,village_id = village_id,year = year).values_list('January','February','March','April','May','June','July','August','September','October','November','December')
            rainfallList = listCreator(rainObject)
            context = \
            {
                       "disabled":'disabled',
                       'jan_temp':temperatureList[0],
                       'feb_temp':temperatureList[1],
                       'march_temp':temperatureList[2],
                       'april_temp':temperatureList[3],
                       'may_temp':temperatureList[4],
                       'june_temp':temperatureList[5],
                       'july_temp':temperatureList[6],
                       'aug_temp':temperatureList[7],
                       'sep_temp':temperatureList[8],
                       'oct_temp':temperatureList[9],
                       'nov_temp':temperatureList[10],
                       'dec_temp':temperatureList[11],
                        'jan_rain':rainfallList[0],
                       'feb_rain':rainfallList[1],
                       'march_rain':rainfallList[2],
                       'april_rain':rainfallList[3],
                       'may_rain':rainfallList[4],
                       'june_rain':rainfallList[5],
                       'july_rain':rainfallList[6],
                       'aug_rain':rainfallList[7],
                       'sep_rain':rainfallList[8],
                       'oct_rain':rainfallList[9],
                       'nov_rain':rainfallList[10],
                       'dec_rain':rainfallList[11],
            }
            templatePage = render(request,templateName,context)
            return HttpResponse(templatePage)
        else :
            context = {"disabled":''}
            templatePage = render(request,templateName,context)
            return HttpResponse(templatePage)
###################function view ends here###################

#########class view begins here##############################
class WaterBudgetAddDataView(View):
    
    def __talukaList(self):
        talukaList = Taluka.objects.all()
        return talukaList
    
    def __yearList(self):
        yearList = list()
        now = datetime.datetime.now()
        currentYear = now.year
        for year in range(1996,currentYear+1):
            yearList.append(year)
        return yearList
    
    def __villageList(self,talukaName):
        villageList = Village.objects.filter(taluka_name_id=talukaName)
        return villageList
    
    def __saveTempRainData(self,request):
        try :
            taluka_name = request.POST['talukaSelectField']
            taluka_obj = Taluka.objects.get(taluka_name=taluka_name)
            villageName = request.POST['villageSelectField']
            village_id = Village.objects.get(village_name = villageName,taluka_name = taluka_name)
            year = request.POST['yearSelectField']
            Jan = request.POST['jan_rain']
            Feb = request.POST['feb_rain']
            March= request.POST['march_rain']
            April = request.POST['april_rain']
            May = request.POST['may_rain']
            June = request.POST['june_rain']
            July = request.POST['july_rain']
            Aug = request.POST['aug_rain']
            Sep = request.POST['sep_rain']
            Oct = request.POST['oct_rain']
            Nov = request.POST['nov_rain']
            Dec = request.POST['dec_rain']
            rainfall = Rainfall(taluka_name = taluka_obj,village_id=village_id,year=year,\
                                January = Jan,February = Feb,March=March,April=April,\
                                May=May,June=June,July=July,August=Aug,September=Sep,\
                                October=Oct,November=Nov,December=Dec)
            Jan = request.POST['jan_temp']
            Feb= request.POST['feb_temp']
            March = request.POST['march_temp']
            April = request.POST['april_temp']
            May = request.POST['may_temp']
            June = request.POST['june_temp']
            July = request.POST['july_temp']
            Aug = request.POST['aug_temp']
            Sep = request.POST['sep_temp']
            Oct= request.POST['oct_temp']
            Nov = request.POST['nov_temp']
            Dec = request.POST['dec_temp']
            temperature = Temperature(taluka_name = taluka_obj,village_id=village_id,\
                                      year=year,January = Jan,February = Feb,March=March,\
                                      April=April,May=May,June=June,July=July,August=Aug,\
                                      September=Sep,October=Oct,November=Nov,\
                                      December=Dec)
            #saving data
            rainfall.save()
            temperature.save()
            status = True
            return status
        except :
            status = False
            return status
    
    def __onClickSaveDataButton(self,request):
        status = self.__saveTempRainData(request)
        return status
        
    
    def get(self,request):
        if request.method == "GET" and request.user.is_authenticated :
            templateName = "WaterbudgetAddData.html"
            #getting the taluka list from database
            talukaList = self.__talukaList()
            #getting village list from database
            villageList=self.__villageList("Ambegaon")
            #getting the year list from database
            yearList = self.__yearList()
            #putting everything in context
            context = {"talukaList":talukaList,
                            "villageList":villageList,
                            "yearList":yearList,}
            templatePage = render(request,templateName,context)
            return HttpResponse(templatePage)
        else :
            return redirect('Login')
        
    def post(self,request):
        if request.method == "POST" :
            status = self.__onClickSaveDataButton(request)
            if status == True :
                return HttpResponse('None')
            else :
                return None

#########class view  ends here##############################
