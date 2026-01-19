import csv
import pandas as pd
import random
import json
import unidecode

# ============================================================================
# FUNCIONES DE NORMALIZACIÓN DE TABLAS
# ============================================================================

def get_facultad_table(df):
    """Extrae y asigna IDs únicos a las facultades."""
    facultad_table = df[['NOMBRE_FACULTAD']].drop_duplicates().reset_index(drop=True)
    facultad_table.insert(0, 'id_facultad', facultad_table.index + 1)
    return facultad_table

def get_sede_table(df):
    """Extrae y asigna IDs únicos a las sedes."""
    sede_table = df[['NOMBRE_SEDE']].drop_duplicates().reset_index(drop=True)
    sede_table.insert(0, 'id_sede', sede_table.index + 1)
    return sede_table

def get_programa_table(df):
    """
    Extrae programas únicos y los relaciona con facultades y sedes mediante IDs. """
    programa_table = df[['NOMBRE_PROGRAMA', 'NIVEL ACADÉMICO', 'NOMBRE_FACULTAD', 
                         'JORNADA', 'NOMBRE_SEDE']].drop_duplicates().reset_index(drop=True)
    programa_table.insert(0, 'id_programa', programa_table.index + 1)

    facultad_table = get_facultad_table(df)
    sede_table = get_sede_table(df)

    # Relacionar programa con facultad
    programa_table = programa_table.merge(facultad_table, on='NOMBRE_FACULTAD', how='left')
    programa_table.rename(columns={'id_facultad': 'FACULTAD_ID'}, inplace=True)
    programa_table.drop(columns=['NOMBRE_FACULTAD'], inplace=True)
    
    # Relacionar programa con sede
    programa_table = programa_table.merge(sede_table, on='NOMBRE_SEDE', how='left')
    programa_table.rename(columns={'id_sede': 'SEDE_ID'}, inplace=True)
    programa_table.drop(columns=['NOMBRE_SEDE'], inplace=True)

    return programa_table, facultad_table, sede_table


# ============================================================================
# FUNCIONES DE GENERACIÓN DE DATOS
# ============================================================================

def generate_unique_code(valid_periods, code_set):
    
    #Genera un código único de estudiante combinando:
    #Un período aleatorio de la lista (ej: '20191')
    #Un sufijo de 4 dígitos aleatorios (ej: '0185')
    #Resultado ejemplo: '201910185'
    
    while True:
        period = random.choice(valid_periods)
        random_suffix = f"{random.randint(0, 9999):04d}"
        code = f"{period}{random_suffix}"
        
        if code not in code_set:
            code_set.add(code)
            return code


def generate_unique_email(first, last, email_set):
    
   # Genera un email único en formato: nombre.apellido@uptc.edu.co
   # Si existe duplicado, agrega un número al final.
    
    first_norm = unidecode.unidecode(first).lower().split()[0]
    last_norm = unidecode.unidecode(last).lower().split()[0]
    base_email = f"{first_norm}.{last_norm}@uptc.edu.co"
    
    if base_email not in email_set:
        email_set.add(base_email)
        return base_email
    
    counter = 1
    while True:
        new_email = f"{first_norm}.{last_norm}{counter}@uptc.edu.co"
        if new_email not in email_set:
            email_set.add(new_email)
            return new_email
        counter += 1


def parse_period_to_code(period_str):
    
#Convierte texto de período a código numérico.
    #Ejemplo: 'SEGUNDO SEMESTRE DE 2023' -> '20232'
    
    parts = str(period_str).upper().split()
    if len(parts) < 3 or len(parts) > 4:
        return None
    
    if parts[0] == "PRIMER":
        semester = "1"
    elif parts[0] == "SEGUNDO":
        semester = "2"
    else:
        return None
    
    year = parts[-1]
    if not year.isdigit() or len(year) != 4:
        return None
    
    if parts[1] != "SEMESTRE":
        return None
    
    if len(parts) == 4 and parts[2] != "DE":
        return None
    
    return f"{year}{semester}"


def generate_randomized_tuitions(total_value, num_students):
    
    #Divide un valor total de matrícula entre N estudiantes de forma aleatoria,
    #garantizando que la suma sea exactamente el valor total.
    
    if num_students <= 0:
        return []
    if total_value == 0:
        return [0.0] * num_students

    # Generar pesos aleatorios para cada estudiante
    weights = [random.uniform(0.7, 1.3) for _ in range(num_students)]
    sum_weights = sum(weights)
    
    # Calcular matrículas proporcionales
    unrounded_tuitions = [(w / sum_weights) * total_value for w in weights]
    tuitions = [round(t, 2) for t in unrounded_tuitions]
    
    # Ajustar el último valor para corregir diferencias de redondeo
    current_sum = sum(tuitions)
    remainder = round(total_value - current_sum, 2)
    tuitions[-1] = round(tuitions[-1] + remainder, 2)
    
    random.shuffle(tuitions)
    return tuitions


# ============================================================================
# FUNCIÓN PRINCIPAL DE GENERACIÓN
# ============================================================================

def generate_students_and_enrollments(df, first_names_list, last_names_list, valid_periods):
    """
    Genera estudiantes y matrículas a partir de datos filtrados.
    
    """
    
    # Normalizar y preparar tablas relacionales
    programa_table, facultad_table, sede_table = get_programa_table(df)

    # Combinar DataFrames para obtener IDs
    df = df.merge(facultad_table.rename(columns={'id_facultad': 'FACULTAD_ID'}),
                  on='NOMBRE_FACULTAD', how='left')
    df = df.merge(sede_table.rename(columns={'id_sede': 'SEDE_ID'}),
                  on='NOMBRE_SEDE', how='left')
    
    program_merge_keys = ['NOMBRE_PROGRAMA', 'NIVEL ACADÉMICO', 'JORNADA', 'FACULTAD_ID', 'SEDE_ID']
    df_full = df.merge(programa_table[program_merge_keys + ['id_programa']],
                       on=program_merge_keys, how='left')

    # Inicializar estructuras de datos
    students_list = []
    student_program_list = []
    student_code_set = set()
    email_set = set()
    current_enrollment_id = 1

    # Generar estudiantes y matrículas por cada fila del DataFrame
    for _, row in df_full.iterrows():
        try:
            num_students = int(row['CANTIDAD_MATRICULADOS'])
            program_id = int(row['id_programa'])
            
            # Procesar valor de matrícula
            tuition_str = str(row['VALOR_MATRICULA'])
            tuition_clean_str = tuition_str.replace(",", "").replace(".", "").replace("$", "").strip()
            tuition_total = pd.to_numeric(tuition_clean_str, errors='coerce')
            
            # Convertir período a código
            period_code = parse_period_to_code(str(row['PERIODO']))
            if not period_code:
                continue

        except (KeyError, ValueError):
            continue

        # Generar lista de matrículas individuales
        if num_students > 0 and pd.notna(tuition_total):
            individual_tuitions_list = generate_randomized_tuitions(tuition_total, num_students)
        else:
            individual_tuitions_list = [0.0] * num_students

        # Crear estudiantes y sus matrículas
        for i in range(num_students):
            first_name = random.choice(first_names_list)
            last_name = random.choice(last_names_list)
            student_code = generate_unique_code(valid_periods, student_code_set)
            email = generate_unique_email(first_name, last_name, email_set)

            students_list.append({
                'student_code': student_code,
                'first_name': first_name,
                'last_name': last_name,
                'email': email
            })

            student_program_list.append({
                'id': current_enrollment_id,
                'student_id': student_code,
                'program_id': program_id,
                'tuition_value': individual_tuitions_list[i],
                'period': period_code
            })

            current_enrollment_id += 1

    # Crear DataFrames y eliminar duplicados
    students_df = pd.DataFrame(students_list).drop_duplicates(subset=['student_code'])
    student_program_df = pd.DataFrame(student_program_list)

    return students_df, student_program_df, facultad_table, sede_table, programa_table


# ============================================================================
# EJECUCIÓN PRINCIPAL
# ============================================================================

if __name__ == "__main__":

    # Configuración: períodos válidos para códigos de estudiante
    VALID_PERIODS_FOR_CODES = [
        '20191', '20192',
        '20201', '20202',
        '20211', '20212',
        '20221', '20222',
        '20231', '20232'
    ]

    # Cargar y filtrar datos por período específico
    TARGET_PERIODO = 'SEGUNDO SEMESTRE DE 2023'
    
    try:
        df_full_data = pd.read_csv('./initial-data/data-uptc.csv')
        df_filtered = df_full_data[df_full_data['PERIODO'] == TARGET_PERIODO].copy()
        
        if df_filtered.empty:
            print(f"No se encontraron datos para el periodo '{TARGET_PERIODO}'")
            exit()
            
        total_students = pd.to_numeric(df_filtered['CANTIDAD_MATRICULADOS'], errors='coerce').sum()
        print(f"Total de estudiantes a generar: {total_students:,.0f}")
        
    except FileNotFoundError:
        print("Error: Archivo 'data-uptc.csv' no encontrado")
        exit()

    # Cargar listas de nombres y apellidos
    try:
        first_names_list = pd.read_csv('./generated/first_names.csv')['first_name'].tolist()
        last_names_list = pd.read_csv('./generated/last_names.csv')['last_name'].tolist()
    except (FileNotFoundError, KeyError):
        first_names_list = ['Juan', 'Maria', 'Jose']
        last_names_list = ['Garcia', 'Rodriguez', 'Lopez']

    # Generar datos
    student_df, student_program_df, facultad_df, sede_df, programa_df = \
        generate_students_and_enrollments(
            df_filtered,
            first_names_list,
            last_names_list,
            VALID_PERIODS_FOR_CODES
        )

    # Mostrar resumen de resultados
    print(f"\nEstudiantes únicos generados: {len(student_df)}")
    print(f"Matrículas generadas: {len(student_program_df)}")

    # Guardar archivos CSV
    facultad_df.to_csv('facultad.csv', index=False, encoding='utf-8')
    sede_df.to_csv('sede.csv', index=False, encoding='utf-8')
    programa_df.to_csv('programa.csv', index=False, encoding='utf-8')
    student_df.to_csv('students.csv', index=False, encoding='utf-8')
    student_program_df.to_csv('student_program.csv', index=False, encoding='utf-8')

    print("\nArchivos CSV generados exitosamente")