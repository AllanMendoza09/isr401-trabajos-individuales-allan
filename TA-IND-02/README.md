# TA-IND-02 — Priorización de requisitos

**Autor:** Mendoza Palma Allan Jeremy  
**Asignatura:** Ingeniería de Requisitos (ISR-401), Unidad 2, paralelo B  
**Institución:** Universidad Técnica Estatal de Quevedo  
**Período:** SPA 2026–2027  
**Dominio:** Unidad educativa: matrícula y calificaciones

## Alcance del primer commit

Esta versión contiene únicamente la estructura reproducible del proyecto individual. Incluye la portada, una tabla con información académica, la bibliografía y las instrucciones para compilar. No incluye requisitos, priorizaciones, instrumentos de investigación, respuestas de participantes, cálculos ni resultados evaluables.

El archivo principal utiliza `\IfFileExists` para incorporar nueve secciones cuando estas existan en futuras versiones. En este primer commit ninguna de esas secciones está incorporada.

## Estructura disponible

```text
TA-IND-02/
├── main.tex
├── referencias.bib
├── README.md
├── .gitignore
└── evidencias/
    └── MANIFIESTO.md
```

## Compilación reproducible

**Archivo principal:** `main.tex`  
**Clase:** `IEEEtran`, una columna, tamaño de 12 pt  
**Compilador:** pdfLaTeX  
**Bibliografía:** BibTeX, estilo `IEEEtran` (no Biber)

Requiere una instalación de TeX Live o MiKTeX con `IEEEtran`, `babel` (español), `inputenc`, `fontenc`, `lmodern`, `microtype`, `booktabs`, `longtable`, `array`, `graphicx`, `amsmath`, `tikz`, `hyperref` y el estilo de bibliografía `IEEEtran.bst`.

Desde la carpeta `TA-IND-02/`, ejecutar:

```bash
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

Se genera `main.pdf` localmente a partir de los archivos fuente. Este commit no incorpora el PDF ni archivos auxiliares de compilación.

## Bibliografía

El archivo `referencias.bib` contiene las seis entradas del borrador bibliográfico existente, con las claves `pohl2025`, `wiegers2013`, `ireb2026`, `iso29148`, `lopdp2021` y `acm2018`. Los metadatos de estas entradas deben contrastarse con la guía original de la actividad antes de la entrega definitiva.

## Privacidad y evidencias

El archivo `evidencias/MANIFIESTO.md` contiene únicamente el encabezado para el registro anonimizado de participaciones. No hay filas de participantes ni evidencias recolectadas en esta versión. Los nombres, contactos, identificaciones, formularios firmados y otras evidencias identificables no se publican en el repositorio.

## Control de alcance

Este proyecto se limita a matrícula y calificaciones de una unidad educativa. No incorpora contenidos sobre ventas, negocios eléctricos, recaudación predial ni entrevistas de otras actividades.
