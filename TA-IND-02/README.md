# TA-IND-02 — Priorización de requisitos: matrícula y calificaciones

**Autor:** Mendoza Palma Allan Jeremy  
**Carrera:** Ingeniería de Software — Universidad Técnica Estatal de Quevedo  
**Asignatura:** Ingeniería de Requisitos, ISR-401, paralelo B, Unidad 2  
**Actividad:** TA-IND-02 — Trabajo individual: priorización de requisitos con MoSCoW, Kano y votación ponderada  
**Período:** SPA 2026–2027  
**Dominio:** Unidad educativa: matrícula y calificaciones

## Contenido y procedencia

El informe reúne doce requisitos funcionales y ocho de calidad medibles, MoSCoW con esfuerzo relativo, ocho características Kano, votaciones ponderadas, contraste de métodos, correlación de Spearman con rangos medios y propuesta de primera versión. Los umbrales son objetivos académicos y las prioridades corresponden a un ejercicio de análisis, no a decisiones de una institución educativa identificada.

La base del catálogo de requisitos y la distribución MoSCoW provienen de FORM-SIM-01, elaborada dentro del equipo MRS, y se reformularon y organizaron para este informe individual. Los datos de campo P01–P05 (Kano) y P06–P08 (votación) fueron recogidos por el autor durante aquella actividad. Según su confirmación, el docente permitió su utilización en TA-IND-02. El análisis comparativo, la interpretación y la decisión de primera versión se documentan en este trabajo. La atribución de contribuciones particulares dentro de las tablas colaborativas no se confunde con la autoría individual de esta revisión.

## Estructura reproducible

```text
TA-IND-02/
├── .gitignore
├── README.md
├── main.tex
├── main.pdf
├── referencias.bib
├── secciones/
│   ├── 00_fundamento.tex
│   ├── 01_requisitos.tex
│   ├── 02_moscow.tex
│   ├── 03_kano.tex
│   ├── 04_votacion.tex
│   ├── 05_comparacion.tex
│   ├── 06_decision.tex
│   ├── 07_uso_ia.tex
│   └── 08_consentimiento.tex
├── datos/
│   ├── requisitos.csv
│   ├── moscow.csv
│   ├── kano_instrumento.csv
│   ├── kano_respuestas.csv
│   ├── votacion.csv
│   ├── calcular_resultados.py
│   └── calculos/
│       ├── kano_pares_clasificadas.csv
│       ├── kano_frecuencias.csv
│       ├── votacion_agregada.csv
│       ├── comparacion_rangos.csv
│       └── resumen.json
├── tablas/
│   ├── tabla_comparacion.tex
│   ├── tabla_kano.tex
│   └── figura_rangos.tex
└── evidencias/
    └── MANIFIESTO.md
```

## Compilación y cálculo

El archivo principal es `main.tex`, clase `IEEEtran` en una columna y 12 pt, formato `IEEEtran.bst` con **BibTeX**. Requiere TeX Live o MiKTeX con paquetes `inputenc`, `fontenc`, `babel` (español, `es-tabla`), `lmodern`, `microtype`, `booktabs`, `longtable`, `array`, `graphicx`, `amsmath`, `tikz` (biblioteca `babel`), `enumitem`, `url` y `hyperref`. El programa de análisis requiere Python 3 sin bibliotecas de terceros.

Ejecutar desde `TA-IND-02/`:

```bash
python datos/calcular_resultados.py
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

En instalaciones donde el comando `bibtex` no esté operativo pero sí `bibtex8`, puede sustituirse solamente la segunda orden por `bibtex8 main`.

El programa valida veinte requisitos, ocho parejas por cada uno de cinco participantes, veinte votos enteros por cada una de tres personas, cien puntos por participante, las categorías MoSCoW, la suma del esfuerzo Must y los códigos utilizados. Clasifica las 40 parejas con la matriz Kano de 5 × 5, calcula las frecuencias y la moda por característica, suma los 300 puntos de voto, asigna rangos medios y obtiene Spearman como Pearson sobre los rangos. Cuando no hay variación en alguno de los dos vectores, el coeficiente es matemáticamente indefinido. El script escribe los archivos de `datos/calculos/` y genera las dos tablas y la figura TikZ de `tablas/`.

Los valores reproducidos son 44/92 puntos Must (47,826087 %), 300 puntos votados y rho de Spearman de 0,660499941. Los CSV `kano_respuestas.csv` y `votacion.csv` contienen los datos originales codificados; no se reescriben para efectuar el análisis. La primera respuesta registrada como P03 corresponde a las 15:51:14 del 27/11/2026 y P04 a las 15:53:50. La reclasificación de etiquetas no modifica los valores Kano.

## Protección de datos y evidencias

El documento de consentimiento firmado durante FORM-SIM-01 se conserva sin modificar en una ubicación institucional privada. Los originales, fotografías de firmas y datos personales no forman parte del repositorio. `evidencias/MANIFIESTO.md` contiene códigos P01–P08, técnica, fecha de respuesta, archivo privado y SHA-256 informado; estas huellas no se han recalculado contra las imágenes privadas durante esta revisión. Se debe controlar el acceso a las evidencias personales de conformidad con las obligaciones aplicables de protección de datos.

## Control de calidad

El informe cita seis fuentes bibliográficas con las claves obligatorias y utiliza citas localizadas. La clasificación Kano se aplica con filas funcionales y columnas disfuncionales, conserva una Q en K07 y no convierte sus etiquetas en rangos aritméticos. Las diferencias de prioridad se analizan por ID y las decisiones propuestas para la primera versión no equivalen a compromisos institucionales.
