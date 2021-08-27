function EstimateValidator()
{
	var valid = TalukaVillageYearValidation()
	if(valid){
		$.ajax({
			type : "POST",
			url : "/add/data/waterbudget/estimate/",
			data : {
				'talukaSelectField' : $('#talukaSelect').val(),
				'villageSelectField' : $('#villageSelect').val(),
				'yearSelectField' : $('#yearSelect').val(),
				'csrfmiddlewaretoken' : $('input[name=csrfmiddlewaretoken]').val()
			},
			success : budgetSuccess,
			error : errMessage,
			dataType : 'html'
		})
	}
}
function budgetSuccess(data, textStatus, jqXHR)
{
	if(textStatus == "success"){
		document.getElementById("waterBudgetTableCreation").style.display = "block"
		document.getElementById('waterBudgetTableCreation').innerHTML=data
	}
}
function errMessage(data, textStatus, jqXHR)
{
	if(textStatus == "error")
	{
		document.getElementById("waterBudgetTableCreation").style.display = "block"
		document.getElementById('waterBudgetTableCreation').innerHTML="Some Internal Error Occured"
	}
}