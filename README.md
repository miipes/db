# El Lenguaje SQL — Práctica de test 2026

Aplicación web estática para practicar SQL en formato tipo test. Cada pregunta plantea un esquema de tablas y un objetivo («quiero obtener X»), con cuatro opciones muy parecidas pensadas para distinguir los errores típicos. No necesita servidor, base de datos ni instalación: son cuatro archivos.

## Qué incluye

- **41 preguntas** repartidas en 7 bloques: DDL, DML, consultas básicas, combinaciones y JOIN, agregación y agrupación, subconsultas, y conjuntos y división.
- Los **35 ejercicios de clase** completos, marcados como *Ejercicio de clase*: los 11 apartados (a–k) del esquema PERSONA y las 24 consultas del esquema de empresa (EMPLEADO, PROYECTO, DEPARTAMENTO, FAMILIAR, TRABAJA_EN).
- **6 preguntas de refuerzo** adicionales, marcadas como *Refuerzo*, con énfasis en JOIN de dos tablas.
- Soluciones contrastadas con el guion `.sql` del profesor; cada pregunta lleva una explicación de por qué falla cada distractor.

## Cómo se usa

Cuatro modos desde la pantalla de inicio:

1. **Repaso por tema** — eliges uno o varios bloques y respondes con la solución y la explicación tras cada pregunta.
2. **Repetición espaciada** — un motor Leitner de 5 cajas prioriza lo que más fallas y da más peso a las preguntas difíciles.
3. **Examen simulado** — selección proporcional por tema, cronómetro opcional, nota sobre 10 y revisión completa al terminar.
4. **Solo difíciles** — únicamente las preguntas de dificultad alta (JOIN, subconsultas, división, HAVING).

Las opciones se barajan en cada presentación, así que la posición de la respuesta correcta cambia siempre y no se puede memorizar una letra.

El progreso (respuestas, cajas Leitner y notas de examen) se guarda en el navegador. Desde **Ajustes** puedes exportarlo a un archivo, importarlo en otro dispositivo o borrarlo.

## Cómo ejecutarla

La app carga el banco con `fetch`, y los navegadores bloquean esa carga si abres el HTML con doble clic (`file://`). Tienes dos opciones:

**En local, con un servidor sencillo:**

```bash
cd sql-app
python3 -m http.server 8000
```

Después abre `http://localhost:8000` en el navegador.

**Publicada en GitHub Pages:**

1. Sube los cuatro archivos a un repositorio.
2. En *Settings → Pages*, selecciona la rama (`main`) y la carpeta raíz.
3. Abre la URL que te da GitHub.

## Archivos

| Archivo | Contenido |
|---|---|
| `index.html` | Estructura de la interfaz. |
| `styles.css` | Estilos (tema oscuro). |
| `app.js` | Lógica: modos, motor Leitner, examen, estadísticas. |
| `banco_sql_2026.json` | Banco de preguntas. Es el único archivo que necesitas tocar para añadir o corregir preguntas. |

## Formato del banco de preguntas

```json
{
  "meta": {
    "titulo": "...",
    "totalPreguntas": 41,
    "temas": [ { "id": "1", "nombre": "DDL...", "total": 2 } ]
  },
  "preguntas": [
    {
      "id": "SQL-001",
      "tema": "1",
      "temaNombre": "DDL: dominios y creacion de tablas",
      "tablas": ["PERSONA(DNI, nombre, ciudad, salario, ...)"],
      "enunciado": "Quieres crear un dominio que...",
      "opciones": ["...", "...", "...", "..."],
      "correcta": 1,
      "justificacion": "Por qué es correcta y por qué fallan las demás.",
      "fuente": "Ejercicio de clase · Esquema PERSONA, apartado a)",
      "dificultad": "media",
      "origen": "clase",
      "confirmada": true
    }
  ]
}
```

Notas sobre los campos:

- `tablas` (opcional) muestra el esquema de las relaciones implicadas en un recuadro encima del enunciado. Si una opción empieza por `SELECT`, `UPDATE`, `INSERT`, etc., la app la pinta en tipografía monoespaciada automáticamente.
- `correcta` es el índice (0–3) de la opción correcta. Da igual el valor que pongas de cara al usuario, porque la app baraja las opciones en cada presentación.
- `dificultad`: `"alta"` o `"media"`. Las altas alimentan el modo *Solo difíciles* y pesan más en la repetición espaciada.
- `origen`: `"clase"` (ejercicio del temario) o `"refuerzo"` (pregunta adicional).

## Añadir o corregir preguntas

Edita `banco_sql_2026.json` directamente, o regenera el banco con el script incluido:

```bash
python3 build_banco.py
```

El script comprueba que cada pregunta tenga 4 opciones, recalcula los totales por tema e iguala la distribución del índice correcto.
