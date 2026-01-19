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

// Area Chart Example
function crearGrafico(datos) {
var ctx = document.getElementById("myAreaChart");
var myLineChart = new Chart(ctx, {
  type: 'line',
  data: {
    labels: datos.labels,
    datasets: [{
      label: datos.titulo,
      lineTension: 0.3,
      backgroundColor: "rgba(78, 115, 223, 0.05)",
      borderColor: "rgba(78, 115, 223, 1)",
      pointRadius: 3,
      pointBackgroundColor: "rgba(78, 115, 223, 1)",
      pointBorderColor: "rgba(78, 115, 223, 1)",
      pointHoverRadius: 3,
      pointHoverBackgroundColor: "rgba(78, 115, 223, 1)",
      pointHoverBorderColor: "rgba(78, 115, 223, 1)",
      pointHitRadius: 10,
      pointBorderWidth: 2,
      data: datos.data,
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
        time: {
          unit: 'date'
        },
        gridLines: {
          display: false,
          drawBorder: false
        },
        ticks: {
          maxTicksLimit: 7
        }
      }],
      yAxes: [{
        ticks: {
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
      backgroundColor: "rgb(255,255,255)",
      bodyFontColor: "#858796",
      titleMarginBottom: 10,
      titleFontColor: '#6e707e',
      titleFontSize: 14,
      borderColor: '#dddfeb',
      borderWidth: 1,
      xPadding: 15,
      yPadding: 15,
      displayColors: false,
      intersect: false,
      mode: 'index',
      caretPadding: 10,
      callbacks: {
        label: function(tooltipItem, chart) {
          var datasetLabel = chart.datasets[tooltipItem.datasetIndex].label || '';
          return datasetLabel + ':' + number_format(tooltipItem.yLabel);
        }
      }
    }
  }
});

}

// Lógica para obtener los datos de Flask y llamar a crearGrafico
function cargarDatosYDibujar() {
  // La llamada fetch va a la ruta que definiste en Flask
  fetch('/api/estudiantes-por-anio')  // <-- antes: '/api/datos-grafico'
    .then(response => {
      if (!response.ok) {
        throw new Error('Respuesta de red no fue ok');
      }
      return response.json(); // Convierte la respuesta JSON a un objeto JavaScript
    })
    .then(data => {
      // Cuando los datos llegan, llama a la función para crear el gráfico
      crearGrafico(data);
    })
    .catch(error => {
      console.error('Hubo un problema con la operación fetch:', error);
    });
}


// Area Chart: Cuartiles de Matrícula
function crearGraficoCuartiles(datos) {
  var ctx = document.getElementById("myCuartilesAreaChart");
  var myLineChart = new Chart(ctx, {
    type: 'line',
    data: {
      labels: datos.labels,
      datasets: [{
        label: datos.titulo,
        lineTension: 0.3,
        backgroundColor: "rgba(78, 115, 223, 0.05)", 
        borderColor:"rgba(255, 193, 22, 1)",
        pointRadius: 3,
        pointBackgroundColor: "rgba(255, 193, 22, 1)",
        pointBorderColor: "rgba(255, 193, 22, 1)",
        pointHoverRadius: 3,
        pointHoverBackgroundColor: "rgba(204, 95, 12, 1)",
        pointHoverBorderColor: "rgba(226, 142, 17, 1)",
        pointHitRadius: 10,
        pointBorderWidth: 2,
        data: datos.data
      }],
    },
    options: {
      maintainAspectRatio: false,
      layout: {
        padding: { left: 10, right: 25, top: 25, bottom: 0 }
      },
      scales: {
        xAxes: [{
          gridLines: { display: false, drawBorder: false },
          ticks: { maxTicksLimit: 7 }
        }],
        yAxes: [{
          ticks: {
            padding: 10,
            callback: function(value) {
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
        }]
      },
      legend: { display: false },
      tooltips: {
        backgroundColor: "rgb(255,255,255)",
        bodyFontColor: "#858796",
        titleMarginBottom: 10,
        titleFontColor: '#d4be66ff',
        titleFontSize: 14,
        borderColor: '#dddfeb',
        borderWidth: 1,
        xPadding: 15,
        yPadding: 15,
        displayColors: false,
        intersect: false,
        mode: 'index',
        caretPadding: 10,
        callbacks: {
          label: function(tooltipItem, chart) {
            var datasetLabel = chart.datasets[tooltipItem.datasetIndex].label || '';
            return datasetLabel + ': ' + number_format(tooltipItem.yLabel);
          }
        }
      }
    }
  });
}

// Fetch para los cuartiles
function cargarDatosYDibujarCuartiles() {
  fetch('/api/cuartiles-matricula')
    .then(response => response.json())
    .then(data => crearGraficoCuartiles(data))
    .catch(error => console.error(error));
}




function crearGraficoScatter(datos) {
  var ctx = document.getElementById("scatterChart").getContext("2d");

  // datos.programas viene del backend: [{Programa, Total_Estudiantes, Valor_Promedio}, ...]
  const puntos = datos.programas.map(p => ({
    x: p.Total_Estudiantes,
    y: p.Valor_Promedio,
    label: p.Programa
  }));

  const labelsProgramas = datos.programas.map(p => p.Programa);

  new Chart(ctx, {
    type: 'scatter',
    data: {
      labels: labelsProgramas,
      datasets: [{
        label: "Tamaño vs Matrícula",
        data: puntos,
        backgroundColor: "rgba(241, 21, 9, 0.94)",
        borderColor: "rgba(255, 0, 0, 1)",
        pointRadius: 5,
        pointHoverRadius: 7,
        pointBorderWidth: 2,
      }]
    },
    options: {
      maintainAspectRatio: false,

      // 👇 AQUI VA EL TITULO CON r
      title: {
        display: true,
        text: "Tamaño vs Matrícula (r = " + datos.correlacion + ")",
        fontStyle: 'bold',
        fontSize: 16
      },

      layout: {
        padding: { left: 10, right: 25, top: 25, bottom: 0 }
      },
      scales: {
        xAxes: [{
          ticks: { padding: 10 },
          scaleLabel: {
            display: true,
            labelString: "Total Estudiantes"
          },
          gridLines: {
            color: "rgb(234, 236, 244)",
            zeroLineColor: "rgb(234, 236, 244)"
          }
        }],
        yAxes: [{
          ticks: {
            padding: 10,
            callback: function(value) { 
              return '' + number_format(value); 
            }
          },
          scaleLabel: {
            display: true,
            labelString: "Valor Promedio Matrícula"
          },
          gridLines: {
            color: "rgb(234, 236, 244)",
            zeroLineColor: "rgb(234, 236, 244)"
          }
        }]
      },
      tooltips: {
        backgroundColor: "rgb(255,255,255)",
        bodyFontColor: "#858796",
        borderColor: '#dddfeb',
        borderWidth: 1,
        xPadding: 15,
        yPadding: 15,
        displayColors: false,
        callbacks: {
          label: function(tooltipItem, data) {
            const idx = tooltipItem.index;
            const nombre = data.labels[idx];
            const estudiantes = tooltipItem.xLabel;
            const valor = tooltipItem.yLabel;

            return [
              nombre,
              "Estudiantes: " + estudiantes,
              "Promedio: $" + number_format(valor)
            ];
          }
        }
      }
    }
  });
}

function cargarScatter() {
  fetch('/api/correlacion-programas')
    .then(response => {
      if (!response.ok) throw new Error('Error al obtener datos');
      return response.json();
    })
    .then(data => {
      console.log("Datos scatter:", data); // para verificar que llega bien
      crearGraficoScatter(data);
    })
    .catch(err => console.error(err));
}


function cargarScatter() {
  fetch('/api/correlacion-programas')
    .then(response => {
      if (!response.ok) throw new Error('Error al obtener datos');
      return response.json();
    })
    .then(data => {
      crearGraficoScatter(data);
    })
    .catch(err => console.error(err));
}




document.addEventListener('DOMContentLoaded', function () {
    cargarDatosYDibujarCuartiles();   // ← gráfica de CUARTILES (área)
    cargarDatosYDibujar(); 
    cargarScatter()   ;        // ← tu gráfica de estudiantes por año
});

