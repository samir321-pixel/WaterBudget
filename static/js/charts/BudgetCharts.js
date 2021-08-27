function allCharts(month_list,temp_list,deficiency_list,surplus_list)
{
	document.getElementById("visualizeDataButton").style.display = "none"
	document.getElementById("allChartsContainer").style.display = "block"
	temperatureChart(month_list,temp_list)
	deficiencyChart(month_list,deficiency_list)
	surplusChart(month_list, surplus_list)
	surplusDeficiencyChart(month_list, surplus_list, deficiency_list)
}
function temperatureChart(month_list,temp_list)
{
var ctx = document.getElementById("tempChart").getContext('2d');
data = {
    labels: month_list,
    datasets: [{
    	label : "Temperature in (Degree Celcius)",
    	backgroundColor: 'rgb(58, 224, 163)',
        borderColor: 'rgb(58, 224, 163)',
        data: temp_list,
        borderWidth: 1
    }]
}
options = {
	title :{
		display : true,
		text : "Temperature Graph"
	},
    scales: {
        yAxes: [{
            ticks: {
                beginAtZero : true
            },
            scaleLabel : {
            	display : true,
            	labelString : "Months"
            }
        }],
        xAxes:[{
        	ticks: {
                beginAtZero:true
            },
            scaleLabel : {
            	display : true,
            	labelString : "Temperature in Degree Celcius"
            }
        }
        ]
    }
}
var myChart = new Chart(ctx, {
    type: 'horizontalBar',
    data : data,
    options : options
	});
}
function deficiencyChart(month_list,deficiency_list)
{
	var ctx = document.getElementById("deficiencyChart").getContext('2d');
	data = {
	    labels: month_list,
	    datasets: [{
	    	label : "Deficiency (mm/month)",
	    	backgroundColor: 'rgb(239, 70, 19)',
	        borderColor: 'rgb(239, 70, 19)',
	        data: deficiency_list,
	        borderWidth: 1
	    }]
	}
	options = {
		title :{
			display : true,
			text : "Deficiency Graph"
		},
        scales: {
            yAxes: [{
                ticks: {
                    beginAtZero:true
                },
                scaleLabel : {
                	display : true,
                	labelString : "millimeter per month (mm/month)"
                }
            }],
            xAxes:[{
            	ticks: {
                    beginAtZero:true
                },
                scaleLabel : {
                	display : true,
                	labelString : "Months"
                }
            }
            ]
        }
    }
	var myChart = new Chart(ctx, {
	    type: 'line',
	    data : data,
	    options : options
		});
}
function surplusChart(month_list,surplus_list)
{
	var ctx = document.getElementById("surplusChart").getContext('2d');
	data = {
	    labels: month_list,
	    datasets: [{
	    	label : "Surplus (mm/month)",
	    	backgroundColor: 'rgb(7, 156, 255)',
	        borderColor: 'rgb(7, 156, 255)',
	        data: surplus_list,
	        borderWidth: 1
	    }]
	}
	options = {
		title :{
			display : true,
			text : "Surplus Graph"
		},
        scales: {
            yAxes: [{
                ticks: {
                    beginAtZero:true
                },
                scaleLabel : {
                	display : true,
                	labelString : "millimeter per month (mm/month)"
                }
            }],
            xAxes:[{
            	ticks: {
                    beginAtZero:true
                },
                scaleLabel : {
                	display : true,
                	labelString : "Months"
                }
            }
            ]
        }
    }
	var myChart = new Chart(ctx, {
	    type: 'line',
	    data : data,
	    options : options
		});
}
function surplusDeficiencyChart(month_list,surplus_list,deficiency_list)
{
	var ctx = document.getElementById("surplusDeficiencyChart").getContext('2d');
	var config = {
			type : 'line',
			data : {
				labels : month_list,
				datasets : [
					{
						label : "Deficiency",
						backgroundColor: 'rgb(239, 70, 19)',
				        borderColor: 'rgb(239, 70, 19)',
				        borderWidth: 1,
				        data : deficiency_list,
					},
					{
						label : "Surplus",
						backgroundColor: 'rgb(7, 156, 255)',
				        borderColor: 'rgb(7, 156, 255)',
				        borderWidth: 1,
				        data : surplus_list,
					}
				]
			},
			options: {
				title :{
					display : true,
					text : "Deficiency-Surplus Graph"
				},
		        scales: {
		            yAxes: [{
		                ticks: {
		                    beginAtZero:true
		                },
		                scaleLabel : {
		                	display : true,
		                	labelString : "millimeter per month (mm/month)"
		                }
		            }],
		            xAxes:[{
		            	ticks: {
		                    beginAtZero:true
		                },
		                scaleLabel : {
		                	display : true,
		                	labelString : "Months"
		                }
		            }
		            ]
		        }
		    }
	}
	var myChart = new Chart(ctx,config)
}
function overallBudget(prec_list,evapo_list,deficiency_list,surplus_list)
{
	document.getElementById("overallBudgetButton").style.display = "none"
	document.getElementById("overallChartsContainer").style.display = "block"
	var surplusTot = 0
    precTot = sum(prec_list)
    evapoTot = sum(evapo_list)
    deficitTot  = sum(deficiency_list)
    for( i = 0; i < surplus_list.length; i++)
    {
    	if(surplus_list[i] > 0)
    	{
    		surplusTot = surplusTot + Number(surplus_list[i])
    	}
    }
	document.getElementById("overallbudget_inner").innerHTML = "<h2 style=\"color : red;\">OVERALL BUDGET</h2>"+
	"<p><b>TOTAL PERCEPITATION :</b> "+precTot+" mm</p>"+
	"<p><b>TOTAL EVAPOTRASPIRATION :</b> "+evapoTot+" mm/year</p>"+
	"<p><b>TOTAL DEFICIENCY :</b> "+deficitTot+" mm/year</p>"+
	"<p><b>TOTAL SURPLUS :</b> "+surplusTot.toFixed(2)+" mm/year</p>"
	evapoPercent = (Number(evapoTot)/Number(precTot)) * 100
	deficitPercent = (Number(deficitTot)/Number(precTot)) * 100
	surplusPercent = (Number(surplusTot)/Number(precTot)) * 100
	//pie chart plotting
	var ctx = document.getElementById("overallBudgetpiechart").getContext('2d')
	var config = {
		type: 'pie',
		data: {
			datasets: [{
				data: [
					evapoPercent.toFixed(2),
					deficitPercent.toFixed(2),
					surplusPercent.toFixed(2)
				],
				backgroundColor: [
					'rgb(255, 2, 221)',
					'rgb(255, 55, 0)',
					'rgb(57, 155, 37)'
				],
				label: 'OverAll Budget Pie Chart (in Percentage %)'
			}],
			labels: [
				'Evapotraspiration',
				'Deficiency',
				'Surplus',
			]
		},
		options: {
			responsive: true
		}
	}
	var myChart = new Chart(ctx,config)
}
function sum(array_list)
{
	var total = 0
	for(i=0;i<array_list.length;i++)
	{
		total = total + Number(array_list[i])
	}
	return total.toFixed(2)
}