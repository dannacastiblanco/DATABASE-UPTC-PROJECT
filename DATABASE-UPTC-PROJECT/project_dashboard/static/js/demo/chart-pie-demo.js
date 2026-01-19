// Set new default font family and font color to mimic Bootstrap's default styling
Chart.defaults.global.defaultFontFamily = 'Nunito', '-apple-system,system-ui,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif';
Chart.defaults.global.defaultFontColor = '#858796';

// Pie Chart Example


function crearGraficofacultad(datos) {
var ctx = document.getElementById("myPieChart");
var myPieChart = new Chart(ctx, {
  type: 'doughnut',
  data: {
    labels: datos.labels,
    datasets: [{
      data: datos.data,
      backgroundColor: ['#e8f5e9', // verde muy claro
  '#c8e6c9',
  '#a5d6a7',
  '#81c784',
  '#66bb6a',
  '#4caf50',
  '#43a047',
  '#388e3c',
  '#2e7d32',
  '#1b5e20',
  '#9ccc65',
  '#7cb342',
  '#558b2f',
  '#33691e',
  '#004d40'],
      hoverBackgroundColor: ['#ffee58', // amarillo vivo
  '#ffeb3b', // amarillo puro
  '#fdd835', // dorado
  '#fbc02d', // dorado medio
  '#f9a825', // dorado oscuro
  '#f57f17', // ámbar intenso
  '#ffb74d', // naranja suave
  '#ffa726', // naranja medio
  '#ff9800'],
      hoverBorderColor: "rgba(234, 236, 244, 1)",
    }],
  },
  options: {
    maintainAspectRatio: false,
    tooltips: {
      backgroundColor: "rgb(255,255,255)",
      bodyFontColor: "#858796",
      borderColor: '#dddfeb',
      borderWidth: 1,
      xPadding: 15,
      yPadding: 15,
      displayColors: false,
      caretPadding: 10,
    },
    legend: {
      display: false
    },
    cutoutPercentage: 80,
  },
});
}

function cargarDatosYDibujarFacultad() {
  fetch('/api/porcentaje-facultad')
    .then(response => {
      if (!response.ok) throw new Error('Respuesta de red no fue ok');
      return response.json();
    })
    .then(data => {
      crearGraficofacultad(data); // pie chart
    })
    .catch(error => console.error('Hubo un problema con la operación fetch:', error));
}

// Para asegurar que esta función se ejecute cuando la página cargue
document.addEventListener('DOMContentLoaded', cargarDatosYDibujarFacultad);






// distrubucion por sede 

function crearGraficoSede(datos) {
var ctx = document.getElementById("myPieChart2");
var myPieChart2 = new Chart(ctx, {
  type: 'doughnut',
  data: {
    labels: datos.labels,
    datasets: [{
      data: datos.data,
      backgroundColor: [  '#e3f2fd', '#bbdefb', '#90caf9', '#64b5f6', '#42a5f5',
                           '#2196f3', '#1e88e5', '#1976d2', '#1565c0', '#0d47a1',
                             '#82b1ff', '#448aff', '#2979ff', '#2962ff', '#003366',
                             '#b3e5fc', '#81d4fa', '#4fc3f7', '#29b6f6', '#039be5',
                             '#0288d1', '#0277bd', '#01579b'],
      hoverBackgroundColor: [   '#c8e6c9',
  '#a5d6a7',
  '#81c784',
  '#66bb6a',
  '#4caf50',
  '#43a047',
  '#388e3c',
  '#2e7d32',
  '#1b5e20',
  '#9ccc65',
  '#7cb342',
  '#558b2f',
  '#33691e',
  '#004d40'],
      hoverBorderColor: "rgba(234, 236, 244, 1)",
    }],
  },
  options: {
    maintainAspectRatio: false,
    tooltips: {
      backgroundColor: "rgb(255,255,255)",
      bodyFontColor: "#858796",
      borderColor: '#dddfeb',
      borderWidth: 1,
      xPadding: 15,
      yPadding: 15,
      displayColors: false,
      caretPadding: 10,
    },
    legend: {
      display: false
    },
    cutoutPercentage: 80,
  },
});
}

function cargarDatosYDibujarSede() {
  fetch('/api/porcentaje-Sede')
    .then(response => {
      if (!response.ok) throw new Error('Respuesta de red no fue ok');
      return response.json();
    })
    .then(data => {
      crearGraficoSede(data); // pie chart
    })
    .catch(error => console.error('Hubo un problema con la operación fetch:', error));
}




// distrubucion por jornada 
function crearGraficoJornada(datos) {
var ctx = document.getElementById("myPieChart3");
var myPieChart3 = new Chart(ctx, {
  type: 'doughnut',
  data: {
    labels: datos.labels,
    datasets: [{
      data: datos.data,
      backgroundColor: ['#fff9c4',
  '#ffeb3b', // amarillo puro
  '#fbc02d', // dorado medio
  '#f9a825', // dorado oscuro
  '#f57f17', // ámbar intenso
  '#ffb74d', // naranja suave
  '#ffa726', // naranja medio
  '#ff9800'],
      hoverBackgroundColor: ['#2196f3', '#1e88e5', '#1976d2', '#1565c0', '#0d47a1',
                             '#82b1ff', '#448aff', '#2979ff', '#2962ff', '#003366',
                             '#b3e5fc', '#81d4fa', '#4fc3f7', '#29b6f6', '#039be5',
                             '#0288d1', '#0277bd', '#01579b'],
      hoverBorderColor: "rgba(234, 236, 244, 1)",
    }],
  },
  options: {
    maintainAspectRatio: false,
    tooltips: {
      backgroundColor: "rgb(255,255,255)",
      bodyFontColor: "#858796",
      borderColor: '#dddfeb',
      borderWidth: 1,
      xPadding: 15,
      yPadding: 15,
      displayColors: false,
      caretPadding: 10,
    },
    legend: {
      display: false
    },
    cutoutPercentage: 80,
  },
});
}

function cargarDatosYDibujarJornada() {
  fetch('/api/porcentaje-Jornada')
    .then(response => {
      if (!response.ok) throw new Error('Respuesta de red no fue ok');
      return response.json();
    })
    .then(data => {
      crearGraficoJornada(data); // pie chart
    })
    .catch(error => console.error('Hubo un problema con la operación fetch:', error));
}


// Para asegurar que esta función se ejecute cuando la página cargue
document.addEventListener('DOMContentLoaded', () => {
  cargarDatosYDibujarFacultad();
  cargarDatosYDibujarSede();
  cargarDatosYDibujarJornada()

});
