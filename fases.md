Perfecto. Te dejo un **plan de implementación completo**, pensado para **construir el proyecto de principio a fin**, con enfoque académico, técnico y realista para tu caso del **TSP con Perth House Prices**.

La idea es que esto te sirva como hoja de ruta para:

* desarrollar el proyecto,
* organizar el código,
* saber qué construir primero y qué después,
* y llegar a un producto final presentable en el informe y en el video.

---

# Plan de implementación completo del proyecto

## 1. Objetivo general de implementación

Desarrollar una solución computacional en **Python** que permita optimizar el recorrido entre un conjunto de viviendas de un suburbio de Perth, Australia, utilizando un modelo basado en el **Problema del Agente Viajero (TSP)**, con el fin de obtener una ruta que minimice la distancia total recorrida.

---

# 2. Alcance del proyecto

## Alcance funcional

El proyecto debe permitir:

* cargar el dataset de viviendas,
* seleccionar un suburbio o distrito,
* filtrar las viviendas que serán analizadas,
* calcular la matriz de distancias entre ellas,
* formular el modelo TSP,
* resolver el modelo,
* mostrar la ruta obtenida,
* calcular la distancia total,
* exportar o visualizar los resultados.

## Alcance técnico

El proyecto se implementará como una solución de análisis y optimización, no como una aplicación empresarial compleja.

## Alcance académico

Debe evidenciar:

* modelamiento matemático,
* uso de datos reales,
* optimización,
* implementación computacional,
* salida verificable y explicable.

---

# 3. Propuesta tecnológica

## Lenguaje principal

**Python**

## Herramientas recomendadas

* `pandas` para manipulación de datos
* `numpy` para operaciones numéricas
* `geopy` o fórmula de Haversine para distancias
* `PuLP` para modelar y resolver el TSP
* `matplotlib` para visualización simple
* `Jupyter Notebook` o scripts `.py`

## Recomendación principal

Usar una implementación híbrida:

* **scripts modulares** para el proyecto,
* **notebook** solo para demostración y pruebas visuales.

---

# 4. Arquitectura funcional del proyecto

La solución debe dividirse en módulos simples y claros.

## Módulos propuestos

### 4.1. Módulo de carga de datos

Responsable de:

* leer el archivo CSV,
* validar existencia de columnas requeridas,
* devolver un DataFrame listo para procesar.

### 4.2. Módulo de preprocesamiento

Responsable de:

* filtrar por suburbio,
* seleccionar columnas necesarias,
* eliminar registros nulos o inválidos,
* limitar la cantidad de viviendas si es necesario.

### 4.3. Módulo de cálculo de distancias

Responsable de:

* recibir la lista de viviendas con coordenadas,
* calcular la distancia entre todos los pares,
* construir la matriz de distancias.

### 4.4. Módulo de modelado TSP

Responsable de:

* definir nodos,
* crear variables de decisión,
* formular la función objetivo,
* definir restricciones del problema.

### 4.5. Módulo de resolución

Responsable de:

* ejecutar el solver,
* validar el estado de la solución,
* extraer la ruta resultante.

### 4.6. Módulo de resultados

Responsable de:

* mostrar ruta final,
* mostrar distancia total,
* guardar resultados,
* generar visual simple.

### 4.7. Módulo principal

Responsable de:

* coordinar el flujo completo,
* ejecutar el proceso de extremo a extremo.

---

# 5. Estructura recomendada del proyecto

```text
perth_tsp_project/
│
├── data/
│   ├── raw/
│   │   └── perth_house_prices.csv
│   └── processed/
│       └── selected_suburb.csv
│
├── src/
│   ├── load_data.py
│   ├── preprocess.py
│   ├── distance_matrix.py
│   ├── tsp_model.py
│   ├── solver.py
│   ├── results.py
│   └── main.py
│
├── outputs/
│   ├── distance_matrix.csv
│   ├── selected_houses.csv
│   ├── route_result.csv
│   └── summary.txt
│
├── notebooks/
│   └── demo.ipynb
│
├── requirements.txt
└── README.md
```

---

# 6. Flujo completo de implementación

## Fase 1. Comprensión y exploración del dataset

### Objetivo

Entender la estructura del dataset y verificar si contiene la información necesaria.

### Actividades

* identificar columnas disponibles,
* localizar las columnas de:

  * suburbio,
  * latitud,
  * longitud,
  * identificador de vivienda,
* revisar si hay datos nulos,
* verificar consistencia general.

### Resultado esperado

Un conocimiento claro del dataset y de qué columnas usarás realmente.

---

## Fase 2. Definición del caso de estudio concreto

### Objetivo

Reducir el problema a un caso manejable y demostrable.

### Actividades

* seleccionar un suburbio específico,
* definir cuántas viviendas usarás,
* decidir si usarás todas las del suburbio o una muestra,
* justificar el tamaño del caso.

### Recomendación

Trabajar con un subconjunto pequeño o mediano, por ejemplo entre **6 y 12 viviendas**, para que el TSP exacto sea manejable.

### Resultado esperado

Un escenario definido y listo para modelar.

---

## Fase 3. Limpieza y preparación de datos

### Objetivo

Obtener un conjunto de datos limpio para alimentar el modelo.

### Actividades

* filtrar el suburbio elegido,
* conservar solo las columnas necesarias,
* eliminar registros sin coordenadas,
* validar que no existan duplicados relevantes,
* guardar una versión procesada si hace falta.

### Resultado esperado

Un DataFrame limpio con viviendas válidas para el análisis.

---

## Fase 4. Construcción de la matriz de distancias

### Objetivo

Transformar las coordenadas geográficas en una matriz de costos.

### Actividades

* recorrer cada par de viviendas,
* calcular la distancia geográfica entre cada par,
* construir una matriz cuadrada `n x n`,
* asignar distancia cero en la diagonal principal,
* exportar la matriz si quieres dejar evidencia.

### Consideraciones

Puedes usar:

* `geopy.distance`,
  o
* fórmula de Haversine.

### Resultado esperado

Una matriz de distancias utilizable por el modelo TSP.

---

## Fase 5. Formulación matemática del modelo

### Objetivo

Representar formalmente el problema en un modelo de optimización.

### Actividades

* definir el conjunto de nodos,
* definir variable binaria `x[i,j]`,
* construir la función objetivo,
* agregar restricciones:

  * una salida por nodo,
  * una entrada por nodo,
  * retorno al punto inicial,
  * eliminación de subtours.

### Modelo esperado

Un TSP de programación lineal entera.

### Resultado esperado

Un modelo matemático completo y coherente.

---

## Fase 6. Implementación del modelo en Python

### Objetivo

Traducir la formulación matemática a código ejecutable.

### Actividades

* crear las variables en `PuLP` o `Pyomo`,
* cargar la matriz de distancias,
* construir la función objetivo,
* programar restricciones,
* enlazar con el solver.

### Recomendación

Usar **PuLP** si quieres simplicidad.

### Resultado esperado

Código funcional del modelo TSP.

---

## Fase 7. Resolución del problema

### Objetivo

Ejecutar el modelo y obtener una solución válida.

### Actividades

* correr el solver,
* revisar el estado de la solución,
* capturar errores o soluciones inviables,
* extraer arcos activos,
* reconstruir la ruta final.

### Resultado esperado

Una ruta optimizada obtenida por el modelo.

---

## Fase 8. Validación de la solución

### Objetivo

Comprobar que la solución sí cumple las condiciones del problema.

### Actividades

* verificar que cada vivienda aparezca una sola vez,
* verificar que el recorrido regrese al punto inicial,
* verificar que no existan subtours,
* verificar que la distancia total se haya calculado correctamente.

### Resultado esperado

Confirmación de que la solución es válida y defendible.

---

## Fase 9. Generación de resultados y evidencias

### Objetivo

Preparar salidas claras para el informe y la exposición.

### Actividades

* generar una tabla con el orden de visita,
* calcular la distancia total,
* exportar resultados a CSV o TXT,
* generar una visualización básica:

  * puntos conectados,
  * grafo simple,
  * tabla resumen.

### Resultado esperado

Material listo para mostrar.

---

## Fase 10. Construcción del material de presentación

### Objetivo

Traducir la solución técnica a una presentación comprensible.

### Actividades

* resumir problema,
* mostrar dataset usado,
* explicar metodología,
* mostrar modelo elegido,
* mostrar resultados,
* incluir conclusión.

### Herramienta recomendada

**PowerPoint**

### Resultado esperado

Presentación lista para grabar en Loom.

---

## Fase 11. Documentación académica

### Objetivo

Alinear la implementación con lo exigido por el curso.

### Actividades

* redactar la solución final en el PDF,
* justificar por qué sí resuelve el problema,
* describir la herramienta de presentación,
* incluir ideas relevantes de aprendizaje,
* citar bibliografía en APA.

### Resultado esperado

Documento final coherente con el proyecto implementado.

---

# 7. Diseño lógico del sistema

## Entrada

* archivo CSV del dataset,
* suburbio seleccionado,
* cantidad de viviendas a analizar.

## Proceso

* carga,
* limpieza,
* filtrado,
* cálculo de distancias,
* optimización,
* obtención de ruta.

## Salida

* ruta óptima,
* distancia total,
* archivos de resultados,
* visualización o resumen.

---

# 8. Requerimientos funcionales del proyecto

* [ ] El sistema debe cargar un archivo CSV con datos de viviendas.
* [ ] El sistema debe permitir seleccionar un suburbio.
* [ ] El sistema debe filtrar viviendas con coordenadas válidas.
* [ ] El sistema debe construir una matriz de distancias.
* [ ] El sistema debe formular el problema TSP.
* [ ] El sistema debe resolver el modelo de optimización.
* [ ] El sistema debe mostrar la ruta resultante.
* [ ] El sistema debe calcular la distancia total recorrida.
* [ ] El sistema debe generar resultados legibles para exposición.

---

# 9. Requerimientos no funcionales

* [ ] El código debe ser claro y modular.
* [ ] El proyecto debe ser fácil de ejecutar.
* [ ] Los resultados deben ser reproducibles.
* [ ] La solución debe ser comprensible para fines académicos.
* [ ] El tiempo de ejecución debe ser razonable para un caso pequeño o mediano.

---

# 10. Estrategia de implementación recomendada

## Estrategia principal

Implementar primero una **versión mínima funcional** y luego mejorarla.

### Versión mínima funcional

Debe incluir:

* carga del dataset,
* filtro de suburbio,
* selección de viviendas,
* matriz de distancias,
* modelo TSP,
* ruta final.

### Versión mejorada

Puede incluir:

* visualización,
* exportación de resultados,
* comparación con una ruta aleatoria,
* heurística de respaldo.

---

# 11. Plan de riesgos técnicos

## Riesgo 1. El suburbio tiene demasiadas viviendas

### Mitigación

Tomar una muestra controlada de viviendas.

## Riesgo 2. El solver tarda demasiado

### Mitigación

Reducir el número de nodos o usar heurística de respaldo.

## Riesgo 3. El dataset tiene coordenadas faltantes

### Mitigación

Eliminar registros incompletos.

## Riesgo 4. El modelo genera subtours

### Mitigación

Implementar correctamente restricciones MTZ o similares.

## Riesgo 5. Los resultados son difíciles de explicar

### Mitigación

Crear tabla y visual simple.

---

# 12. Estrategia de validación

Debes validar que:

* la ruta visita todas las viviendas,
* ninguna vivienda se repite,
* la ruta vuelve al origen,
* la distancia total coincide con la suma del recorrido,
* el resultado es coherente con la situación problémica inicial.

---

# 13. Evidencias mínimas que el proyecto debe producir

## Para el informe

* descripción del suburbio elegido,
* número de viviendas analizadas,
* explicación del modelo,
* ruta obtenida,
* distancia total,
* justificación de solución.

## Para el video

* presentación del problema,
* explicación del proceso,
* muestra de resultados,
* conclusión.

## Para respaldo técnico

* código organizado,
* dataset procesado,
* matriz de distancias,
* archivo de resultados.

---

# 14. Producto final esperado

El producto final debe consistir en una solución computacional que:

* procese datos reales del dataset,
* modele el problema como TSP,
* genere una ruta optimizada,
* entregue una distancia total,
* y permita sustentar académicamente que sí responde al problema.

---

# 15. Recomendación final de implementación

La forma más sólida y realista de hacer este proyecto es:

## Núcleo técnico

* Python
* pandas
* geopy
* PuLP
* matplotlib

## Núcleo académico

* TSP exacto
* caso pequeño y bien controlado
* resultados claros
* presentación en PowerPoint

## Núcleo de defensa

* explicar problema,
* explicar modelo,
* mostrar resultado,
* justificar por qué sí resuelve la situación problémica.

---

# 16. Resumen ejecutivo del plan

Tu proyecto debe implementarse así:

1. Entender y limpiar el dataset.
2. Escoger un suburbio y un número manejable de viviendas.
3. Calcular la matriz de distancias entre viviendas.
4. Formular el TSP como modelo de optimización.
5. Implementarlo en Python con un solver.
6. Obtener la ruta óptima y la distancia total.
7. Validar que cumple el problema.
8. Preparar resultados para informe y presentación.
9. Exponerlo en PowerPoint y grabarlo en Loom.

---

