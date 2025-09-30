# Detección de parametros/ variables que influyen en el grado escolar promedio de la CDMX (2000, 2010, 2020)

## Objetivo 

El oobjetivo de este proyecto fue analizar los 3 conjuntos de datos de las anteriores decadas (2000, 2010 y 2020) para determinar 
los parametros o variables que tienen mayor influencia sobre el GEP en la ciudad de México, se probaron mas de 130 variables en los 3 casos.

## Hallazgos

Tras realizar todo el proceso de ETL se encontro que las variales de mayor relevancia en el G.E.P fuerón:

* promedio de habitantes por vivienda (relación inversa proporcional) para el año 2000
* promedio de habitantes por vivienda (relación inverda), tamaño de la localidad (relación directa )y promedio de hijos nacidos (relación inversa) para el año 2010 y 2020

## Enlaces

Para más detalles se puede consultar el análisis completo, con visualización y descripción del método y explicación del código en la siguiente liga:
+ <a href = "https://drive.google.com/file/d/1PxQgPj_RETEtpzo-J7ZWG6USkeYt3h3N/view?usp=sharing">Analisis completo sobre los parámetros que influyen en el grado escolar promedio</a><br>

## Consideraciones

Aunque el código adjunto en GPE_CDMX esta localizado solo para la ciudad de México es posible editarlo para cualquier entidad del país, incluso para el país completo, si es de su interés puede descargar el repositorio y realizar sus propias explraciones, el archivo contiene todas las funciones para realizar un análisis exploratorio completo, unicamente reuiere que se proporcione el nombre de la entidad, en caso de no proporcionarla el análisis se realizara sobre todo el territorio nacional.

## Tecnologias empleadas

+ Pandas
+ Numpy
+ Matplotlib.pyploy
+ Matplotlib.tick
+ Funciones personalizadas
