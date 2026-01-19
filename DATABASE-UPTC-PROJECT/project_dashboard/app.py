# app_anterior_1.py
from flask import Flask, render_template, request, jsonify
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO
import base64
from conection_mysql import  total_estudiantes, estudiantes_por_anio,distribucion_facultad,distribucion_sede,distribucion_jornada,estudiantes_nivel_academico,nombres_mas_comunes,apellidos_mas_comunes
from conection_mysql import top10_programas_estudiantes,total_programas_activos,sede_mas_estudiantes,estudiantes_por_programa
from conection_mysql import valor_total_recaudado, programa_mayor_recaudo,promedio_matricula_estudiante,promedio_matricula_programa,top10_programas_recaudo, recaudo_sede_facultad,ranking_estudiantes_pago, obtener_lista_valores_matricula,correlacion_programas



app = Flask(__name__)

#controlador
#Matrículas y perfil estudiantil
Total_estudiantes_matriculados = total_estudiantes()
print(Total_estudiantes_matriculados)
#_______grafica __________________________________________________________
estudiantesxanio= estudiantes_por_anio()
estudiantes_x_ano = pd.DataFrame(estudiantesxanio, columns=["Año_ingreso", "Total_Estudiantes"])

def obtener_datos_estudiantes_por_anio():
   
    filas = estudiantes_por_anio()  # lista de tuplas
    labels = [str(f[0]) for f in filas]          # años como strings para el eje X
    data = [int(f[1]) for f in filas]            # cantidades para las barras
    titulo = "Estudiantes por año de ingreso"
    return {'labels': labels, 'data': data, 'titulo': titulo}

# --- Endpoint: devuelve el JSON de los datos ---
@app.route('/api/estudiantes-por-anio')
def datos_estudiantes_por_anio_json():
    datos = obtener_datos_estudiantes_por_anio()
    return jsonify(datos)
#__________________________________________________________________________________________________

porcentaje_facul= distribucion_facultad()
Porcentaje_por_facultad=pd.DataFrame(porcentaje_facul, columns=["Nombre_facultad", "Porcentaje"])

def obtener_datos_porcentaje_facultad():
    filas = distribucion_facultad()  # [(Id_Facultad, Nombre_Facultad, Total, Porcentaje), ...]
    labels = [str(f[0] )for f in filas]                         # Nombre_Facultad
    data = [float(f[1]) for f in filas]           
    titulo = "Distribución porcentual por facultad"
    return {'labels': labels, 'data': data, 'titulo': titulo}


@app.route('/api/porcentaje-facultad')
def datos_porcentaje_facultad_json():
    return jsonify(obtener_datos_porcentaje_facultad())


Porcentaje_Sede=distribucion_sede()
Porcentaje_por_sede=pd.DataFrame(Porcentaje_Sede, columns=["Nombre_Sede", "Porcentaje"])

def obtener_datos_porcentaje_Sede():
    filas = distribucion_sede()  # [(Id_Facultad, Nombre_Facultad, Total, Porcentaje), ...]
    labels= [str(f[0] )for f in filas]                         # Nombre_Facultad
    data = [float(f[1]) for f in filas]           
    titulo = "Distribución porcentual por Sede"
    return {'labels': labels, 'data': data, 'titulo': titulo}


@app.route('/api/porcentaje-Sede')
def datos_porcentaje_Sede_json():
    return jsonify(obtener_datos_porcentaje_Sede())

#pie jornada


Porcentaje_Jornada=distribucion_jornada()
Porcentaje_por_jornada=pd.DataFrame(Porcentaje_Jornada, columns=["Jornada", "Porcentaje"])

def obtener_datos_porcentaje_jornada():
    filas = distribucion_jornada()  # [(Id_Facultad, Nombre_Facultad, Total, Porcentaje), ...]
    labels= [str(f[0] )for f in filas]                         # Nombre_Facultad
    data = [float(f[1]) for f in filas]           
    titulo = "Distribución porcentual por Jornrada"
    return {'labels': labels, 'data': data, 'titulo': titulo}


@app.route('/api/porcentaje-Jornada')
def datos_porcentaje_Jornada_json():
    return jsonify(obtener_datos_porcentaje_jornada())

# grafica de barras --------------------------------------------------------------------------------------
Estudiantes_nivel=estudiantes_nivel_academico()
estudiantes_por_nivel=pd.DataFrame(Estudiantes_nivel, columns=["Nivel_academico", "Total_estudiantes"])

def obtener_datos_estudiantes_nivel():
    filas = estudiantes_nivel_academico()
    labels= [str(f[0] )for f in filas]                        
    data = [float(f[1]) for f in filas]           
    titulo = "Cantidad de estudiantes por nivel academico"
    return {'labels': labels, 'data': data, 'titulo': titulo}


@app.route('/api/nivel-academico')
def datos_nivel_json():
    return jsonify(obtener_datos_estudiantes_nivel())


#tablas nombre y apellidos  comunes
Nombres = nombres_mas_comunes()
Top_nombre_mas_comunes = pd.DataFrame(Nombres, columns=["Nombre", "Cantidad_estudiantes"])
print(Top_nombre_mas_comunes)

Apellidos = apellidos_mas_comunes()
Top_apellidos_mas_comunes = pd.DataFrame(Apellidos, columns=["Apellido", "Cantidad_estudiantes"])



#Programas y cobertura académica

Total_programas=total_programas_activos()
print(Total_programas)

Sedes_con_mas_estudiantes= sede_mas_estudiantes()
Nombre_sede = Sedes_con_mas_estudiantes[0] if Sedes_con_mas_estudiantes else "Sin datos"
print (Nombre_sede)

resultados = top10_programas_estudiantes()
Top_programas_mas_estudiantes = pd.DataFrame(resultados, columns=["Nombre_programa", "Estudiantes_matriculados"])
print(Top_programas_mas_estudiantes)


#moda, media, mediana 

programas = estudiantes_por_programa()
df_programas = pd.DataFrame(programas, columns=["Nombre_Programa", "Total_estudiantes"])

media = df_programas["Total_estudiantes"].mean()
print (media)
mediana = df_programas["Total_estudiantes"].median()
print (mediana)
moda_valor = df_programas["Total_estudiantes"].mode()[0]       # el número más repetido
programa_moda = df_programas[df_programas["Total_estudiantes"] == moda_valor]["Nombre_Programa"].values

print(programa_moda)

#Finanzas y recaudo

Total_recaudado=valor_total_recaudado()


programa_recaudo = programa_mayor_recaudo()
nombre_programa = programa_recaudo[0] if programa_recaudo else "Sin datos"


Promedio_estudiante=promedio_matricula_estudiante()

#7 Top 10 programas por valor recaudado

Top_program_recuado=top10_programas_recaudo()
programa_mas_recaudo=pd.DataFrame(Top_program_recuado, columns=["Programa", "Valor_por_programa"])

def obtener_datos_programa():
    filas =top10_programas_recaudo()
    labels= [str(f[0] )for f in filas]                        
    data = [float(f[1]) for f in filas]           
    titulo = "Top 10 programas por valor recaudado"
    return {'labels': labels, 'data': data, 'titulo': titulo}


@app.route('/api/valor-recaudado')
def datos_recaudo_json():
    return jsonify(obtener_datos_programa())

#recaudo sede-faculta

sede_facultad = recaudo_sede_facultad()
Recaudo_x_sede = pd.DataFrame(sede_facultad, columns=["Nombre_sede", "Nombre_facultad","Recaudo_Total"])

#estudiantea ue mas paggan 

Top_estudiantes_pagan=ranking_estudiantes_pago()
estudiantes_mas_pagan=pd.DataFrame(Top_estudiantes_pagan, columns=["First_name","Last_name", "Valor_Total_Matricula"])

def obtener_datos_estudiantes_pagan():
    filas = ranking_estudiantes_pago()
    labels = [f"{f[0]} {f[1]}" for f in filas]                       
    data = [float(f[2]) for f in filas]           
    titulo = "Ranking de estudiantes que más pagan"
    return {'labels': labels, 'data': data, 'titulo': titulo}


@app.route('/api/estudiantes-pagan')
def datos_pagan_json():
    return jsonify(obtener_datos_estudiantes_pagan())



#promedio, min y max por programa

promedio = promedio_matricula_programa()
Promedio_x_programa = pd.DataFrame(promedio, columns=["Nombre_Programa", "Valor_promedio", "Valor_Minimo","Valor_maximo","Total_Matriculas"])


##calcular cuartiles


def obtener_datos_cuartiles_matricula():
    valores = obtener_lista_valores_matricula()
    df = pd.DataFrame(valores, columns=["Valor_matricula"])

    # Calcular cuartiles
    
    Q1 = df["Valor_matricula"].quantile(0.25)
    Q2 = df["Valor_matricula"].quantile(0.50)
    Q3 = df["Valor_matricula"].quantile(0.75)

    # Preparar JSON para chart.js
    labels = ["Q1 (25%)", "Mediana (Q2)", "Q3 (75%)"]
    data = [Q1, Q2, Q3]
    titulo = "Cuartiles del valor de la matrícula"

    return {'labels': labels, 'data': data, 'titulo': titulo}


@app.route('/api/cuartiles-matricula')
def datos_cuartiles_matricula_json():
    datos = obtener_datos_cuartiles_matricula()
    return jsonify(datos)


###correlacion

def obtener_correlacion_programas():
    datos = correlacion_programas()
    df = pd.DataFrame(datos, columns=["Programa", "Total_Estudiantes", "Valor_Promedio"])

    # Correlación de Pearson (convertimos a float por si acaso)
    r = float(df["Total_Estudiantes"].corr(df["Valor_Promedio"], method='pearson'))

    # Convertir columnas a tipos nativos para evitar errores con jsonify
    df["Total_Estudiantes"] = df["Total_Estudiantes"].astype(int)
    df["Valor_Promedio"] = df["Valor_Promedio"].astype(float)

    print("Correlación r:", r)
    return round(r, 3), df

@app.route('/api/correlacion-programas')
def api_correlacion_programas():
    r, df = obtener_correlacion_programas()

    # Convertimos el DF a JSON compatible
    programas_json = df.to_dict(orient="records")

    return jsonify({
        "correlacion": r,
        "programas": programas_json
    })

# ---------------------------------------------------------------

@app.route("/")

#Matrículas y perfil estudiantil

def index():
    

    # Pasamos los datos a la plantilla HTML
    return render_template(
        "index.html",
        #max_productos=max_productos,
        Total_estudiantes_matriculados=Total_estudiantes_matriculados,
       
        Top_nombre_mas_comunes_rows=Top_nombre_mas_comunes.to_dict(orient="records"),
        columns_nombres=list(Top_nombre_mas_comunes.columns),
        Top_apellidos_mas_comunes_rows=Top_apellidos_mas_comunes.to_dict(orient="records"),
        columns_apellidos=list(Top_apellidos_mas_comunes.columns))

        #total_empleados=total_empleados, pie_chart=pie_chart,productos_por_categoria_rows=productos_por_categoria.to_dict(orient="records")
    

@app.route('/charts.html')

#Programas y cobertura académica

def charts():
    return render_template('charts.html',Total_programas=Total_programas,Nombre_sede=Nombre_sede,Top_programas_mas_estudiantes_rows=Top_programas_mas_estudiantes.to_dict(orient="records"),
        columns_programas=list(Top_programas_mas_estudiantes.columns),media=media ,mediana=mediana,moda_valor=moda_valor,
        
        )

  

@app.route('/tables.html')



def tables():
    return render_template ('tables.html',Total_recaudado=Total_recaudado, nombre_programa=nombre_programa, Promedio_estudiante =Promedio_estudiante ,Top_programas_mas_estudiantes_rows=Top_programas_mas_estudiantes.to_dict(orient="records"),
        columns_programas=list(Top_programas_mas_estudiantes.columns),
        Recaudo_x_sede_rows=Recaudo_x_sede.to_dict(orient="records"),
        columns_sedefacultad=list(Recaudo_x_sede.columns),
        Promedio_x_programa_rows= Promedio_x_programa.to_dict(orient="records"),
        columns_promedio=list(Promedio_x_programa.columns),
        
        )



if __name__ == "__main__":
    app.run(port=3000, debug=True)