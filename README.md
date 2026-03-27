# Proyecto TSP con Perth House Prices

Implementacion base de un proyecto academico para modelar y resolver un problema de ruteo entre viviendas usando el Problema del Agente Viajero (TSP).

## Estructura

```text
data/
  raw/
  processed/
outputs/
src/
  perth_tsp_project/
    __init__.py
    config.py
    distance_matrix.py
    load_data.py
    main.py
    preprocess.py
    results.py
    solver.py
    tsp_model.py
```

## Requisitos

```bash
pip install -r requirements.txt
```

## Dataset esperado

Coloca tu archivo CSV en `data/raw/`. El proyecto intenta detectar columnas comunes para:

- suburbio: `suburb`, `Suburb`, `SUBURB`
- latitud: `latitude`, `Latitude`, `LATITUDE`, `lat`, `Lat`
- longitud: `longitude`, `Longitude`, `LONGITUDE`, `lon`, `lng`, `Long`
- identificador: `address`, `Address`, `id`, `ID`, `house_id`

Si el dataset usa otros nombres, puedes pasarlos por linea de comandos.

## Ejecucion

```bash
python -m src.perth_tsp_project.main ^
  --csv data/raw/perth_house_prices.csv ^
  --suburb "Perth" ^
  --max-houses 8
```

Opcionalmente puedes indicar las columnas manualmente:

```bash
python -m src.perth_tsp_project.main ^
  --csv data/raw/perth_house_prices.csv ^
  --suburb "Perth" ^
  --suburb-column suburb_name ^
  --lat-column latitude ^
  --lon-column longitude ^
  --id-column address
```

## Salidas

El proyecto genera:

- `data/processed/selected_houses.csv`
- `outputs/distance_matrix.csv`
- `outputs/route_result.csv`
- `outputs/summary.txt`
- `outputs/route_plot.png`

## Notas

- Esta version implementa un TSP exacto con restricciones MTZ en `PuLP`.
- Si el dataset es grande, usa `--max-houses` para mantener un caso academico manejable.
- Incluye un CSV pequeno de ejemplo en `data/raw/sample_perth_houses.csv` para validar el flujo.
