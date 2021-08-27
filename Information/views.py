from django.shortcuts import render
from django.http.response import HttpResponse

def RiceView(request):
    template_name = "Rice.html"
    template_page = render(request,template_name)
    return HttpResponse(template_page)

def SugarCaneView(request):
    template_name = "Sugarcane.html"
    template_page = render(request,template_name)
    return HttpResponse(template_page)
    

def TomatoView(request):
    template_name = "Tomato.html"
    template_page = render(request,template_name)
    return HttpResponse(template_page)
    

def MangoView(request):
    template_name = "Mango.html"
    template_page = render(request,template_name)
    return HttpResponse(template_page)
    
