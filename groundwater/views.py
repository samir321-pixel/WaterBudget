from django.views.generic.base import View
from django.shortcuts import render, redirect
from groundwater import GroundWaterForms
from django.http.response import HttpResponse
from learners.Learners import KNNLearner
class GroundWaterView(View):

    def get(self,request):
        if request.method=="GET" and request.user.is_authenticated :
            template_name="GroundWaterPredictor.html"
            form= GroundWaterForms.PredictorForm()
            content={'form':form,'hidden':'hidden'}
            template_page=render(request,template_name,content)
            return HttpResponse(template_page)
        else :
            return redirect('Login')

    def post(self,request):
        if request.method=='POST':
            template_name="GroundWaterPredictor.html"
            form= GroundWaterForms.PredictorForm(request.POST)
            if form.is_valid():
                pre_monsoon=form.cleaned_data['pre_monsoon']
                monsoon=form.cleaned_data['monsoon']
                post_monsoon_rabi=form.cleaned_data['post_monsoon_rabi']
                post_monsoon_kharif=form.cleaned_data['post_monsoon_kharif']
                parameters=[pre_monsoon,monsoon,post_monsoon_rabi,post_monsoon_kharif]
                predict=KNNLearner()
                result,message,color=predict.KnnPredictor(parameters,"GroundWaterModelPickle.sav")
                form= GroundWaterForms.PredictorForm()
                content={
                    'form':form,
                    'pre_monsoon':pre_monsoon,
                    'monsoon':monsoon,
                    'post_monsoon_rabi':post_monsoon_rabi,
                    'post_monsoon_kharif':post_monsoon_kharif,
                    'result':result,
                    'message':message,
                    'color':color}
                template_page=render(request,template_name,content)
                return HttpResponse(template_page)   
