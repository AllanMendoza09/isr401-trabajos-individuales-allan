# TA-IND-02 — Priorización de requisitos de una unidad educativa

**Responsable:** Mendoza Palma Allan Jeremy  
**Asignatura:** Ingeniería de Requisitos (ISR-401), Unidad 2, paralelo B  
**Institución:** Universidad Técnica Estatal de Quevedo  
**Período:** SPA 2026–2027  
**Dominio:** Unidad educativa: matrícula y calificaciones

## Alcance del avance

El informe presenta una especificación individual de doce requisitos funcionales y ocho de calidad, una propuesta de prioridades MoSCoW, el cuestionario Kano empleado y el procedimiento de votación ponderada. El catálogo y las justificaciones se han organizado para el análisis de los procesos de matrícula y calificaciones. Los puntos de esfuerzo y umbrales representan hipótesis de trabajo, no capacidades medidas ni acuerdos institucionales. Los datos de las encuestas y votaciones conservan las respuestas efectivamente recibidas bajo códigos P01–P08.

## Estructura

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
│   └── 04_votacion.tex
├── datos/
│   ├── requisitos.csv
│   ├── moscow.csv
│   ├── kano_instrumento.csv
│   ├── kano_respuestas.csv
│   └── votacion.csv
└── evidencias/
    └── MANIFIESTO.md
```

## Reproducibilidad

Documento `IEEEtran` en una columna y 12 puntos, con bibliografía `IEEEtran.bst` y BibTeX. Los paquetes necesarios están declarados en `main.tex`: `inputenc`, `fontenc`, `babel`, `lmodern`, `microtype`, `booktabs`, `longtable`, `array`, `graphicx`, `amsmath`, `tikz` y `hyperref`. Desde `TA-IND-02/`, ejecutar:

```bash
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

## Datos y controles

Los identificadores RF-01 a RF-12 y RNF-01 a RNF-08 aparecen de manera consistente en las tablas LaTeX y en los archivos `requisitos.csv`, `moscow.csv` y `votacion.csv`. El esfuerzo total propuesto es de 92 puntos y la categoría Must reúne 44 puntos (47,83 %, dentro del 60 % permitido).

Las características Kano K01–K08 se relacionan con RF-04, RF-06, RF-08, RF-10, RF-11, RNF-01, RNF-04 y RNF-05. Las preguntas de `kano_instrumento.csv` mantienen su formulación tal como fue aplicada. Las 40 parejas de respuesta codificadas P01–P05 se encuentran en `kano_respuestas.csv`. La votación de P06–P08 contiene 20 valores enteros por persona, cuya suma individual es 100; se conserva sin alteración en `votacion.csv`. La clasificación de preferencias Kano y el cálculo de puntuaciones agregadas se realizan a partir de estos registros, no mediante estimaciones.

## Consentimiento y confidencialidad

Según la confirmación del responsable de la actividad, las ocho personas adultas participantes firmaron el mismo consentimiento informado antes de contestar sus instrumentos. El consentimiento firmado se conserva íntegro, sin corregir, sustituir ni modificar retrospectivamente su redacción, en la carpeta institucional privada. No se incluyen firmas ni formularios identificables en GitHub. La sección documental correspondiente no forma parte de este avance.

`evidencias/MANIFIESTO.md` registra solo códigos, técnica, fechas de envío de las respuestas y las huellas SHA-256 comunicadas. Los hashes pueden verificarse exclusivamente con acceso a los archivos privados originales. Los nombres, cédulas, teléfonos, correos, fotografías y formularios firmados están excluidos del repositorio público.

## Límite de esta versión

El archivo principal integra únicamente `00_fundamento.tex` a `04_votacion.tex`. La comparación de métodos, correlación de Spearman, decisión de primera versión y apartados documentales de cierre se incorporarán en la etapa correspondiente. No se presentan aquí resultados no desarrollados ni decisiones atribuidas a la unidad educativa.
