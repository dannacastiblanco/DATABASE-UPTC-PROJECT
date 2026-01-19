import mysql.connector

def obtener_conexion():
    """Crea y devuelve la conexión a la base de datos."""
    conexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="1518",
        database="database_uptc_project"
    )
    return conexion
# ============================================
# FUNCIONES PARA VISTAS 
# ============================================

# 1. Total de estudiantes matriculados
def total_estudiantes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_total_estudiantes;")
    resultado = cursor.fetchone()
    cursor.close()
    conexion.close()
    return resultado[0] if resultado else 0


# 2. Total de programas activos
def total_programas_activos():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_programas_activos;")
    resultado = cursor.fetchone()
    cursor.close()
    conexion.close()
    return resultado[0] if resultado else 0


# 3. Valor total recaudado en matrículas
def valor_total_recaudado():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_total_recaudado;")
    resultado = cursor.fetchone()
    cursor.close()
    conexion.close()
    resultado_final = resultado[0] if resultado else 0
    return f"${resultado_final:,.2f}"


# 4. Programa con mayor valor total recaudado
def programa_mayor_recaudo():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_programa_mayor_recaudo;")
    resultado = cursor.fetchone()
    cursor.close()
    conexion.close()
    return resultado  # (Programa, Id_Programa, Valor_por_Programa)


# 5. Sede con mayor número de estudiantes matriculados
def sede_mas_estudiantes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_sede_mas_estudiantes;")
    resultado = cursor.fetchone()
    cursor.close()
    conexion.close()
    return resultado  # (Sede, Id_Sede, Estudiantes_Matriculados)


## falta otra consulta, para lo  otro kpi

# 6. Top 10 programas con mayor número de estudiantes
def top10_programas_estudiantes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_top10_programas_estudiantes;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Nombre_Programa, Id_Programa, Estudiantes_Matriculados)


# 7. Top 10 programas con mayor valor total recaudado
def top10_programas_recaudo():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_top10_programas_recaudo;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Programa, Id_Programa, Valor_por_Programa)


# 8. Recaudo total por sede y facultad
def recaudo_sede_facultad():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_recaudo_sede_facultad;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Id_Sede, Nombre_Sede, Id_Facultad, Nombre_Facultad, Recaudo_Total)


# 9. Ranking de estudiantes que más pagan
def ranking_estudiantes_pago():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_ranking_estudiantes_pago;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Cod_Estudiante, First_name, Last_name, Valor_Total_Matricula)


# 10. Distribución porcentual de estudiantes por facultad
def distribucion_facultad():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_distribucion_facultad;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Id_Facultad, Nombre_Facultad, Total_Estudiantes, Porcentaje)


# 11. Distribución porcentual por sede
def distribucion_sede():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_distribucion_sede;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Id_Sede, Nombre_Sede, Total_Estudiantes, Porcentaje)


# 12. Distribución porcentual por jornada
def distribucion_jornada():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_distribucion_jornada;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Jornada, Total_Estudiantes, Porcentaje)


# 13. Estudiantes por nivel académico
def estudiantes_nivel_academico():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_estudiantes_nivel_academico;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Nivel_Academico, Total_Estudiantes)


# 14. Estudiantes agrupados por año de ingreso
def estudiantes_por_anio():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_estudiantes_por_anio;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Año_ingreso, Total_Estudiantes)


# 15. Apellidos más comunes
def apellidos_mas_comunes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_apellidos_mas_comunes;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Apellido, Total_Estudiantes)


# 16. Nombres más comunes
def nombres_mas_comunes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_nombres_mas_comunes;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados  # Lista de (Nombre, Total_Estudiantes)


# 17. Valor promedio de matrícula por programa
def promedio_matricula_programa():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_promedio_matrícula_programa;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return resultados
#18  Valor promedio de matrícula por estudiante



def promedio_matricula_estudiante():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM v_promedio_matrícula_estudiante;")
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    resultado_final =  resultados[0] if resultados else 0
    return f"${resultado_final[0]:,.2f}"


def estudiantes_por_programa():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT *FROM estudiante_por_programa")
    data = cursor.fetchall()
    cursor.close()
    conexion.close()
    return data

###cuartiles
def obtener_lista_valores_matricula():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT Valor_matricula FROM MATRICULA;")
    datos = cursor.fetchall()
    cursor.close()
    conexion.close()

    # flatten -> [3500000, 2800000, 4000000...]
    return [d[0] for d in datos]

#correlacion
def correlacion_programas():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT  *FROM correlacion")
    rows = cursor.fetchall()
    cursor.close()
    conexion.close()
    return rows