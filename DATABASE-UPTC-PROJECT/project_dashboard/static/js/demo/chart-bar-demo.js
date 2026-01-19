// Set new default font family and font color to mimic Bootstrap's default styling
Chart.defaults.global.defaultFontFamily = 'Nunito', '-apple-system,system-ui,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif';
Chart.defaults.global.defaultFontColor = '#858796';

function number_format(number, decimals, dec_point, thousands_sep) {
  // *     example: number_format(1234.56, 2, ',', ' ');
  // *     return: '1 234,56'
  number = (number + '').replace(',', '').replace(' ', '');
  var n = !isFinite(+number) ? 0 : +number,
    prec = !isFinite(+decimals) ? 0 : Math.abs(decimals),
    sep = (typeof thousands_sep === 'undefined') ? ',' : thousands_sep,
    dec = (typeof dec_point === 'undefined') ? '.' : dec_point,
    s = '',
    toFixedFix = function(n, prec) {
      var k = Math.pow(10, prec);
      return '' + Math.round(n * k) / k;
    };
  // Fix for IE parseFloat(0.55).toFixed(0) = 0;
  s = (prec ? toFixedFix(n, prec) : '' + Math.round(n)).split('.');
  if (s[0].length > 3) {
    s[0] = s[0].replace(/\B(?=(?:\d{3})+(?!\d))/g, sep);
  }
  if ((s[1] || '').length < prec) {
    s[1] = s[1] || '';
    s[1] += new Array(prec - s[1].length + 1).join('0');
  }
  return s.join(dec);
}

// Bar Chart Example
function crearGraficoNivel(datos) {
var ctx = document.getElementById("myBarChart");
var myBarChart = new Chart(ctx, {
  type: 'bar',
  data: {
    labels: datos.labels,
    datasets: [{
      label: "Número de estudiantes",
      backgroundColor: "#43a047",
      hoverBackgroundColor: "#2e59d9",
      borderColor: "#43a047",
      data: datos.data
    }],
  },
  options: {
    maintainAspectRatio: false,
    layout: {
      padding: {
        left: 10,
        right: 25,
        top: 25,
        bottom: 0
      }
    },
    scales: {
      xAxes: [{
 
        gridLines: {
          display: false,
          drawBorder: false
        },
        ticks: {
          maxTicksLimit: 6
        },
        maxBarThickness: 60,
      }],
      yAxes: [{
        ticks: {
          min: 0,
          max: 15000,
          maxTicksLimit: 5,
          padding: 10,
          // Include a dollar sign in the ticks
          callback: function(value, index, values) {
            return '' + number_format(value);
          }
        },
        gridLines: {
          color: "rgb(234, 236, 244)",
          zeroLineColor: "rgb(234, 236, 244)",
          drawBorder: false,
          borderDash: [2],
          zeroLineBorderDash: [2]
        }
      }],
    },
    legend: {
      display: false
    },
    tooltips: {
      titleMarginBottom: 10,
      titleFontColor: '#6e707e',
      titleFontSize: 14,
      backgroundColor: "rgb(255,255,255)",
      bodyFontColor: "#858796",
      borderColor: '#dddfeb',
      borderWidth: 1,
      xPadding: 15,
      yPadding: 15,
      displayColors: false,
      caretPadding: 10,
      callbacks: {
        label: function(tooltipItem, chart) {
          var datasetLabel = chart.datasets[tooltipItem.datasetIndex].label || '';
          return datasetLabel + ': ' + number_format(tooltipItem.yLabel);
        }
      }
    },
  }
});
}

function cargarDatosYDibujarNivel() {
  fetch('/api/nivel-academico')
    .then(response => {
      if (!response.ok) throw new Error('Respuesta de red no fue ok');
      return response.json();
    })
    .then(data => {
      crearGraficoNivel(data); // pie chart
    })
    .catch(error => console.error('Hubo un problema con la operación fetch:', error));
}

// Para asegurar que esta función se ejecute cuando la página cargue
document.addEventListener('DOMContentLoaded', cargarDatosYDibujarNivel);

/////barras de finanzas 
///Top 10 programas por valor recaudado

function crearGraficovalor(datos) {
var ctx = document.getElementById("myBarChart2");
var myBarChart2 = new Chart(ctx, {
  type: 'bar',
  data: {
    labels: datos.labels,
    datasets: [{
      label: "Valor recaudado",
      backgroundColor: "#43a047",
      hoverBackgroundColor: "#2e59d9",
      borderColor: "#43a047",
      data: datos.data
    }],
  },
  options: {
    maintainAspectRatio: false,
    layout: {
      padding: {
        left: 10,
        right: 25,
        top: 25,
        bottom: 0
      }
    },
    scales: {
      xAxes: [{
 
        gridLines: {
          display: false,
          drawBorder: false
        },
        ticks: {
          maxTicksLimit: 6
        },
        maxBarThickness: 60,
      }],
      yAxes: [{
        ticks: {
          beginAtZero: true,
          maxTicksLimit: 5,
          padding: 10,
          // Include a dollar sign in the ticks
          callback: function(value, index, values) {
            return '' + number_format(value);
          }
        },
        gridLines: {
          color: "rgb(234, 236, 244)",
          zeroLineColor: "rgb(234, 236, 244)",
          drawBorder: false,
          borderDash: [2],
          zeroLineBorderDash: [2]
        }
      }],
    },
    legend: {
      display: false
    },
    tooltips: {
      titleMarginBottom: 10,
      titleFontColor: '#6e707e',
      titleFontSize: 14,
      backgroundColor: "rgb(255,255,255)",
      bodyFontColor: "#858796",
      borderColor: '#dddfeb',
      borderWidth: 1,
      xPadding: 15,
      yPadding: 15,
      displayColors: false,
      caretPadding: 10,
      callbacks: {
        label: function(tooltipItem, chart) {
          var datasetLabel = chart.datasets[tooltipItem.datasetIndex].label || '';
          return datasetLabel + ': ' + number_format(tooltipItem.yLabel);
        }
      }
    },
  }
});
}

function cargarDatosYDibujarvalor() {
  fetch('/api/valor-recaudado')
    .then(response => {
      if (!response.ok) throw new Error('Respuesta de red no fue ok');
      return response.json();
    })
    .then(data => {
      crearGraficovalor(data); 
    })
    .catch(error => console.error('Hubo un problema con la operación fetch:', error));
}


//estudiantes que mas pagan 
// Gráfico: Ranking de estudiantes que más pagan (barras horizontales)
function crearGraficoEstudiantesPagan(datos) {
  var ctx = document.getElementById("myBarChart3");
  var myBarChart3 = new Chart(ctx, {
    type: 'horizontalBar',   // 👈 Aquí lo hacemos horizontal
    data: {
      labels: datos.labels,  // ["Nombre Apellido", ...]
      datasets: [{
        label: "Valor total matrícula",
        backgroundColor: "#23a2d4ff",
        hoverBackgroundColor: "#2e59d9",
        borderColor: "#43a047",
        data: datos.data
      }],
    },
    options: {
      maintainAspectRatio: false,
      layout: {
        padding: {
          left: 10,
          right: 25,
          top: 25,
          bottom: 0
        }
      },
      scales: {
        xAxes: [{
          ticks: {
            beginAtZero: true,
            maxTicksLimit: 5,
            padding: 10,
            callback: function(value, index, values) {
              return '' + number_format(value);
            }
          },
          gridLines: {
            color: "rgb(234, 236, 244)",
            zeroLineColor: "rgb(234, 236, 244)",
            drawBorder: false,
            borderDash: [2],
            zeroLineBorderDash: [2]
          }
        }],
        yAxes: [{
          gridLines: {
            display: false,
            drawBorder: false
          },
          ticks: {
            maxTicksLimit: 10 // por si hay muchos estudiantes
          }
        }]
      },
      legend: {
        display: false
      },
      tooltips: {
        titleMarginBottom: 10,
        titleFontColor: '#6e707e',
        titleFontSize: 14,
        backgroundColor: "rgb(255,255,255)",
        bodyFontColor: "#858796",
        borderColor: '#dddfeb',
        borderWidth: 1,
        xPadding: 15,
        yPadding: 15,
        displayColors: false,
        caretPadding: 10,
        callbacks: {
          label: function(tooltipItem, chart) {
            var datasetLabel = chart.datasets[tooltipItem.datasetIndex].label || '';
            // OJO: en horizontal, el valor está en xLabel
            return datasetLabel + ': ' + number_format(tooltipItem.xLabel);
          }
        }
      },
    }
  });
}

function cargarDatosYDibujarEstudiantesPagan() {
  fetch('/api/estudiantes-pagan')
    .then(response => {
      if (!response.ok) throw new Error('Respuesta de red no fue ok');
      return response.json();
    })
    .then(data => {
      crearGraficoEstudiantesPagan(data);
    })
    .catch(error => console.error('Hubo un problema con la operación fetch:', error));
}




// Para asegurar que esta función se ejecute cuando la página cargue


document.addEventListener('DOMContentLoaded', () => {
  cargarDatosYDibujarNivel();        // Gráfico 1
  cargarDatosYDibujarvalor();        // Gráfico 2
  cargarDatosYDibujarEstudiantesPagan(); //
});



function crearScatter(datos) {
  var ctx = document.getElementById("scatterChart").getContext("2d");

  const puntos = datos.programas.map(p => ({
    x: p.Total_Estudiantes,
    y: p.Valor_Promedio
  }));

  new Chart(ctx, {
    type: 'scatter',
    data: { datasets: [{
      label: "Tamaño vs Matrícula",
      data: puntos,
      backgroundColor: "#4e73df"
    }]},
    options: {
      scales: {
        x: { title: { display: true, text: "Total Estudiantes" }},
        y: { title: { display: true, text: "Valor Promedio Matrícula"}}
      }
    }
  });
}

