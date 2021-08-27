function villageLoader()
{
	$.ajax({
		type : "POST",
		url : "/temprainloader/",
		data : {
			'talukaSelectField' : $('#talukaSelect').val(),
			'villageSelectField' : $('#villageSelect').val(),
			'yearSelectField' : $('#yearSelect').val(),
			'csrfmiddlewaretoken' : $('input[name=csrfmiddlewaretoken]').val()
		},
		success : TempRainSuccess,
		dataType : 'html'
	})
}
function TempRainSuccess(data, textStatus, jqXHR)
{
	if(textStatus == "success"){
		document.getElementById('RainfallTemperatureDataForm').innerHTML=data;
	}
}
function TalukaVillageYearValidation(){
	var talukaSelectField = document.getElementById("talukaSelect").value
	var villageSelectField = document.getElementById("villageSelect").value
	var yearSelectField = document.getElementById("yearSelect").value
	var valid = true
	if(talukaSelectField == "Select Taluka")
	{
		document.getElementById("talukaSelect").focus()
		document.getElementById("talukaMessage").style.display = "block"
		document.getElementById("talukaMessage").innerHTML = "This is the required field."
		valid = false
	}else{
		document.getElementById("talukaMessage").style.display = "none"
		valid = true
	}
	if(villageSelectField == "Select Village")
	{
		document.getElementById("villageSelect").focus()
		document.getElementById("villageMessage").style.display = "block"
		document.getElementById("villageMessage").innerHTML = "This is the required field."
		valid = false
	}else{
		document.getElementById("villageMessage").style.display = "none"
			valid = true
	}
	if(yearSelectField == "Select Year")
	{
		document.getElementById("yearSelect").focus()
		document.getElementById("yearMessage").style.display = "block"
		document.getElementById("yearMessage").innerHTML = "This is the required field."
		valid = false
	}else{
		document.getElementById("yearMessage").style.display = "none"
			valid = true
	}
	return valid
}
function TempRainValidation()
{
	var valid = TalukaVillageYearValidation()
if(valid)
{
	if(document.getElementById("janTemp").value == ' '  || document.getElementById("janTemp").value < '0'  || document.getElementById("janTemp").value > 46){
		document.getElementById("janTemp").focus()
		valid = false
	}
	else if(document.getElementById("febTemp").value == ' '  || document.getElementById("febTemp").value < '0' || document.getElementById("febTemp").value > 46 ){
		document.getElementById("febTemp").focus()
		valid = false
	}
	else if(document.getElementById("marchTemp").value == ' '  || document.getElementById("marchTemp").value < '0' || document.getElementById("marchTemp").value >46 ){
		document.getElementById("marchTemp").focus()
		valid = false
	}
	else if(document.getElementById("aprilTemp").value == ' '  || document.getElementById("aprilTemp").value < '0'  || document.getElementById("aprilTemp").value >46 ){
		document.getElementById("aprilTemp").focus()
		valid = false
	}
	else if(document.getElementById("mayTemp").value == ' '  || document.getElementById("mayTemp").value < '0'  || document.getElementById("mayTemp").value >46){
		document.getElementById("mayTemp").focus()
		valid = false
	}
	else if(document.getElementById("juneTemp").value == ' '  || document.getElementById("juneTemp").value < '0'  || document.getElementById("juneTemp").value >46 ){
		document.getElementById("juneTemp").focus()
		valid = false
	}
	else if(document.getElementById("julyTemp").value == ' '  || document.getElementById("julyTemp").value < '0'  || document.getElementById("julyTemp").value > 46 ){
		document.getElementById("julyTemp").focus()
		valid = false
	}
	else if(document.getElementById("augTemp").value == ' '  || document.getElementById("augTemp").value < '0'  || document.getElementById("augTemp").value > 46){
		document.getElementById("augTemp").focus()
		valid = false
	}
	else if(document.getElementById("sepTemp").value == ' '  || document.getElementById("sepTemp").value < '0' || document.getElementById("sepTemp").value >46 ){
		document.getElementById("sepTemp").focus()
		valid = false
	}
	else if(document.getElementById("octTemp").value == ' '  || document.getElementById("octTemp").value < '0' || document.getElementById("octTemp").value >46 ){
		document.getElementById("octTemp").focus()
		valid = false
	}
	else if(document.getElementById("novTemp").value == ' '  || document.getElementById("novTemp").value < '0' || document.getElementById("novTemp").value >46 ){
		document.getElementById("novTemp").focus()
		valid = false
	}
	else if(document.getElementById("decTemp").value == ' '  || document.getElementById("decTemp").value < '0'   || document.getElementById("decTemp").value > 46 ){
		document.getElementById("decTemp").focus()
		valid = false
	}
	else if(document.getElementById("janRain").value == ' '  || document.getElementById("janRain").value < '0' ){
		document.getElementById("janRain").focus()
		valid = false
	}
	else if(document.getElementById("febRain").value == ' '  || document.getElementById("febRain").value < '0' ){
		document.getElementById("febRain").focus()
		valid = false
	}
	else if(document.getElementById("marchRain").value == ' '  || document.getElementById("marchRain").value < '0' ){
		document.getElementById("marchRain").focus()
		valid = false
	}
	else if(document.getElementById("aprilRain").value == ' '  || document.getElementById("aprilRain").value < '0' ){
		document.getElementById("aprilRain").focus()
		valid = false
	}
	else if(document.getElementById("mayRain").value == ' '  || document.getElementById("mayRain").value < '0' ){
		document.getElementById("mayRain").focus()
		valid = false
	}
	else if(document.getElementById("juneRain").value == ' '  || document.getElementById("juneRain").value < '0' ){
		document.getElementById("juneRain").focus()
		valid = false
	}
	else if(document.getElementById("julyRain").value == ' '  || document.getElementById("julyRain").value < '0' ){
		document.getElementById("julyRain").focus()
		valid = false
	}
	else if(document.getElementById("augRain").value == ' '  || document.getElementById("augRain").value < '0' ){
		document.getElementById("augRain").focus()
		valid = false
	}
	else if(document.getElementById("sepRain").value == ' '  || document.getElementById("sepRain").value < '0' ){
		document.getElementById("sepRain").focus()
		valid = false
	}
	else if(document.getElementById("octRain").value == ' '  || document.getElementById("octRain").value < '0' ){
		document.getElementById("octRain").focus()
		valid = false
	}
	else if(document.getElementById("novRain").value == ' '  || document.getElementById("novRain").value < '0' ){
		document.getElementById("novRain").focus()
		valid = false
	}
	else if(document.getElementById("decRain").value == ' '  || document.getElementById("decRain").value < '0' ){
		document.getElementById("decRain").focus()
		valid = false
	}
}
	if(valid)
	{
		if(confirm("Are you sure you want to submit data?. Once data is submitted no further changes can be made.The changes can only be made by Administrator"))
		{
			$.ajax({
				type : "POST",
				url : "/add/data/waterbudget/",
				data : {
					'talukaSelectField' : $('#talukaSelect').val(),
					'villageSelectField' : $('#villageSelect').val(),
					'yearSelectField' : $('#yearSelect').val(),
					'jan_temp' : $('#janTemp').val(),
					'feb_temp' : $('#febTemp').val(),
					'march_temp' : $('#marchTemp').val(),
					'april_temp' : $('#aprilTemp').val(),
					'may_temp' : $('#mayTemp').val(),
					'june_temp' : $('#juneTemp').val(),
					'july_temp' : $('#julyTemp').val(),
					'aug_temp' : $('#augTemp').val(),
					'sep_temp' : $('#sepTemp').val(),
					'oct_temp' : $('#octTemp').val(),
					'nov_temp' : $('#novTemp').val(),
					'dec_temp' : $('#decTemp').val(),
					'jan_rain' : $('#janRain').val(),
					'feb_rain' : $('#febRain').val(),
					'march_rain' : $('#marchRain').val(),
					'april_rain' : $('#aprilRain').val(),
					'may_rain' : $('#mayRain').val(),
					'june_rain' : $('#juneRain').val(),
					'july_rain' : $('#julyRain').val(),
					'aug_rain' : $('#augRain').val(),
					'sep_rain' : $('#sepRain').val(),
					'oct_rain' : $('#octRain').val(),
					'nov_rain' : $('#novRain').val(),
					'dec_rain' : $('#decRain').val(),
					'csrfmiddlewaretoken' : $('input[name=csrfmiddlewaretoken]').val()
				},
				success : SuccessMessage,
				error : ErrorMessage,
				dataType : 'html'
			})
		}
	}
}
function SuccessMessage(data, textStatus, jqXHR){
	var form = document.getElementById("tempRainForm")
	if(textStatus == "success"){
		alert("Form submitted Successfully!!!")
		form.reset()
	}
}
function ErrorMessage(data,textStatus,jqXHR){
	alert("Some Internal Server Error Occured!!")
}