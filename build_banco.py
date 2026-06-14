# -*- coding: utf-8 -*-
"""Genera banco_sql_2026.json con todas las preguntas tipo test."""
import json, collections

# Firmas compactas de las relaciones, para el recuadro de contexto
PERSONA   = "PERSONA(DNI, nombre, ciudad, salario, profesion, fecha_nac, jubilado)"
EMPLEADO  = "EMPLEADO(NSS, Nombre, Apellidos, NSS_Supervisor, Fecha_Nac, Direccion, Ciudad, Sexo, Num_Dep, Salario)"
PROYECTO  = "PROYECTO(Cod_P, Nombre_P, Lugar_P, Num_Dep)"
DEPART    = "DEPARTAMENTO(Numero_D, Nombre_D, NSS_Gerente)"
FAMILIAR  = "FAMILIAR(NSSE, Nombre, Sexo, Parentesco)"
TRABAJA   = "TRABAJA_EN(NSS_E, Cod_Proy, Horas)"

TEMAS = {
    "1": "DDL: dominios y creacion de tablas",
    "2": "DML: insercion, modificacion y borrado",
    "3": "Consultas basicas (SELECT, WHERE, LIKE, IN, ORDER BY)",
    "4": "Combinaciones y JOIN",
    "5": "Funciones de agregacion y agrupacion",
    "6": "Subconsultas",
    "7": "Operadores de conjunto y division",
}

# Cada pregunta: (tema, dificultad, origen, ejercicio, tablas, enunciado, opciones, correcta, justificacion, fuente)
# opciones se escriben ya en su orden final; 'correcta' es el indice 0-3.
P = []
def add(tema, dif, origen, ejercicio, tablas, enun, ops, correcta, just, fuente):
    P.append({
        "tema": tema, "dificultad": dif, "origen": origen, "ejercicio": ejercicio,
        "tablas": tablas, "enunciado": enun, "opciones": ops, "correcta": correcta,
        "justificacion": just, "fuente": fuente,
    })

# ============================= TEMA 1: DDL =============================

add("1", "media", "clase", "PERSONA a", [PERSONA],
    "Quieres crear un dominio llamado Tipo_Jubilado que solo admita los valores 'SI' o 'NO' y que por defecto valga 'NO'. ¿Cuál es la sentencia correcta?",
    ["CREATE DOMAIN Tipo_Jubilado AS VARCHAR(2) CHECK (VALUE IN ('SI','NO')) DEFAULT 'NO';",
     "CREATE DOMAIN Tipo_Jubilado AS VARCHAR(2) DEFAULT 'NO' CHECK (VALUE IN ('SI','NO'));",
     "CREATE DOMAIN Tipo_Jubilado AS VARCHAR(2) DEFAULT 'NO' CHECK (Tipo_Jubilado IN ('SI','NO'));",
     "CREATE TYPE Tipo_Jubilado AS VARCHAR(2) DEFAULT 'NO' CHECK (VALUE IN ('SI','NO'));"],
    1,
    "En CREATE DOMAIN la cláusula DEFAULT se escribe antes de las restricciones CHECK, por eso la primera opción tiene el orden invertido. Dentro del CHECK se usa la palabra reservada VALUE para referirse al valor del dominio, no el nombre del dominio (tercera opción). Y la sentencia es CREATE DOMAIN, no CREATE TYPE (cuarta opción).",
    "Ejercicio de clase · Esquema PERSONA, apartado a)")

add("1", "alta", "clase", "PERSONA b", [PERSONA],
    "Sobre el esquema PERSONA debes crear la tabla con DNI como clave primaria, nombre como clave alternativa y el atributo jubilado tomando los valores del dominio Tipo_Jubilado ya creado. ¿Qué definición cumple las tres condiciones?",
    ["CREATE TABLE PERSONA (DNI VARCHAR(8) PRIMARY KEY, nombre VARCHAR(30) UNIQUE, ciudad VARCHAR(20), salario NUMBER(6), profesion VARCHAR(20), fecha_nac DATE, jubilado Tipo_Jubilado);",
     "CREATE TABLE PERSONA (DNI VARCHAR(8) UNIQUE, nombre VARCHAR(30) PRIMARY KEY, ciudad VARCHAR(20), salario NUMBER(6), profesion VARCHAR(20), fecha_nac DATE, jubilado Tipo_Jubilado);",
     "CREATE TABLE PERSONA (DNI VARCHAR(8) PRIMARY KEY, nombre VARCHAR(30) UNIQUE, ciudad VARCHAR(20), salario NUMBER(6), profesion VARCHAR(20), fecha_nac DATE, jubilado VARCHAR(2) CHECK (jubilado IN ('SI','NO')));",
     "CREATE TABLE PERSONA (DNI VARCHAR(8), nombre VARCHAR(30), ciudad VARCHAR(20), salario NUMBER(6), profesion VARCHAR(20), fecha_nac DATE, jubilado Tipo_Jubilado, PRIMARY KEY (DNI, nombre));"],
    0,
    "DNI debe ser PRIMARY KEY y nombre la clave alternativa, que se declara con UNIQUE; la segunda opción intercambia los dos papeles. La tercera redefine el tipo a mano en vez de usar el dominio Tipo_Jubilado que pedía el enunciado. La cuarta convierte (DNI, nombre) en clave primaria compuesta, con lo que nombre deja de ser clave alternativa.",
    "Ejercicio de clase · Esquema PERSONA, apartado b)")

# ============================= TEMA 2: DML =============================

add("2", "media", "clase", "PERSONA c", [PERSONA],
    "Necesitas insertar a 'Juan', de Madrid, informático, con DNI 11111111, salario 1500, nacido el 01/05/1972 y no jubilado. ¿Cuál es el INSERT correcto en Oracle?",
    ["INSERT INTO PERSONA VALUES ('11111111','Juan','Madrid',1500,'informatico','01/05/1972','NO');",
     "INSERT INTO PERSONA VALUES ('11111111','Juan','Madrid',1500,'informatico',TO_DATE('01/05/1972','DD/MM/YYYY'),'NO');",
     "INSERT INTO PERSONA (DNI,nombre,ciudad,salario) VALUES ('11111111','Juan','Madrid',1500,'informatico',TO_DATE('01/05/1972','DD/MM/YYYY'),'NO');",
     "INSERT INTO PERSONA VALUES (11111111,'Juan','Madrid',1500,'informatico',TO_DATE('01/05/1972','DD/MM/YYYY'),'NO');"],
    1,
    "La fecha hay que convertirla con TO_DATE indicando el formato; pasarla como cadena suelta puede fallar según la configuración de sesión (primera opción). En la tercera, la lista de columnas tiene 4 nombres pero se aportan 7 valores, así que no cuadra. En la cuarta, el DNI se define como VARCHAR y debe ir entrecomillado.",
    "Ejercicio de clase · Esquema PERSONA, apartado c)")

add("2", "media", "clase", "PERSONA d", [PERSONA],
    "Sube un 5% el salario de todos los informáticos. ¿Qué sentencia lo hace correctamente?",
    ["UPDATE PERSONA SET salario = salario * 1.05 WHERE profesion = 'informatico';",
     "UPDATE PERSONA SET salario = salario + 5% WHERE profesion = 'informatico';",
     "UPDATE PERSONA SET salario = salario + 0.05 WHERE profesion = 'informatico';",
     "UPDATE PERSONA SET salario = 1.05 WHERE profesion = 'informatico';"],
    0,
    "Subir un 5% es multiplicar el salario por 1.05. El operador % no existe para porcentajes en SQL (segunda opción). Sumar 0.05 añade cinco céntimos, no un 5% (tercera). Asignar 1.05 pondría ese valor fijo a todos (cuarta).",
    "Ejercicio de clase · Esquema PERSONA, apartado d)")

add("2", "media", "clase", "PERSONA e", [PERSONA],
    "Baja un 2% el salario de quienes viven en Madrid. ¿Cuál es la sentencia correcta?",
    ["UPDATE PERSONA SET salario = salario - 0.02 WHERE ciudad = 'Madrid';",
     "UPDATE PERSONA SET salario = salario * 1.02 WHERE ciudad = 'Madrid';",
     "UPDATE PERSONA SET salario = salario * 0.98 WHERE ciudad = 'Madrid';",
     "UPDATE PERSONA SET salario = salario * 0.02 WHERE ciudad = 'Madrid';"],
    2,
    "Quitar un 2% equivale a quedarse con el 98%, es decir multiplicar por 0.98. Multiplicar por 1.02 sube el salario (segunda). Restar 0.02 quita dos céntimos (primera). Multiplicar por 0.02 deja al empleado con el 2% de su sueldo (cuarta).",
    "Ejercicio de clase · Esquema PERSONA, apartado e)")

add("2", "media", "clase", "PERSONA f", [PERSONA],
    "Cambia el nombre de la persona con DNI '55555555' por 'Juan Antonio'. ¿Qué sentencia es correcta?",
    ["UPDATE PERSONA SET nombre = 'Juan Antonio' WHERE DNI = '55555555';",
     "UPDATE PERSONA SET nombre = 'Juan Antonio';",
     "UPDATE PERSONA SET DNI = '55555555' WHERE nombre = 'Juan Antonio';",
     "UPDATE PERSONA SET nombre = 'Juan Antonio' WHERE nombre = '55555555';"],
    0,
    "Hay que cambiar el campo nombre filtrando por el DNI indicado. Sin WHERE se renombrarían todas las filas (segunda). La tercera invierte qué se modifica y qué se filtra. La cuarta filtra por nombre = '55555555', que no existe, así que no actualizaría nada.",
    "Ejercicio de clase · Esquema PERSONA, apartado f)")

add("2", "media", "clase", "PERSONA g", [PERSONA],
    "Todos los jubilados pasan a ganar 100 euros más. ¿Cuál es la sentencia correcta?",
    ["UPDATE PERSONA SET salario = 100 WHERE jubilado = 'SI';",
     "UPDATE PERSONA SET salario = salario + 100 WHERE jubilado = SI;",
     "UPDATE PERSONA SET salario = salario + 100 WHERE jubilado = 'SI';",
     "UPDATE PERSONA SET salario = salario + 100 WHERE jubilado = 'NO';"],
    2,
    "Ganar 100 más es salario + 100 filtrando por jubilado = 'SI'. Asignar 100 fija ese sueldo (primera). El valor 'SI' es una cadena y debe ir entrecomillado (segunda). La cuarta filtra por 'NO', justo los no jubilados.",
    "Ejercicio de clase · Esquema PERSONA, apartado g)")

add("2", "alta", "clase", "PERSONA h", [PERSONA],
    "Borra todas las personas de Madrid que hayan nacido antes de 1940. ¿Qué sentencia lo hace correctamente?",
    ["DELETE FROM PERSONA WHERE ciudad = 'Madrid' OR fecha_nac < TO_DATE('01/01/1940','DD/MM/YYYY');",
     "DELETE FROM PERSONA WHERE ciudad = 'Madrid' AND fecha_nac < 1940;",
     "DELETE FROM PERSONA WHERE ciudad = 'Madrid' AND fecha_nac < TO_DATE('01/01/1940','DD/MM/YYYY');",
     "DELETE * FROM PERSONA WHERE ciudad = 'Madrid' AND fecha_nac < TO_DATE('01/01/1940','DD/MM/YYYY');"],
    2,
    "Las dos condiciones deben cumplirse a la vez, así que van con AND; con OR (primera) se borrarían también todos los madrileños y todos los nacidos antes de 1940 aunque no coincidan. La fecha se compara contra un DATE, no contra el número 1940 (segunda). En DELETE no se escribe asterisco: es DELETE FROM (cuarta).",
    "Ejercicio de clase · Esquema PERSONA, apartado h)")

# ============================= TEMA 3: Consultas basicas =============================

add("3", "media", "clase", "PERSONA i", [PERSONA],
    "Obtén todas las personas ordenadas descendentemente por nombre. ¿Cuál es la consulta correcta?",
    ["SELECT * FROM PERSONA GROUP BY nombre DESC;",
     "SELECT * FROM PERSONA ORDER BY nombre ASC;",
     "SELECT * FROM PERSONA ORDER BY nombre DESC;",
     "SELECT * FROM PERSONA SORT BY nombre DESC;"],
    2,
    "La ordenación se hace con ORDER BY y para descendente se añade DESC. GROUP BY agrupa, no ordena (primera). ASC ordena ascendente, lo contrario de lo pedido (segunda). SORT BY no es válido en SQL estándar (cuarta).",
    "Ejercicio de clase · Esquema PERSONA, apartado i)")

add("3", "media", "clase", "Empresa 3", [EMPLEADO],
    "Selecciona el salario de cada uno de los empleados (todas las filas, con repetidos). ¿Cuál es la consulta correcta?",
    ["SELECT DISTINCT Salario FROM EMPLEADO;",
     "SELECT Salario FROM EMPLEADO;",
     "SELECT Salario FROM EMPLEADO GROUP BY Salario;",
     "SELECT COUNT(Salario) FROM EMPLEADO;"],
    1,
    "Se piden los salarios de cada empleado tal cual, sin eliminar repetidos. DISTINCT quitaría los duplicados (primera) igual que GROUP BY Salario (tercera). COUNT devuelve un número, no la lista de salarios (cuarta).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 3")

add("3", "media", "clase", "Empresa 4", [EMPLEADO],
    "Selecciona los distintos salarios que cobran los empleados, sin repetir. ¿Cuál es la consulta correcta?",
    ["SELECT Salario FROM EMPLEADO;",
     "SELECT COUNT(DISTINCT Salario) FROM EMPLEADO;",
     "SELECT DISTINCT Salario FROM EMPLEADO;",
     "SELECT Salario FROM EMPLEADO HAVING DISTINCT;"],
    2,
    "DISTINCT elimina los salarios repetidos y deja los valores diferentes. Sin DISTINCT (primera) aparecen los duplicados. COUNT(DISTINCT ...) cuenta cuántos hay, no los lista (segunda). La cuarta no es sintaxis válida.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 4")

add("3", "media", "clase", "Empresa 5", [EMPLEADO],
    "Obtén todos los empleados del departamento 5. ¿Cuál es la consulta correcta?",
    ["SELECT * FROM EMPLEADO WHERE Numero_D = 5;",
     "SELECT * FROM EMPLEADO WHERE Num_Dep = 5;",
     "SELECT * FROM EMPLEADO HAVING Num_Dep = 5;",
     "SELECT * FROM EMPLEADO WHERE Nombre_D = 5;"],
    1,
    "En EMPLEADO el departamento se guarda en la columna Num_Dep. Numero_D pertenece a DEPARTAMENTO, no a EMPLEADO (primera). HAVING solo se usa con agrupaciones (tercera). Nombre_D tampoco existe en EMPLEADO (cuarta).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 5")

add("3", "media", "clase", "Empresa 7", [EMPLEADO],
    "Nombre y apellidos de los empleados de Móstoles. ¿Cuál es la consulta correcta?",
    ["SELECT Nombre, Apellidos FROM EMPLEADO WHERE Ciudad = 'Mostoles';",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Direccion = 'Móstoles';",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Ciudad = 'Móstoles';",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Ciudad LIKE 'Mostoles';"],
    2,
    "Hay que comparar la columna Ciudad con el valor exacto 'Móstoles', con su acento tal como está almacenado. 'Mostoles' sin acento no coincide (primera y cuarta). La ciudad está en Ciudad, no en Direccion (segunda). LIKE sin comodines equivale a un igual, pero aquí además falta el acento.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 7")

add("3", "alta", "clase", "Empresa 8", [EMPLEADO],
    "Nombre y apellidos de los empleados que viven en una ciudad que empieza por 'M' y termina por 'les'. ¿Cuál es la consulta correcta?",
    ["SELECT Nombre, Apellidos FROM EMPLEADO WHERE Ciudad LIKE 'M_les';",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Ciudad = 'M%les';",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Ciudad LIKE '%M%les%';",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Ciudad LIKE 'M%les';"],
    3,
    "El comodín % representa cualquier número de caracteres, así que 'M%les' cubre desde Móstoles hasta Moriles. El guion bajo _ representa un único carácter, demasiado restrictivo (primera). Con = el comodín se toma literal y no filtra (segunda). '%M%les%' permitiría que la M y 'les' estén en mitad de la cadena, no al principio y al final (tercera).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 8")

add("3", "media", "clase", "Empresa 10", [EMPLEADO],
    "NSS de los empleados del departamento 1, 2 o 3. ¿Cuál es la consulta correcta?",
    ["SELECT NSS FROM EMPLEADO WHERE Num_Dep = 1 OR 2 OR 3;",
     "SELECT NSS FROM EMPLEADO WHERE Num_Dep IN (1, 2, 3);",
     "SELECT NSS FROM EMPLEADO WHERE Num_Dep BETWEEN 1, 3;",
     "SELECT NSS FROM EMPLEADO WHERE Num_Dep IN 1, 2, 3;"],
    1,
    "IN (1, 2, 3) comprueba si el departamento es uno de esos tres valores. 'Num_Dep = 1 OR 2 OR 3' no compara con 2 ni 3, evalúa números sueltos como condición (primera). BETWEEN necesita la forma BETWEEN 1 AND 3 (tercera). IN exige paréntesis alrededor de la lista (cuarta).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 10")

add("3", "media", "clase", "Empresa 11", [EMPLEADO],
    "Nombre y apellidos de los empleados que tengan un salario desconocido. ¿Cuál es la consulta correcta?",
    ["SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario = NULL;",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario = 0;",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario IS NULL;",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario IS NOT NULL;"],
    2,
    "Un valor desconocido es NULL y se comprueba con IS NULL. La comparación = NULL nunca es verdadera, porque NULL no es igual a nada (primera). Un salario de 0 es un dato conocido, no desconocido (segunda). IS NOT NULL devuelve justo los que sí tienen salario (cuarta).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 11")

add("3", "media", "refuerzo", None, [EMPLEADO],
    "Nombre y apellidos de los empleados nacidos antes de 1970. ¿Cuál es la consulta correcta en Oracle?",
    ["SELECT Nombre, Apellidos FROM EMPLEADO WHERE Fecha_Nac < 1970;",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE YEAR(Fecha_Nac) < 1970;",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Fecha_Nac < TO_DATE('01/01/1970','DD/MM/YYYY');",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Fecha_Nac BETWEEN 1900 AND 1970;"],
    2,
    "Fecha_Nac es de tipo DATE, así que se compara contra otra fecha construida con TO_DATE. Compararla con el número 1970 mezcla tipos (primera). YEAR() no existe en Oracle, allí se usa EXTRACT (segunda). BETWEEN con números trata la fecha como si fuera entero (cuarta).",
    "Refuerzo · combinación de conceptos del esquema EMPRESA")

# ============================= TEMA 4: Combinaciones y JOIN =============================

add("4", "media", "clase", "Empresa 1", [EMPLEADO, DEPART],
    "Obtén todas las combinaciones posibles de empleados y departamentos (producto cartesiano). ¿Cuál es la consulta correcta?",
    ["SELECT * FROM EMPLEADO, DEPARTAMENTO;",
     "SELECT * FROM EMPLEADO, DEPARTAMENTO WHERE Num_Dep = Numero_D;",
     "SELECT * FROM EMPLEADO INNER JOIN DEPARTAMENTO ON Num_Dep = Numero_D;",
     "SELECT * FROM EMPLEADO UNION DEPARTAMENTO;"],
    0,
    "Listar las dos tablas separadas por coma y sin condición de enlace produce el producto cartesiano, es decir todas las combinaciones. En cuanto se añade el WHERE de enlace (segunda) o el JOIN ON (tercera) solo salen las filas que casan. UNION no combina columnas de tablas distintas (cuarta).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 1")

add("4", "media", "clase", "Empresa 2", [EMPLEADO, DEPART],
    "Obtén todas las combinaciones de NSS de empleados y nombres de departamento. ¿Cuál es la consulta correcta?",
    ["SELECT e.NSS, d.Nombre_D FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D;",
     "SELECT e.NSS, d.Nombre_D FROM EMPLEADO e, DEPARTAMENTO d;",
     "SELECT NSS, Nombre_D FROM EMPLEADO NATURAL JOIN DEPARTAMENTO;",
     "SELECT e.NSS, d.Nombre_D FROM EMPLEADO e JOIN DEPARTAMENTO d ON e.NSS = d.Numero_D;"],
    1,
    "Como se piden todas las combinaciones, no debe haber condición de enlace: solo el producto cartesiano de las dos columnas. Poner el WHERE de enlace (primera) limita a las parejas que coinciden. El NATURAL JOIN enlazaría por columnas de igual nombre (tercera) y el JOIN de la cuarta enlaza NSS con Numero_D, que no tienen relación.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 2")

add("4", "alta", "clase", "Empresa 6", [EMPLEADO, DEPART],
    "Selecciona los empleados del departamento de 'Investigación' junto con la información de ese departamento. ¿Cuál es la consulta correcta?",
    ["SELECT e.*, d.* FROM EMPLEADO e, DEPARTAMENTO d WHERE d.Nombre_D = 'Investigación';",
     "SELECT e.*, d.* FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D OR d.Nombre_D = 'Investigación';",
     "SELECT e.*, d.* FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D AND d.Nombre_D = 'Investigación';",
     "SELECT e.*, d.* FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Numero_D = d.Num_Dep AND d.Nombre_D = 'Investigación';"],
    2,
    "Hacen falta dos condiciones unidas por AND: el enlace e.Num_Dep = d.Numero_D y el filtro del nombre. Sin el enlace (primera) sale el producto cartesiano filtrado solo por nombre. Con OR (segunda) se relajan las condiciones y aparecen filas de más. La cuarta cruza las columnas al revés: Num_Dep está en EMPLEADO y Numero_D en DEPARTAMENTO.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 6")

add("4", "alta", "clase", "Empresa 9", [EMPLEADO, DEPART],
    "Nombre del departamento, nombre y apellidos de los empleados, ordenados descendentemente por nombre de departamento y ascendentemente por apellidos. ¿Cuál es la consulta correcta?",
    ["SELECT D.Nombre_D, E.Nombre, E.Apellidos FROM DEPARTAMENTO D, EMPLEADO E WHERE D.Numero_D = E.Num_Dep ORDER BY D.Nombre_D ASC, E.Apellidos DESC;",
     "SELECT D.Nombre_D, E.Nombre, E.Apellidos FROM DEPARTAMENTO D, EMPLEADO E WHERE D.Numero_D = E.Num_Dep ORDER BY D.Nombre_D DESC, E.Apellidos ASC;",
     "SELECT D.Nombre_D, E.Nombre, E.Apellidos FROM DEPARTAMENTO D, EMPLEADO E ORDER BY D.Nombre_D DESC, E.Apellidos ASC;",
     "SELECT D.Nombre_D, E.Nombre, E.Apellidos FROM DEPARTAMENTO D, EMPLEADO E WHERE D.Numero_D = E.Num_Dep GROUP BY D.Nombre_D DESC, E.Apellidos ASC;"],
    1,
    "El orden pedido es Nombre_D descendente y Apellidos ascendente, en ese orden de prioridad. La primera invierte ambos sentidos. La tercera omite el enlace entre tablas y devuelve el producto cartesiano. La cuarta usa GROUP BY, que agrupa en lugar de ordenar.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 9")

add("4", "alta", "clase", "Empresa 12", [EMPLEADO],
    "Nombre y apellidos de los empleados junto con el nombre y apellidos de su supervisor (la tabla EMPLEADO se relaciona consigo misma). ¿Cuál es la consulta correcta?",
    ["SELECT e.Nombre, e.Apellidos, sup.Nombre, sup.Apellidos FROM EMPLEADO e, EMPLEADO sup WHERE e.NSS = sup.NSS_Supervisor;",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE NSS_Supervisor = NSS;",
     "SELECT e.Nombre, e.Apellidos, sup.Nombre, sup.Apellidos FROM EMPLEADO e, EMPLEADO sup WHERE e.NSS_Supervisor = sup.NSS;",
     "SELECT e.Nombre, e.Apellidos, sup.Nombre, sup.Apellidos FROM EMPLEADO e, EMPLEADO sup WHERE e.NSS_Supervisor = sup.NSS_Supervisor;"],
    2,
    "Se necesitan dos alias de la misma tabla; el supervisor de cada empleado es la fila cuyo NSS coincide con el NSS_Supervisor del empleado, de ahí e.NSS_Supervisor = sup.NSS. La primera invierte la relación. La segunda no usa la auto-combinación y compara columnas de la misma fila. La cuarta enlaza dos columnas NSS_Supervisor entre sí, que no define la jerarquía.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 12")

add("4", "media", "refuerzo", None, [TRABAJA, PROYECTO],
    "Para cada asignación, muestra el NSS del empleado y el nombre del proyecto en el que trabaja. ¿Cuál es la consulta correcta?",
    ["SELECT t.NSS_E, p.Nombre_P FROM TRABAJA_EN t, PROYECTO p WHERE t.NSS_E = p.Cod_P;",
     "SELECT t.NSS_E, p.Nombre_P FROM TRABAJA_EN t, PROYECTO p;",
     "SELECT t.NSS_E, p.Nombre_P FROM TRABAJA_EN t, PROYECTO p WHERE t.Cod_Proy = p.Cod_P;",
     "SELECT t.NSS_E, p.Nombre_P FROM TRABAJA_EN t, PROYECTO p WHERE t.Cod_Proy = p.Num_Dep;"],
    2,
    "El enlace correcto une el código de proyecto de la asignación con la clave del proyecto: t.Cod_Proy = p.Cod_P. La primera compara el NSS con un código de proyecto. La segunda no enlaza y devuelve el producto cartesiano. La cuarta enlaza el código del proyecto con el número de departamento.",
    "Refuerzo · JOIN de dos tablas (TRABAJA_EN y PROYECTO)")

add("4", "alta", "refuerzo", None, [EMPLEADO, DEPART],
    "Nombre del empleado y nombre de su departamento, pero solo de los departamentos que tienen gerente asignado. ¿Cuál es la consulta correcta?",
    ["SELECT e.Nombre, d.Nombre_D FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D AND d.NSS_Gerente IS NOT NULL;",
     "SELECT e.Nombre, d.Nombre_D FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D AND d.NSS_Gerente = NULL;",
     "SELECT e.Nombre, d.Nombre_D FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D OR d.NSS_Gerente IS NOT NULL;",
     "SELECT e.Nombre, d.Nombre_D FROM EMPLEADO e, DEPARTAMENTO d WHERE d.NSS_Gerente IS NOT NULL;"],
    0,
    "Hace falta el enlace con AND y el filtro IS NOT NULL sobre el gerente. Comparar con = NULL nunca es cierto (segunda). Con OR se rompe la condición de enlace y aparecen combinaciones de más (tercera). Quitar el enlace (cuarta) deja un producto cartesiano filtrado solo por el gerente.",
    "Refuerzo · JOIN de dos tablas con filtro sobre NULL")

add("4", "media", "refuerzo", None, [PROYECTO, DEPART],
    "Muestra el nombre de cada proyecto junto al nombre del departamento que lo gestiona. ¿Cuál es la consulta correcta?",
    ["SELECT p.Nombre_P, d.Nombre_D FROM PROYECTO p, DEPARTAMENTO d WHERE p.Cod_P = d.Numero_D;",
     "SELECT p.Nombre_P, d.Nombre_D FROM PROYECTO p, DEPARTAMENTO d WHERE p.Num_Dep = d.Numero_D;",
     "SELECT p.Nombre_P, d.Nombre_D FROM PROYECTO p, DEPARTAMENTO d;",
     "SELECT p.Nombre_P, d.Nombre_D FROM PROYECTO p, DEPARTAMENTO d WHERE p.Num_Dep = d.Nombre_D;"],
    1,
    "El proyecto guarda el departamento en Num_Dep, que se enlaza con Numero_D de DEPARTAMENTO. La primera compara el código de proyecto con el número de departamento. La tercera no enlaza y da el producto cartesiano. La cuarta compara un número de departamento con un nombre de departamento.",
    "Refuerzo · JOIN de dos tablas (PROYECTO y DEPARTAMENTO)")

# ============================= TEMA 5: Agregacion =============================

add("5", "media", "clase", "Empresa 13", [EMPLEADO],
    "Obtén el total de salarios, el salario máximo, el mínimo y la media de todos los empleados. ¿Cuál es la consulta correcta?",
    ["SELECT SUM(Salario), MAX(Salario), MIN(Salario), AVG(Salario) FROM EMPLEADO GROUP BY Salario;",
     "SELECT TOTAL(Salario), MAX(Salario), MIN(Salario), MEAN(Salario) FROM EMPLEADO;",
     "SELECT SUM(Salario), MAX(Salario), MIN(Salario), AVG(Salario) FROM EMPLEADO;",
     "SELECT SUM(Salario), MAX(Salario), MIN(Salario), COUNT(Salario) FROM EMPLEADO;"],
    2,
    "Las cuatro funciones sobre toda la tabla, sin GROUP BY, devuelven una sola fila de resumen. Agrupar por Salario (primera) daría un resultado por cada salario. TOTAL y MEAN no son funciones estándar (segunda). COUNT cuenta filas, no calcula la media (cuarta).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 13")

add("5", "alta", "clase", "Empresa 14", [EMPLEADO, DEPART],
    "Obtén el total, máximo, mínimo y media del salario, pero solo de los empleados del departamento de 'Investigación'. ¿Cuál es la consulta correcta?",
    ["SELECT SUM(Salario), MAX(Salario), MIN(Salario), AVG(Salario) FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D AND d.Nombre_D = 'Investigación';",
     "SELECT SUM(Salario), MAX(Salario), MIN(Salario), AVG(Salario) FROM EMPLEADO e, DEPARTAMENTO d HAVING d.Nombre_D = 'Investigación';",
     "SELECT SUM(Salario), MAX(Salario), MIN(Salario), AVG(Salario) FROM EMPLEADO WHERE Nombre_D = 'Investigación';",
     "SELECT SUM(Salario), MAX(Salario), MIN(Salario), AVG(Salario) FROM EMPLEADO e, DEPARTAMENTO d WHERE d.Nombre_D = 'Investigación';"],
    0,
    "Hay que enlazar EMPLEADO con DEPARTAMENTO y filtrar por el nombre, todo en el WHERE. HAVING sin GROUP BY y como filtro de fila no es lo adecuado aquí (segunda). EMPLEADO no tiene la columna Nombre_D (tercera). Sin el enlace (cuarta) se suman salarios del producto cartesiano.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 14")

add("5", "alta", "clase", "Empresa 15", [EMPLEADO, DEPART],
    "Número de empleados que tiene el departamento de 'Investigación'. ¿Cuál es la consulta correcta?",
    ["SELECT COUNT(*) FROM DEPARTAMENTO d WHERE d.Nombre_D = 'Investigación';",
     "SELECT COUNT(e.NSS) FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D AND d.Nombre_D = 'Investigación';",
     "SELECT COUNT(e.NSS) FROM EMPLEADO e, DEPARTAMENTO d WHERE d.Nombre_D = 'Investigación';",
     "SELECT SUM(e.NSS) FROM EMPLEADO e, DEPARTAMENTO d WHERE e.Num_Dep = d.Numero_D AND d.Nombre_D = 'Investigación';"],
    1,
    "Se cuentan los empleados (COUNT sobre NSS) tras enlazar con el departamento y filtrar por su nombre. Contar sobre DEPARTAMENTO devuelve cuántos departamentos se llaman así, no cuántos empleados tiene (primera). Sin enlace se cuenta el producto cartesiano (tercera). SUM sobre un NSS de texto no tiene sentido (cuarta).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 15")

add("5", "media", "clase", "Empresa 16", [EMPLEADO],
    "Número de salarios diferentes que hay en la empresa. ¿Cuál es la consulta correcta?",
    ["SELECT COUNT(Salario) FROM EMPLEADO;",
     "SELECT DISTINCT COUNT(Salario) FROM EMPLEADO;",
     "SELECT COUNT(*) FROM EMPLEADO;",
     "SELECT COUNT(DISTINCT Salario) FROM EMPLEADO;"],
    3,
    "COUNT(DISTINCT Salario) cuenta cuántos valores de salario distintos existen. COUNT(Salario) cuenta filas con salario, incluidos repetidos (primera). DISTINCT COUNT(...) aplica el distinct sobre un único número, no sirve (segunda). COUNT(*) cuenta empleados, no salarios diferentes (tercera).",
    "Ejercicio de clase · Esquema EMPRESA, consulta 16")

add("5", "alta", "clase", "PERSONA j", [PERSONA],
    "Obtén el sueldo medio de las personas de Madrid agrupadas por profesión. ¿Cuál es la consulta correcta?",
    ["SELECT profesion, AVG(salario) FROM PERSONA WHERE ciudad = 'Madrid';",
     "SELECT profesion, AVG(salario) FROM PERSONA WHERE ciudad = 'Madrid' GROUP BY profesion;",
     "SELECT profesion, AVG(salario) FROM PERSONA GROUP BY profesion HAVING ciudad = 'Madrid';",
     "SELECT profesion, AVG(salario) FROM PERSONA WHERE ciudad = 'Madrid' GROUP BY salario;"],
    1,
    "Al mostrar profesión junto a una función de grupo hay que agrupar por profesión, y el filtro de ciudad va en el WHERE. Sin GROUP BY (primera) la consulta es inválida al mezclar columna y agregado. El filtro de ciudad no puede ir en HAVING como condición de fila (tercera). Agrupar por salario (cuarta) no responde a la pregunta.",
    "Ejercicio de clase · Esquema PERSONA, apartado j)")

add("5", "alta", "clase", "PERSONA k", [PERSONA],
    "Sueldo medio de las personas de Madrid agrupadas por profesión, solo cuando la media de la profesión supere los 1000 euros, ordenado por profesión. ¿Cuál es la consulta correcta?",
    ["SELECT profesion, AVG(salario) FROM PERSONA WHERE ciudad = 'Madrid' AND AVG(salario) > 1000 GROUP BY profesion ORDER BY profesion;",
     "SELECT profesion, AVG(salario) FROM PERSONA WHERE ciudad = 'Madrid' GROUP BY profesion HAVING salario > 1000 ORDER BY profesion;",
     "SELECT profesion, AVG(salario) FROM PERSONA WHERE ciudad = 'Madrid' GROUP BY profesion HAVING AVG(salario) > 1000 ORDER BY profesion;",
     "SELECT profesion, AVG(salario) FROM PERSONA WHERE ciudad = 'Madrid' ORDER BY profesion HAVING AVG(salario) > 1000 GROUP BY profesion;"],
    2,
    "La condición sobre un resultado agregado (la media del grupo) va en HAVING, no en WHERE (primera). En HAVING hay que repetir la función AVG(salario); salario suelto no es válido tras agrupar (segunda). El orden de cláusulas correcto es WHERE, GROUP BY, HAVING y por último ORDER BY (la cuarta los desordena).",
    "Ejercicio de clase · Esquema PERSONA, apartado k)")

add("5", "alta", "refuerzo", None, [EMPLEADO, DEPART],
    "Número de empleados que tiene cada departamento, mostrando el nombre del departamento. ¿Cuál es la consulta correcta?",
    ["SELECT d.Nombre_D, COUNT(*) FROM DEPARTAMENTO d, EMPLEADO e WHERE d.Numero_D = e.Num_Dep;",
     "SELECT d.Nombre_D, COUNT(*) FROM DEPARTAMENTO d, EMPLEADO e WHERE d.Numero_D = e.Num_Dep GROUP BY d.Nombre_D;",
     "SELECT d.Nombre_D, COUNT(*) FROM DEPARTAMENTO d, EMPLEADO e GROUP BY d.Nombre_D;",
     "SELECT d.Nombre_D, COUNT(*) FROM DEPARTAMENTO d, EMPLEADO e WHERE d.Numero_D = e.Num_Dep AND COUNT(*) > 0 GROUP BY d.Nombre_D;"],
    1,
    "Hay que enlazar las tablas y agrupar por el nombre de departamento para contar sus empleados. Sin GROUP BY (primera) no se puede mostrar el nombre junto al conteo. Sin el enlace (tercera) se cuenta el producto cartesiano. No se puede usar COUNT en el WHERE (cuarta); esa condición iría en HAVING.",
    "Refuerzo · agregación con JOIN de dos tablas")

# ============================= TEMA 6: Subconsultas =============================

add("6", "alta", "clase", "Empresa 17", [TRABAJA],
    "NSS de los empleados que trabajan en el mismo proyecto y con las mismas horas que el empleado con NSS = '28/342139'. ¿Cuál es la consulta correcta?",
    ["SELECT DISTINCT NSS_E FROM TRABAJA_EN WHERE Cod_Proy IN (SELECT Cod_Proy FROM TRABAJA_EN WHERE NSS_E = '28/342139');",
     "SELECT DISTINCT NSS_E FROM TRABAJA_EN WHERE (Cod_Proy, Horas) IN (SELECT Cod_Proy, Horas FROM TRABAJA_EN WHERE NSS_E = '28/342139');",
     "SELECT DISTINCT NSS_E FROM TRABAJA_EN WHERE (Cod_Proy, Horas) IN (SELECT Cod_Proy, Horas FROM TRABAJA_EN WHERE NSS_E = '28/342139') AND NSS_E <> '28/342139';",
     "SELECT NSS_E FROM TRABAJA_EN WHERE Horas IN (SELECT Horas FROM TRABAJA_EN WHERE NSS_E = '28/342139');"],
    2,
    "Hay que comparar a la vez proyecto y horas, con la pareja (Cod_Proy, Horas), y excluir al propio empleado de referencia. Comparar solo el proyecto (primera) o solo las horas (cuarta) deja fuera la otra condición. La segunda acierta con la pareja pero no excluye a '28/342139', que cumpliría su propia condición.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 17")

add("6", "alta", "clase", "Empresa 18", [EMPLEADO, FAMILIAR],
    "NSS, nombre y apellidos de los empleados que no tienen familiares a su cargo. ¿Cuál es la consulta correcta?",
    ["SELECT NSS, Nombre, Apellidos FROM EMPLEADO WHERE NSS IN (SELECT NSSE FROM FAMILIAR);",
     "SELECT NSS, Nombre, Apellidos FROM EMPLEADO WHERE NSS NOT IN (SELECT NSS FROM FAMILIAR);",
     "SELECT NSS, Nombre, Apellidos FROM EMPLEADO e WHERE NOT EXISTS (SELECT * FROM FAMILIAR);",
     "SELECT NSS, Nombre, Apellidos FROM EMPLEADO WHERE NSS NOT IN (SELECT NSSE FROM FAMILIAR);"],
    3,
    "Los que no tienen familiares son aquellos cuyo NSS no aparece como NSSE en FAMILIAR, de ahí NOT IN. IN (primera) devuelve justo los contrarios, los que sí tienen. FAMILIAR no tiene columna NSS, su clave ajena es NSSE (segunda). El NOT EXISTS de la tercera no está correlacionado con el empleado, así que mira si FAMILIAR está vacía y devuelve a todos o a nadie.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 18")

add("6", "alta", "clase", "Empresa 19", [EMPLEADO, FAMILIAR],
    "Nombre y apellidos de los empleados que tengan 2 o más familiares a su cargo. ¿Cuál es la consulta correcta?",
    ["SELECT e.Nombre, e.Apellidos FROM EMPLEADO e WHERE NSS IN (SELECT NSSE FROM FAMILIAR GROUP BY NSSE HAVING COUNT(*) >= 2);",
     "SELECT e.Nombre, e.Apellidos FROM EMPLEADO e WHERE NSS IN (SELECT NSSE FROM FAMILIAR WHERE COUNT(*) >= 2);",
     "SELECT e.Nombre, e.Apellidos FROM EMPLEADO e WHERE NSS IN (SELECT NSSE FROM FAMILIAR GROUP BY NSSE HAVING COUNT(*) > 2);",
     "SELECT e.Nombre, e.Apellidos FROM EMPLEADO e WHERE NSS IN (SELECT NSSE FROM FAMILIAR GROUP BY NSSE);"],
    0,
    "Se agrupa FAMILIAR por NSSE y se filtra con HAVING COUNT(*) >= 2. COUNT no puede ir en WHERE (segunda); las condiciones sobre agregados van en HAVING. '> 2' deja fuera a los que tienen exactamente 2 (tercera). Sin HAVING (cuarta) salen todos los que tienen al menos un familiar.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 19")

add("6", "alta", "clase", "Empresa 20", [EMPLEADO, DEPART],
    "Por cada departamento que tenga más de 5 empleados, obtén el nombre del departamento y el número de empleados que ganan más de 3000 euros. ¿Cuál es la consulta correcta?",
    ["SELECT d.Nombre_D, COUNT(*) FROM DEPARTAMENTO d, EMPLEADO e WHERE d.Numero_D = e.Num_Dep AND e.Salario > 3000 GROUP BY d.Nombre_D HAVING COUNT(*) > 5;",
     "SELECT d.Nombre_D, COUNT(*) FROM DEPARTAMENTO d, EMPLEADO e WHERE d.Numero_D = e.Num_Dep AND e.Salario > 3000 AND d.Numero_D IN (SELECT Num_Dep FROM EMPLEADO GROUP BY Num_Dep HAVING COUNT(*) > 5) GROUP BY d.Nombre_D;",
     "SELECT d.Nombre_D, COUNT(*) FROM DEPARTAMENTO d, EMPLEADO e WHERE d.Numero_D = e.Num_Dep GROUP BY d.Nombre_D HAVING COUNT(*) > 5 AND e.Salario > 3000;",
     "SELECT d.Nombre_D, COUNT(*) FROM DEPARTAMENTO d, EMPLEADO e WHERE e.Salario > 3000 GROUP BY d.Nombre_D;"],
    1,
    "Hay dos conteos distintos: el de 'más de 5 empleados' cuenta toda la plantilla del departamento, mientras que el COUNT externo solo cuenta a los que ganan más de 3000. Por eso el tamaño del departamento se comprueba en una subconsulta aparte. Si se mezcla todo en el mismo HAVING (primera), el '> 5' se aplicaría solo a los que ya ganan más de 3000. La tercera pone una condición de fila en el HAVING y la cuarta omite el enlace.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 20")

add("6", "alta", "clase", "Empresa 21", [EMPLEADO],
    "Nombre y apellidos de los empleados con un salario mayor que el de cualquiera de los empleados del departamento 5 (mayor que todos ellos). ¿Cuál es la consulta correcta?",
    ["SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario > ANY (SELECT Salario FROM EMPLEADO WHERE Num_Dep = 5);",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario > (SELECT Salario FROM EMPLEADO WHERE Num_Dep = 5);",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario > ALL (SELECT Salario FROM EMPLEADO WHERE Num_Dep = 5);",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario >= ALL (SELECT Salario FROM EMPLEADO WHERE Num_Dep = 5);"],
    2,
    "Ser mayor que cualquiera de todos ellos significa superar al mayor: eso es > ALL. > ANY (primera) bastaría con superar al menor del grupo. Comparar con = simple frente a una subconsulta de varias filas da error (segunda). >= ALL (cuarta) incluiría a quien empate con el máximo, no estrictamente mayor.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 21")

add("6", "alta", "clase", "Empresa 22", [EMPLEADO, FAMILIAR],
    "Nombre y apellidos de los empleados que tienen algún familiar con su mismo nombre y sexo. ¿Cuál es la consulta correcta?",
    ["SELECT e.Nombre, e.Apellidos FROM EMPLEADO e WHERE EXISTS (SELECT * FROM FAMILIAR f WHERE e.Nombre = f.Nombre AND e.Sexo = f.Sexo);",
     "SELECT e.Nombre, e.Apellidos FROM EMPLEADO e WHERE EXISTS (SELECT * FROM FAMILIAR f WHERE e.NSS = f.NSSE AND e.Nombre = f.Nombre AND e.Sexo = f.Sexo);",
     "SELECT e.Nombre, e.Apellidos FROM EMPLEADO e WHERE (Nombre, Sexo) IN (SELECT Nombre, Sexo FROM FAMILIAR);",
     "SELECT e.Nombre, e.Apellidos FROM EMPLEADO e WHERE EXISTS (SELECT * FROM FAMILIAR f WHERE e.NSS = f.NSSE OR e.Nombre = f.Nombre);"],
    1,
    "El familiar debe ser de ese empleado, por eso la correlación e.NSS = f.NSSE es imprescindible, junto a la coincidencia de nombre y sexo. Sin esa correlación (primera y tercera) basta con que cualquier familiar de la empresa comparta nombre y sexo. La cuarta usa OR, que relaja las condiciones y mezcla casos que no corresponden.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 22")

add("6", "alta", "refuerzo", None, [EMPLEADO],
    "Nombre y apellidos de los empleados cuyo salario es superior a la media de salarios de la empresa. ¿Cuál es la consulta correcta?",
    ["SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario > AVG(Salario);",
     "SELECT Nombre, Apellidos FROM EMPLEADO HAVING Salario > (SELECT AVG(Salario) FROM EMPLEADO);",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario > (SELECT AVG(Salario) FROM EMPLEADO);",
     "SELECT Nombre, Apellidos FROM EMPLEADO WHERE Salario > ALL (SELECT AVG(Salario) FROM EMPLEADO);"],
    2,
    "La media se calcula en una subconsulta y se compara fila a fila en el WHERE. No se puede poner una función de grupo directamente en el WHERE (primera). HAVING sin GROUP BY no filtra fila a fila como se necesita aquí (segunda). > ALL funciona pero es innecesario cuando la subconsulta devuelve un solo valor; la forma directa con > es la esperada.",
    "Refuerzo · subconsulta escalar con función de agregación")

# ============================= TEMA 7: Conjuntos y division =============================

add("7", "alta", "clase", "Empresa 23", [EMPLEADO, PROYECTO, TRABAJA],
    "Nombre de todos los empleados que trabajan en todos los proyectos del departamento 5 (división relacional). ¿Cuál es la consulta correcta?",
    ["SELECT Nombre FROM EMPLEADO e WHERE e.NSS IN (SELECT NSS_E FROM TRABAJA_EN t, PROYECTO p WHERE t.Cod_Proy = p.Cod_P AND p.Num_Dep = 5);",
     "SELECT Nombre FROM EMPLEADO e WHERE NOT EXISTS (SELECT * FROM PROYECTO p WHERE p.Num_Dep = 5 AND NOT EXISTS (SELECT * FROM TRABAJA_EN t WHERE t.NSS_E = e.NSS AND t.Cod_Proy = p.Cod_P));",
     "SELECT Nombre FROM EMPLEADO e WHERE EXISTS (SELECT * FROM PROYECTO p WHERE p.Num_Dep = 5 AND EXISTS (SELECT * FROM TRABAJA_EN t WHERE t.NSS_E = e.NSS AND t.Cod_Proy = p.Cod_P));",
     "SELECT Nombre FROM EMPLEADO e WHERE NOT EXISTS (SELECT * FROM TRABAJA_EN t WHERE t.NSS_E = e.NSS AND t.Cod_Proy IN (SELECT Cod_P FROM PROYECTO WHERE Num_Dep = 5));"],
    1,
    "La división se expresa como: no existe ningún proyecto del departamento 5 en el que el empleado NO trabaje. Ese doble NOT EXISTS es la segunda opción. La primera y la tercera solo exigen que trabaje en alguno de esos proyectos, no en todos. La cuarta niega que trabaje en cualquiera de ellos, que es lo contrario de lo pedido.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 23")

add("7", "alta", "clase", "Empresa 24", [PROYECTO, DEPART, EMPLEADO, TRABAJA],
    "Lista de los códigos de proyecto en los que participa alguien apellidado 'Silvano', ya sea como trabajador o como gerente del departamento al que pertenece el proyecto. ¿Cuál es la consulta correcta?",
    ["(SELECT p.Cod_P FROM PROYECTO p, DEPARTAMENTO d, EMPLEADO e WHERE p.Num_Dep = d.Numero_D AND d.NSS_Gerente = e.NSS AND e.Apellidos = 'Silvano') INTERSECT (SELECT t.Cod_Proy FROM TRABAJA_EN t, EMPLEADO e WHERE e.NSS = t.NSS_E AND e.Apellidos = 'Silvano');",
     "SELECT t.Cod_Proy FROM TRABAJA_EN t, EMPLEADO e WHERE e.NSS = t.NSS_E AND e.Apellidos = 'Silvano';",
     "(SELECT p.Cod_P FROM PROYECTO p, DEPARTAMENTO d, EMPLEADO e WHERE p.Num_Dep = d.Numero_D AND d.NSS_Gerente = e.NSS AND e.Apellidos = 'Silvano') UNION (SELECT t.Cod_Proy FROM TRABAJA_EN t, EMPLEADO e WHERE e.NSS = t.NSS_E AND e.Apellidos = 'Silvano');",
     "(SELECT p.Cod_P FROM PROYECTO p, DEPARTAMENTO d, EMPLEADO e WHERE p.Num_Dep = d.Numero_D AND d.NSS_Gerente = e.NSS AND e.Apellidos = 'Silvano') MINUS (SELECT t.Cod_Proy FROM TRABAJA_EN t, EMPLEADO e WHERE e.NSS = t.NSS_E AND e.Apellidos = 'Silvano');"],
    2,
    "El 'o' del enunciado pide la unión de dos conjuntos: proyectos cuyo gerente se apellida Silvano y proyectos donde trabaja un Silvano. UNION los combina sin duplicados. INTERSECT (primera) dejaría solo los que cumplen ambas a la vez. Quedarse con una sola rama (segunda) ignora la otra vía. MINUS (cuarta) resta en lugar de unir.",
    "Ejercicio de clase · Esquema EMPRESA, consulta 24")

# ============================= Rebalanceo del indice correcto =============================
# La app baraja las opciones en cada presentacion, asi que en pantalla no hay patron.
# Aun asi igualamos el indice correcto en el propio JSON, por si se desactiva el barajado.
import random
rng = random.Random(2026)
objetivos = [i % 4 for i in range(len(P))]   # 0,1,2,3,0,1,2,3...
rng.shuffle(objetivos)                        # sin patron posicional

for q, t in zip(P, objetivos):
    ops = q["opciones"]
    correcta_txt = ops[q["correcta"]]
    resto = [op for j, op in enumerate(ops) if j != q["correcta"]]
    nuevo = [None, None, None, None]
    nuevo[t] = correcta_txt
    it = iter(resto)
    for k in range(4):
        if nuevo[k] is None:
            nuevo[k] = next(it)
    q["opciones"] = nuevo
    q["correcta"] = t

# ============================= Ensamblado =============================

banco = {"meta": {}, "preguntas": []}
conteo = collections.Counter()
conteo_dif = collections.Counter()
correctas = collections.Counter()

for i, q in enumerate(P, start=1):
    assert len(q["opciones"]) == 4, f"pregunta {i} no tiene 4 opciones"
    assert 0 <= q["correcta"] <= 3
    conteo[q["tema"]] += 1
    conteo_dif[q["dificultad"]] += 1
    correctas[q["correcta"]] += 1
    banco["preguntas"].append({
        "id": f"SQL-{i:03d}",
        "tema": q["tema"],
        "temaNombre": TEMAS[q["tema"]],
        "tablas": q["tablas"],
        "enunciado": q["enunciado"],
        "opciones": q["opciones"],
        "correcta": q["correcta"],
        "justificacion": q["justificacion"],
        "fuente": q["fuente"],
        "dificultad": q["dificultad"],
        "origen": q["origen"],
        "confirmada": True,
    })

temas_meta = []
for tid, nombre in TEMAS.items():
    temas_meta.append({"id": tid, "nombre": nombre, "total": conteo[tid]})

banco["meta"] = {
    "titulo": "El Lenguaje SQL — Práctica de test 2026",
    "asignatura": "Bases de Datos · El Lenguaje SQL",
    "fuente": "Ejercicios de clase (esquema PERSONA y esquema EMPRESA, 24 consultas) + preguntas de refuerzo. Soluciones validadas con el guion .sql del profesor.",
    "version": "2026",
    "totalPreguntas": len(P),
    "temas": temas_meta,
    "campos": {
        "dificultad": "'alta' o 'media'",
        "origen": "'clase' (ejercicio del temario) o 'refuerzo' (pregunta adicional)",
        "correcta": "Índice 0-3 de la opción correcta. La app baraja las opciones en cada presentación.",
    },
}

with open("/home/claude/sql-app/banco_sql_2026.json", "w", encoding="utf-8") as f:
    json.dump(banco, f, ensure_ascii=False, indent=2)

print("Total preguntas:", len(P))
print("Por tema:", dict(conteo))
print("Por dificultad:", dict(conteo_dif))
print("Distribución de la opción correcta (0-3):", dict(correctas))
print("Ejercicios de clase:", sum(1 for q in P if q["origen"] == "clase"))
print("Refuerzo:", sum(1 for q in P if q["origen"] == "refuerzo"))
