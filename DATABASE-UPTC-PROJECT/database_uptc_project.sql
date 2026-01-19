
USE database_uptc_project;
#-----------------crear tablas---------------------------------------------
create table FACULTADES
(
   Id_facultad			int              not null,
   Nombre_Facultad 	varchar(20)                  not null
);

create table  SEDE
(
   Id_Sede		int            not null,
   Nombre_sede	varchar(20)                  not null
);

create table PROGRAMAS
(
   Id_Programa			int            not null,
   Nombre_Programa 	varchar(20)                  not null,
   Nivel_academico			varchar(65)                  not null,
   Jornada  	varchar(20)                  not null,
   id_Facultad int     not null,
   Id_sede  int not null
);

create table ESTUDIANTES
(  Cod_Estudiante			int            not null,
   First_name 	varchar(20)                  not null,
   Last_name			varchar(65)                  not null,
   Email 	varchar(20)                  not null);
   
create table MATRICULA
(  Id_matricula   int not null,
   Cod_Estudiante   int not null,
   Id_programa     int not null,
   Valor_matricula    int not null,
   Periodo  int not null );


#//---------------AGREGAR RESTRICCIONES ----.--------------
ALTER TABLE facultades   
ADD CONSTRAINT  facultades_PK_Id_facultades primary key (Id_facultad);
ALTER TABLE  sede  
ADD CONSTRAINT  sede_PK_Id_sede primary key (Id_sede);
ALTER TABLE ESTUDIANTES
ADD constraint estudiantes_PK_Cod_Estudiante primary key (Cod_Estudiante);

ALTER TABLE programas
ADD constraint Programas_Pk_Id_programa primary key (Id_programa),
ADD CONSTRAINT  prog_Fk_facul_Id_facultad foreign key (Id_facultad) REFERENCES facultades (Id_Facultad),
ADD CONSTRAINT  prog_Fk_sede_Id_sede foreign key (Id_sede) References sede (Id_sede);

ALTER TABLE MATRICULA
ADD constraint Matricula_Pk_id_matricula primary key (Id_matricula),
ADD CONSTRAINT  matri_Fk_estudiantes_Cod_estudiante foreign key (Cod_estudiante) REFERENCES ESTUDIANTES (Cod_estudiante),
ADD CONSTRAINT  matri_Fk_program_Id_programa foreign key (Id_programa) References programas (Id_programa);

#--------POBLAR BASE DE DATOS ------------------------------------------------

select *from database_uptc_project.facultades;
#no subieron todos los datos por que estaba muy limitado del varchar
USE database_uptc_project;
ALTER TABLE facultades MODIFY COLUMN nombre_facultad VARCHAR(65);

select *from database_uptc_project.sede;
ALTER TABLE sede MODIFY COLUMN nombre_sede VARCHAR(60);
describe matricula;



#### consultas y vistas#########-------------------------------------------------
## 1.	Total de estudiantes matriculados en 2023-2
select count(*) from database_uptc_project.ESTUDIANTES;

#2.	Total de programas activos (programas con al menos una matrícula)
select count(*) from programas;

#3.	Valor total recaudado en matrículas
SELECT SUM(Valor_matricula) AS Total_Recaudado
FROM MATRICULA;

#4.	Programa con mayor valor total recaudado en matrículas 

SELECT 
    p.Nombre_Programa AS Programa,
    p.Id_Programa,
    SUM(m.Valor_matricula) AS Valor_por_Programa
FROM PROGRAMAS AS p
JOIN MATRICULA AS m
    ON p.Id_Programa = m.Id_Programa
GROUP BY 
    p.Id_Programa, p.Nombre_Programa
ORDER BY 
    Valor_por_Programa DESC
LIMIT 1;

#5.	Sede con mayor número de estudiantes matriculados

SELECT 
    s.Nombre_Sede AS Sede,
    p.Id_Sede,
    COUNT( e.Cod_Estudiante) AS Estudiantes_Matriculados
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p   ON p.Id_Programa = m.Id_Programa
JOIN SEDE AS s        ON s.Id_Sede = p.Id_Sede
GROUP BY 
    s.Nombre_Sede, p.Id_Sede
ORDER BY 
    Estudiantes_Matriculados DESC
LIMIT 1;


#--------------------------------------
#	Top 10 programas con mayor número de estudiantes.
SELECT 
    p.Nombre_Programa,
    p.Id_Programa,
    COUNT(DISTINCT e.Cod_Estudiante) AS Estudiantes_Matriculados
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p   ON p.Id_Programa = m.Id_Programa
GROUP BY 
    p.Nombre_Programa, p.Id_Programa
ORDER BY 
    Estudiantes_Matriculados DESC
LIMIT 10;

#2.	Top 10 programas con mayor valor total recaudado.

SELECT 
    p.Nombre_Programa AS Programa,
    p.Id_Programa,
    SUM(m.Valor_matricula) AS Valor_por_Programa
FROM PROGRAMAS AS p
JOIN MATRICULA AS m
    ON p.Id_Programa = m.Id_Programa
GROUP BY 
    p.Id_Programa, p.Nombre_Programa
ORDER BY 
    Valor_por_Programa DESC
LIMIT 10;

#	Recaudo total por sede y facultad 


SELECT 
    s.Id_Sede,
    s.Nombre_Sede,
    f.Id_Facultad,
    f.Nombre_Facultad,
    SUM(m.Valor_matricula) AS Recaudo_Total
FROM MATRICULA AS m
JOIN PROGRAMAS AS p ON p.Id_Programa = m.Id_Programa
JOIN SEDE AS s      ON s.Id_Sede = p.Id_Sede
JOIN FACULTADES AS f ON f.Id_Facultad = p.Id_Facultad
GROUP BY 
    s.Id_Sede, s.Nombre_Sede,
    f.Id_Facultad, f.Nombre_Facultad
ORDER BY 
    Recaudo_Total DESC;

#Ranking de estudiantes que más pagan.
SELECT 
    e.first_name, e.last_name,
    SUM(m.Valor_matricula) AS Valor_matricula
FROM ESTUDIANTES AS e
JOIN MATRICULA AS m
    ON e.cod_estudiante = m.cod_estudiante
GROUP BY 
    e.cod_estudiante, e.First_name, e.Last_name
ORDER BY 
    Valor_matricula DESC
LIMIT 10;

#	•  Distribución porcentual de estudiantes por facultad.

SELECT 
    f.Nombre_Facultad,
    COUNT(e.Cod_Estudiante) AS Total_Estudiantes,
    ROUND(
        (COUNT(e.Cod_Estudiante) * 100.0 / (SELECT COUNT(Cod_Estudiante) FROM MATRICULA)), 2
    ) AS Porcentaje
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p   ON p.Id_Programa = m.Id_Programa
JOIN FACULTADES AS f  ON f.Id_Facultad = p.Id_Facultad
GROUP BY f.Nombre_Facultad
ORDER BY Porcentaje DESC;

#•  Distribución porcentual por sede.

SELECT 
    s.Nombre_sede,
    COUNT(e.Cod_Estudiante) AS Total_Estudiantes,
    ROUND(
        (COUNT(e.Cod_Estudiante) * 100.0 / (SELECT COUNT(Cod_Estudiante) FROM MATRICULA)), 2
    ) AS Porcentaje
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p  ON m.Id_programa = p.Id_programa
JOIN sede AS s   ON s.Id_sede = p.Id_sede
GROUP BY s.Nombre_sede
ORDER BY Porcentaje DESC;

# Distribución porcentual por jornada

SELECT 
    p.jornada,
    COUNT(e.Cod_Estudiante) AS Total_Estudiantes,
    ROUND(
        (COUNT(e.Cod_Estudiante) * 100.0 / (SELECT COUNT(Cod_Estudiante) FROM MATRICULA)), 2
    ) AS Porcentaje
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p  ON m.Id_programa = p.Id_programa
GROUP BY p.jornada
ORDER BY Porcentaje DESC;
# Estudiantes únicos por nivel académico
SELECT 
  p.Nivel_Academico,
  COUNT( m.Cod_Estudiante) AS Estudiantes
FROM MATRICULA m
JOIN PROGRAMAS p ON p.Id_Programa = m.Id_Programa
GROUP BY p.Nivel_Academico
ORDER BY Estudiantes DESC;

#agrupar estudiantes por año de ingreso

SELECT 
    LEFT(e.Cod_Estudiante, 5) AS Año_ingreso,
    COUNT(*) AS Total_Estudiantes
FROM ESTUDIANTES AS e
GROUP BY  Año_ingreso
ORDER BY  Año_ingreso;       
# ¿ apellidos más comunes
SELECT 
    e.Last_name AS Apellido,
    COUNT(*) AS Total_Estudiantes
FROM ESTUDIANTES AS e
GROUP BY e.Last_name
ORDER BY Total_Estudiantes DESC
LIMIT 3;

# nombres más comunes
SELECT 
    e.First_name AS Nombre,
    COUNT(*) AS Total_Estudiantes
FROM ESTUDIANTES AS e
GROUP BY e.First_name
ORDER BY Total_Estudiantes DESC
LIMIT 3;
       
# Valor promedio de matrícula por programa
SELECT 
    p.Nombre_Programa,
    p.Id_Programa,
    AVG(m.Valor_matricula) AS Valor_Promedio,
    MIN(m.Valor_matricula) AS Valor_Minimo,
    MAX(m.Valor_matricula) AS Valor_Maximo,
    COUNT(*) AS Total_Matriculas
FROM PROGRAMAS AS p
JOIN MATRICULA AS m ON p.Id_Programa = m.Id_Programa
GROUP BY p.Id_Programa, p.Nombre_Programa
ORDER BY Valor_Promedio DESC;

-- ========================================
-- VISTAS PARA SISTEMA DE MATRÍCULAS UPTC
-- ========================================

-- 1. Vista: Total de estudiantes matriculados
CREATE OR REPLACE VIEW v_total_estudiantes AS
SELECT COUNT(*) AS Total_Estudiantes
FROM ESTUDIANTES;

-- 2. Vista: Total de programas activos
CREATE OR REPLACE VIEW v_programas_activos AS
SELECT COUNT(*) AS Total_Programas_Activos
FROM PROGRAMAS;

-- 3. Vista: Valor total recaudado en matrículas
CREATE OR REPLACE VIEW v_total_recaudado AS
SELECT SUM(Valor_matricula) AS Total_Recaudado
FROM MATRICULA;

-- 4. Vista: Programa con mayor valor total recaudado
CREATE OR REPLACE VIEW v_programa_mayor_recaudo AS
SELECT 
    p.Nombre_Programa AS Programa,
    p.Id_Programa,
    SUM(m.Valor_matricula) AS Valor_por_Programa
FROM PROGRAMAS AS p
JOIN MATRICULA AS m ON p.Id_Programa = m.Id_Programa
GROUP BY p.Id_Programa, p.Nombre_Programa
ORDER BY Valor_por_Programa DESC
LIMIT 1;

-- 5. Vista: Sede con mayor número de estudiantes matriculados
CREATE OR REPLACE VIEW v_sede_mas_estudiantes AS
SELECT 
    s.Nombre_Sede AS Sede,
    p.Id_Sede,
    COUNT(e.Cod_Estudiante) AS Estudiantes_Matriculados
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p ON p.Id_Programa = m.Id_Programa
JOIN SEDE AS s ON s.Id_Sede = p.Id_Sede
GROUP BY s.Nombre_Sede, p.Id_Sede
ORDER BY Estudiantes_Matriculados DESC
LIMIT 1;

-- 6. Vista: Top 10 programas con mayor número de estudiantes
CREATE OR REPLACE VIEW v_top10_programas_estudiantes AS
SELECT 
    p.Nombre_Programa,
  
    COUNT(DISTINCT e.Cod_Estudiante) AS Estudiantes_Matriculados
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p ON p.Id_Programa = m.Id_Programa
GROUP BY p.Nombre_Programa, p.Id_Programa
ORDER BY Estudiantes_Matriculados DESC
LIMIT 10;

-- 7. Vista: Top 10 programas con mayor valor total recaudado
CREATE OR REPLACE VIEW v_top10_programas_recaudo AS
SELECT 
    p.Nombre_Programa AS Programa,
    p.Id_Programa,
    SUM(m.Valor_matricula) AS Valor_por_Programa
FROM PROGRAMAS AS p
JOIN MATRICULA AS m ON p.Id_Programa = m.Id_Programa
GROUP BY p.Id_Programa, p.Nombre_Programa
ORDER BY Valor_por_Programa DESC
LIMIT 10;

-- 8. Vista: Recaudo total por sede y facultad
CREATE OR REPLACE VIEW v_recaudo_sede_facultad AS
SELECT 
    s.Id_Sede,
    s.Nombre_Sede,
    f.Id_Facultad,
    f.Nombre_Facultad,
    SUM(m.Valor_matricula) AS Recaudo_Total
FROM MATRICULA AS m
JOIN PROGRAMAS AS p ON p.Id_Programa = m.Id_Programa
JOIN SEDE AS s ON s.Id_Sede = p.Id_Sede
JOIN FACULTADES AS f ON f.Id_Facultad = p.Id_Facultad
GROUP BY s.Id_Sede, s.Nombre_Sede, f.Id_Facultad, f.Nombre_Facultad
ORDER BY Recaudo_Total DESC;

-- 9. Vista: Ranking de estudiantes que más pagan
CREATE OR REPLACE VIEW v_ranking_estudiantes_pago AS
SELECT 
    e.Cod_Estudiante,
    e.First_name,
    e.Last_name,
    SUM(m.Valor_matricula) AS Valor_Total_Matricula
FROM ESTUDIANTES AS e
JOIN MATRICULA AS m ON e.Cod_Estudiante = m.Cod_Estudiante
GROUP BY e.Cod_Estudiante, e.First_name, e.Last_name
ORDER BY Valor_Total_Matricula DESC
LIMIT 10;

-- 10. Vista: Distribución porcentual de estudiantes por facultad
CREATE OR REPLACE VIEW v_distribucion_facultad AS
SELECT 
    f.Id_Facultad,
    f.Nombre_Facultad,
    COUNT(e.Cod_Estudiante) AS Total_Estudiantes,
    ROUND(
        (COUNT(e.Cod_Estudiante) * 100.0 / (SELECT COUNT(Cod_Estudiante) FROM MATRICULA)), 2
    ) AS Porcentaje
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p ON p.Id_Programa = m.Id_Programa
JOIN FACULTADES AS f ON f.Id_Facultad = p.Id_Facultad
GROUP BY f.Id_Facultad, f.Nombre_Facultad
ORDER BY Porcentaje DESC;

-- 11. Vista: Distribución porcentual por sede
CREATE OR REPLACE VIEW v_distribucion_sede AS
SELECT 
    s.Id_Sede,
    s.Nombre_Sede,
    COUNT(e.Cod_Estudiante) AS Total_Estudiantes,
    ROUND(
        (COUNT(e.Cod_Estudiante) * 100.0 / (SELECT COUNT(Cod_Estudiante) FROM MATRICULA)), 2
    ) AS Porcentaje
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p ON m.Id_Programa = p.Id_Programa
JOIN SEDE AS s ON s.Id_Sede = p.Id_Sede
GROUP BY s.Id_Sede, s.Nombre_Sede
ORDER BY Porcentaje DESC;

-- 12. Vista: Distribución porcentual por jornada
CREATE OR REPLACE VIEW v_distribucion_jornada AS
SELECT 
    p.Jornada,
    COUNT(e.Cod_Estudiante) AS Total_Estudiantes,
    ROUND(
        (COUNT(e.Cod_Estudiante) * 100.0 / (SELECT COUNT(Cod_Estudiante) FROM MATRICULA)), 2
    ) AS Porcentaje
FROM MATRICULA AS m
JOIN ESTUDIANTES AS e ON e.Cod_Estudiante = m.Cod_Estudiante
JOIN PROGRAMAS AS p ON m.Id_Programa = p.Id_Programa
GROUP BY p.Jornada
ORDER BY Porcentaje DESC;

-- 13. Vista: Estudiantes por nivel académico
CREATE OR REPLACE VIEW v_estudiantes_nivel_academico AS
SELECT 
    p.Nivel_Academico,
    COUNT(m.Cod_Estudiante) AS Total_Estudiantes
FROM MATRICULA AS m
JOIN PROGRAMAS AS p ON p.Id_Programa = m.Id_Programa
GROUP BY p.Nivel_Academico
ORDER BY Total_Estudiantes DESC;

-- 14. Vista: Estudiantes agrupados por año de ingreso
CREATE OR REPLACE VIEW v_estudiantes_por_anio AS
SELECT 
    LEFT(e.Cod_Estudiante, 5) AS Año_ingreso,
    COUNT(*) AS Total_Estudiantes
FROM ESTUDIANTES AS e
GROUP BY  Año_ingreso
ORDER BY  Año_ingreso;    

# 15 . vista ¿ apellidos más comunes
CREATE OR REPLACE VIEW v_apellidos_mas_comunes AS
SELECT 
    e.Last_name AS Apellido,
    COUNT(*) AS Total_Estudiantes
FROM ESTUDIANTES AS e
GROUP BY e.Last_name
ORDER BY Total_Estudiantes DESC
LIMIT 3;

# 16, vista ;nombres más comunes
CREATE OR REPLACE VIEW v_nombres_mas_comunes AS
SELECT 
    e.First_name AS Nombre,
    COUNT(*) AS Total_Estudiantes
FROM ESTUDIANTES AS e
GROUP BY e.First_name
ORDER BY Total_Estudiantes DESC
LIMIT 3;
       
# 17. Valor promedio de matrícula por programa
CREATE OR REPLACE VIEW v_promedio_matrícula_programa AS
SELECT 
    p.Nombre_Programa,
    p.Id_Programa,
    AVG(m.Valor_matricula) AS Valor_Promedio,
    MIN(m.Valor_matricula) AS Valor_Minimo,
    MAX(m.Valor_matricula) AS Valor_Maximo,
    COUNT(*) AS Total_Matriculas
FROM PROGRAMAS AS p
JOIN MATRICULA AS m ON p.Id_Programa = m.Id_Programa
GROUP BY p.Id_Programa, p.Nombre_Programa
ORDER BY Valor_Promedio DESC;