from django.views.generic.base import View
from django.shortcuts import render, redirect
from waterbudgetadmin.models import Taluka, Village
from django.http.response import HttpResponse
import datetime
from algorithms.Evapotranspiration import EvapoTranspiration
from algorithms.Waterbudget import WaterBudget
from waterbudgetapp.models import Temperature,Rainfall

##########################################
class EstimatewaterBudget(View):
    __monthList = ['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE',\
                   'JULY','AUGUST','SEPTEMBER','OCTOBER',\
                   'NOVEMBER','DECEMBER']
    
    def __listCreator(self,listObject):
        newList = list()
        for tempList in listObject :
            for data in tempList :
                newList.append(data)
        return newList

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
    
    def __waterBudgetCalculator(self,temp_list,prec_list):
        evapoObj = EvapoTranspiration()
        waterBudget = WaterBudget()
        evapo_list = evapoObj.PotentialEvapoTranspiration(temp_list)
        evapo_list_modified = ['%.2f' % elem for elem in evapo_list]
        actual_prec_list = waterBudget.actualPrecipitation(prec_list, evapo_list)
        actual_prec_list_modified = ['%.2f' % elem for elem in actual_prec_list]
        storage_list,changeStorage_list=waterBudget.waterStorage(actual_prec_list)
        storage_list_modified = ['%.2f' % elem for elem in storage_list]
        change_list_modified = ['%.2f' % elem for elem in changeStorage_list]
        actual_evapo_list = waterBudget.actualEvapotraspiration(prec_list, evapo_list, storage_list)
        actual_evapo_list_modified = ['%.2f' % elem for elem in actual_evapo_list]
        deficiency_list = waterBudget.deficiency(storage_list, evapo_list, actual_evapo_list)
        deficiency_list_modified =  ['%.2f' % elem for elem in deficiency_list]
        surplus_list = waterBudget.surplus(actual_prec_list, storage_list)
        surplus_list_modified = ['%.2f' % elem for elem in surplus_list]
        result_list = waterBudget.finalResult(surplus_list)
        return evapo_list_modified,actual_prec_list_modified,storage_list_modified,\
            change_list_modified,actual_evapo_list_modified,deficiency_list_modified,\
            surplus_list_modified,result_list
    
    def get(self,request):
        templateName = "Waterbudget.html"
        if request.method =="GET" and request.user.is_authenticated :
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
        
    def __obtainTempRainList(self,villageId,year):
        temp_query_dict = Temperature.objects.filter(village_id = villageId,year=year).\
        values_list("January","February","March","April","May","June",\
                            "July","August","September","October","November","December")
        temp_list = self.__listCreator(temp_query_dict)
        prec_query_dict = Rainfall.objects.filter(village_id = villageId,year=year).\
        values_list("January","February","March","April","May","June",\
                            "July","August","September","October","November","December")
        prec_list = self.__listCreator(prec_query_dict)
        return temp_list,prec_list
                
    def post(self,request):
        if request.method == "POST":
            templateName = "WaterBudgetTableCreation.html"
            talukaName = request.POST['talukaSelectField']
            villageName = request.POST['villageSelectField']
            year = request.POST['yearSelectField']
            nextYear = str(int(year) + 1)
            villageId = Village.objects.filter(village_name = villageName).values('id')[0]['id']
            valid = Temperature.objects.filter(village_id = villageId,year=year).exists()
            if valid :
                #obtain rainfall and temperature from database 
                temp_list,prec_list = self.__obtainTempRainList(villageId, year)
                evapo_list,actual_prec_list,storage_list,delta_storage_list,actual_evapo_list,\
                 deficiency_list,surplus_list,result_list = self.__waterBudgetCalculator(temp_list, prec_list)
                #evapo_list,actual_prec_list,delta_storage_list,storage_list,actual_evapo_list,deficiency_list,surplus_list,result_list = self.__waterBudgetCalculator()
                content = {'valid' : valid,
                           'villageName' : str.upper(villageName),
                           'nextYear' : nextYear,
                           'talukaName' : str.upper(talukaName),
                           'month_list' :self.__monthList,
                           'temp_list' : temp_list,
                           'prec_list' : prec_list,
                           'evapo_list' : evapo_list,
                           'actual_prec_list' : actual_prec_list,
                           'storage_list' :storage_list,
                           'delta_storage_list' : delta_storage_list,
                           'actual_evapo_list' : actual_evapo_list,
                           'deficiency_list' : deficiency_list,
                           'surplus_list' : surplus_list,
                           'result_list' : result_list}
                templatePage = render(request,templateName,content)
            else :
                content ={'valid':valid}
                templatePage = render(request,templateName,content)
            return HttpResponse(templatePage)