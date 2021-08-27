function cropRecommendGUI()
{
	document.getElementById("recommendedCrops").style.display = "none"
	document.getElementById("crop_gui").style.display = "block"
}
function cropRecommend(prec_list)
{
	$.ajax({
		type : "POST",
		url : "/croprecommend/",
		data : {
			'prec_list' : prec_list,
			'pre_monsoon' : $('#pre-monsoon').val(),
			'monsoon' : $('#monsoon').val(),
			'post_monsoon_rabi' : $('#post-monsoon-rabi').val(),
			'post_monsoon_kharif' : $('#post-monsoon-kharif').val(),
			'csrfmiddlewaretoken' : $('input[name=csrfmiddlewaretoken]').val()
		},
		success : RecommendSuccess,
		dataType : 'html'
	})
}
function RecommendSuccess(data, textStatus, jqXHR)
{
	document.getElementById("crop_recommend_title").style.display = "block"
	$('#CropRecommended').html(data);
}