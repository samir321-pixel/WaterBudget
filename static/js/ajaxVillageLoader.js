$(function(){
	$('#talukaSelect').change(function(){
		$.ajax({
			type : "POST",
			url : "/village/",
			data : {
				'talukaSelectField' : $('#talukaSelect').val(),
				'csrfmiddlewaretoken' : $('input[name=csrfmiddlewaretoken]').val()
			},
			success : villageSuccess,
			dataType : 'html'
		});
	});
});
function villageSuccess(data, textStatus, jqXHR)
{
	$('#villageSelect').html(data);
}