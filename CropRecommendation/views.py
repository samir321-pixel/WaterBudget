from django.shortcuts import render
from django.http.response import HttpResponse
from learners.Learners import KNNLearner
from CropRecommendation.models import Cropdata
def cropRecommendorView(request):
    if request.method == "POST" and request.user.is_authenticated :
        prec_list = request.POST.getlist('prec_list[]')
        prec_avg=0
        prec_tot=0
        prec_result = 'Medium'
        for i in range(0,12) :
            prec_tot = prec_tot + int(prec_list[i])
        prec_avg = prec_tot/12
        if prec_avg >= 0 and prec_avg <= 150 :
            prec_result = 'Low'
        elif prec_avg >=151 and prec_avg <= 300 :
            prec_result = 'Medium'
        elif prec_avg >= 301 :
            prec_result = 'High'
        pre_monsoon = request.POST['pre_monsoon']
        monsoon = request.POST['monsoon']
        post_monsoon_rabi = request.POST['post_monsoon_rabi']
        post_monsoon_kharif = request.POST['post_monsoon_kharif']
        template_name = "croprecommendation.html"
        parameters=[pre_monsoon,monsoon,post_monsoon_rabi,post_monsoon_kharif]
        predict=KNNLearner()
        ground_result,message,color=predict.KnnPredictor(parameters,"GroundWaterModelPickle.sav")
        print("ground result ",ground_result)
        ground_result_modified = 'Medium'
        if ground_result == 'Very Low' or ground_result == 'Low' or ground_result == 'Fair' :
            ground_result_modified = 'Low'
        elif ground_result == 'Very High' or ground_result == 'High' :
            ground_result_modified = 'High'
        elif ground_result == 'Medium' :
            ground_result_modified = 'Medium'
        print('prec '+prec_result+'ground '+ground_result_modified)
        crop_list = Cropdata.objects.filter(groundwater = ground_result_modified,rainfall = prec_result)
        context ={'cropList':crop_list}
        template_page=render(request,template_name,context)
        return HttpResponse(template_page)
