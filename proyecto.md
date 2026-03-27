Sí. Para esta entrega final, te conviene tener un **checklist técnico del proyecto** para saber qué deberías construir realmente, aunque el entregable formal sea PDF + video.

Como tu caso quedó en el escenario social con **Perth House Prices** y la solución elegida fue **TSP**, este checklist debe cubrir:

* qué proyecto mínimo deberías tener
* qué arquitectura usar
* qué lenguaje y librerías
* qué módulos construir
* qué entradas y salidas manejar
* qué evidencias mostrar en el informe y en el video

---

# Checklist técnico del proyecto final

## 1. Definición general del proyecto

### Objetivo funcional

* [ ] Tomar un subconjunto de viviendas de un suburbio del dataset.
* [ ] Calcular las distancias entre viviendas usando latitud y longitud.
* [ ] Construir un modelo de optimización basado en TSP.
* [ ] Obtener una ruta óptima o al menos eficiente.
* [ ] Mostrar el orden de visita y la distancia total recorrida.

### Alcance mínimo razonable

* [ ] Trabajar con **un solo suburbio o distrito**.
* [ ] Usar un número controlado de viviendas para que el modelo sea manejable.
* [ ] Resolver el problema con un modelo exacto o heurístico.
* [ ] Generar una salida clara y explicable para el video.

---

# 2. Lenguaje recomendado

## Lenguaje principal

* [ ] **Python**

### Por qué

* [ ] Es el lenguaje más coherente con la guía.
* [ ] Tiene librerías para datos, distancias y optimización.
* [ ] Permite mostrar un flujo claro de modelamiento numérico.

---

# 3. Tipo de proyecto recomendado

## Opción más práctica

* [ ] **Script en Python** o **notebook en Jupyter**

## Recomendación realista

Para esta materia, lo más práctico es:

* [ ] usar un **notebook de Jupyter** si quieres mostrar proceso paso a paso
  o
* [ ] usar un **script modular en Python** si quieres verte más organizado

## Mi recomendación para ti

Por claridad académica:

* [ ] **Notebook para la demostración**
* [ ] **Scripts separados si quieres mejor arquitectura**

---

# 4. Arquitectura recomendada

No necesitas una arquitectura empresarial compleja.
Esto no debe verse como un backend .NET con Clean Architecture.
Aquí conviene una arquitectura **simple, modular y académica**.

## Estructura sugerida

```text
project/
│
├── data/
│   ├── raw/
│   │   └── perth_house_prices.csv
│   └── processed/
│       └── filtered_suburb.csv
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

# 5. Módulos que debería tener el proyecto

## A. Carga de datos

* [ ] Leer el CSV del dataset.
* [ ] Validar que existan columnas necesarias.
* [ ] Mostrar muestra inicial de datos.

## B. Filtrado / preprocesamiento

* [ ] Filtrar por un suburbio específico.
* [ ] Seleccionar solo columnas necesarias.
* [ ] Eliminar nulos o registros incompletos.
* [ ] Limitar el número de viviendas si hace falta.

## C. Cálculo de distancias

* [ ] Tomar latitud y longitud de cada vivienda.
* [ ] Calcular distancia entre cada par de viviendas.
* [ ] Construir matriz cuadrada de costos.
* [ ] Guardar la matriz en archivo si quieres evidencias.

## D. Modelo TSP

* [ ] Definir nodos.
* [ ] Definir variables de decisión.
* [ ] Definir función objetivo.
* [ ] Definir restricciones de visita única.
* [ ] Definir restricción de retorno al origen.
* [ ] Evitar subtours.

## E. Resolución

* [ ] Ejecutar solver.
* [ ] Verificar si encontró solución.
* [ ] Obtener la secuencia de nodos.

## F. Resultados

* [ ] Mostrar ruta final.
* [ ] Mostrar distancia total.
* [ ] Exportar resultados a CSV o TXT.
* [ ] Preparar una visual simple para presentar.

---

# 6. Librerías recomendadas

## Mínimo recomendado

* [ ] `pandas`
* [ ] `numpy`

## Para cálculo de distancias

* [ ] `geopy`
  o
* [ ] implementar fórmula de Haversine manualmente

## Para optimización

* [ ] `PuLP`
  o
* [ ] `Pyomo`

## Para visualización básica

* [ ] `matplotlib`

## Opcional

* [ ] `networkx` para representar grafo
* [ ] `jupyter` si usarás notebook

## Recomendación práctica

Si quieres rapidez y simplicidad:

* [ ] `pandas`
* [ ] `numpy`
* [ ] `geopy`
* [ ] `PuLP`
* [ ] `matplotlib`

---

# 7. Solver recomendado

## Opción simple

* [ ] CBC (si usas PuLP)

## Opción más formal

* [ ] GLPK
* [ ] CBC
* [ ] solver compatible con Pyomo

## Recomendación

* [ ] Usa **PuLP + CBC**, porque suele ser más simple para un proyecto académico corto.

---

# 8. Tipo de modelo a implementar

## Alternativa 1: exacta

* [ ] Modelo TSP exacto con programación lineal entera

### Ventajas

* [ ] Es coherente con lo que escribiste en el documento
* [ ] Se ve fuerte académicamente
* [ ] Responde directamente al problema

### Desventaja

* [ ] Si tomas demasiadas viviendas, puede complicarse

## Alternativa 2: heurística

* [ ] Vecino más cercano

### Ventajas

* [ ] Fácil de implementar
* [ ] Rápido
* [ ] Fácil de explicar

### Desventaja

* [ ] No garantiza óptimo

## Recomendación realista

* [ ] Implementar **TSP exacto con pocas viviendas**
* [ ] Tener **vecino más cercano como respaldo** si el modelo exacto se vuelve pesado

Eso te da solidez y plan B.

---

# 9. Datos de entrada del proyecto

El sistema debería recibir o usar:

* [ ] archivo CSV del dataset
* [ ] nombre del suburbio seleccionado
* [ ] número máximo de viviendas a analizar
* [ ] coordenadas latitud/longitud válidas

## Entrada mínima esperada

* [ ] Dataset original
* [ ] Filtro del suburbio
* [ ] Número de registros seleccionados

---

# 10. Salidas del proyecto

El proyecto debería producir como mínimo:

* [ ] listado de viviendas seleccionadas
* [ ] matriz de distancias
* [ ] ruta obtenida
* [ ] distancia total del recorrido

## Salidas ideales para evidenciar en el video

* [ ] tabla con viviendas
* [ ] tabla o fragmento de la matriz
* [ ] secuencia final de recorrido
* [ ] distancia total
* [ ] visual simple de la ruta o del grafo

---

# 11. Evidencias que deberías poder mostrar

## En el informe

* [ ] descripción del dataset
* [ ] suburbio elegido
* [ ] explicación del modelo
* [ ] resultados obtenidos
* [ ] validación de que se cumple el problema

## En el video

* [ ] diapositiva del problema
* [ ] diapositiva del proceso
* [ ] diapositiva del modelo
* [ ] diapositiva de los resultados
* [ ] diapositiva de conclusión

## Si además tienes código

* [ ] captura del notebook o script
* [ ] captura de la salida
* [ ] captura de la ruta obtenida

---

# 12. Checklist de calidad del código

## Organización

* [ ] Código dividido por responsabilidades
* [ ] Nombres claros
* [ ] Comentarios mínimos pero útiles
* [ ] No meter todo en un solo archivo enorme

## Datos

* [ ] Validar columnas obligatorias
* [ ] Manejar valores nulos
* [ ] Evitar coordenadas inválidas

## Modelo

* [ ] Verificar que no se visite dos veces la misma vivienda
* [ ] Verificar que se regrese al origen
* [ ] Verificar que no existan subtours

## Resultados

* [ ] Ruta legible
* [ ] Distancia total calculada
* [ ] Exportación de resultados

---

# 13. Qué sería suficiente como “producto final”

Para que el proyecto sea defendible, bastaría con esto:

* [ ] dataset cargado
* [ ] un suburbio filtrado
* [ ] entre 5 y 12 viviendas seleccionadas
* [ ] matriz de distancias construida
* [ ] modelo TSP ejecutado
* [ ] ruta final obtenida
* [ ] distancia total mostrada
* [ ] una forma clara de presentarlo en PowerPoint

Eso ya sería totalmente válido para la materia.

---

# 14. Qué sería un plus

* [ ] comparar ruta optimizada vs ruta aleatoria
* [ ] incluir gráfica simple del recorrido
* [ ] exportar resultados a CSV
* [ ] mostrar una pequeña tabla comparativa
* [ ] implementar también un heurístico y comparar

Eso te subiría mucho el nivel del proyecto.

---

# 15. Qué no necesitas complicar

No necesitas obligatoriamente:

* [ ] una app web completa
* [ ] arquitectura hexagonal
* [ ] base de datos
* [ ] frontend
* [ ] autenticación
* [ ] APIs
* [ ] microservicios

Para esta materia eso sería exceso.

---

# 16. Recomendación final de stack

## Stack ideal para tu caso

* [ ] **Python**
* [ ] **Jupyter Notebook** o scripts modulares
* [ ] **pandas**
* [ ] **numpy**
* [ ] **geopy**
* [ ] **PuLP**
* [ ] **matplotlib**

## Estrategia ideal

* [ ] Resolver un caso pequeño pero correcto
* [ ] Mostrar proceso claro
* [ ] Presentar resultados entendibles
* [ ] Enfocarte más en el modelo que en una app compleja

---

# 17. Checklist ejecutivo final

## Proyecto

* [ ] Caso: optimización de recorrido de viviendas
* [ ] Dataset: Perth House Prices
* [ ] Suburbio seleccionado
* [ ] Número de viviendas definido

## Tecnología

* [ ] Python
* [ ] pandas
* [ ] geopy o Haversine
* [ ] PuLP o Pyomo
* [ ] matplotlib opcional

## Arquitectura

* [ ] carga de datos
* [ ] filtrado
* [ ] matriz de distancias
* [ ] modelo TSP
* [ ] solver
* [ ] resultados

## Producto final

* [ ] ruta óptima o eficiente
* [ ] distancia total
* [ ] evidencia visual
* [ ] presentación en PowerPoint
* [ ] video Loom

---
