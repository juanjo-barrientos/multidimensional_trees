# 🗺️ GeoIndex Explorer

## Comparativa Visual e Interactiva de Índices Espaciales Multidimensionales

Proyecto de software educativo para explorar y comparar el rendimiento de cuatro estructuras de índice espacial bajo diferentes patrones de datos geográficos y tipos de consulta.

---

## 📋 Características

### Estructuras Implementadas
- **KD-Tree**: Árbol de partición del espacio k-dimensional
- **Quadtree**: Árbol cuaternario para indexación espacial 2D
- **Grid File**: Sistema de grilla uniforme para acceso espacial
- **R-Tree**: Árbol de rectángulos envolventes mínimos

### Funcionalidades
- ✅ Generación de datos con múltiples distribuciones (uniforme, clusters, lineal, ciudad)
- ✅ Visualización interactiva con mapas base de OpenStreetMap
- ✅ Tres tipos de consultas espaciales:
  - Consulta por rango (Range Query)
  - Vecino más cercano (Nearest Neighbor)
  - Consulta de punto exacto (Point Query)
- ✅ Comparación visual y métrica entre estructuras
- ✅ Carga de datos personalizados vía CSV
- ✅ Datos de ejemplo incluidos (ciudades de Colombia)

---

## 🚀 Instalación

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
```bash
cd geoindex_explorer
```

2. **Crear entorno virtual (recomendado)**
```bash
python -m venv venv

# En Windows:
venv\Scripts\activate

# En Linux/Mac:
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

---

## 🎮 Uso

### Ejecutar la aplicación
```bash
streamlit run main.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

### Flujo de Trabajo

1. **Generar o Cargar Datos**
   - Desde el panel lateral, selecciona una fuente de datos
   - Genera datos sintéticos con diferentes distribuciones
   - O carga los datos de ejemplo de ciudades colombianas
   - O sube tu propio archivo CSV

2. **Construir Estructuras**
   - Selecciona las estructuras que deseas comparar
   - Ajusta los parámetros (tamaño de grid, capacidad de nodos)
   - Haz clic en "Construir Estructuras"

3. **Ejecutar Consultas**
   - Elige el tipo de consulta:
     - **Consulta por Rango**: Define un rectángulo de búsqueda
     - **Vecino Más Cercano**: Busca el punto más cercano a una coordenada
     - **Consulta de Punto**: Busca un punto exacto
   - Visualiza los resultados en el mapa interactivo

4. **Analizar Métricas**
   - Compara tiempos de construcción y consulta
   - Revisa el número de comparaciones realizadas
   - Analiza el uso de memoria
   - Visualiza gráficos comparativos

---

## 📁 Estructura del Proyecto

```
geoindex_explorer/
│
├── main.py                 # Aplicación principal Streamlit
├── requirements.txt        # Dependencias del proyecto
├── README.md              # Este archivo
│
├── structures/            # Implementaciones de estructuras
│   ├── __init__.py
│   ├── kdtree.py         # KD-Tree
│   ├── quadtree.py       # Quadtree
│   ├── gridfile.py       # Grid File
│   └── rtree.py          # R-Tree
│
├── utils/                 # Utilidades
│   ├── __init__.py
│   ├── data_generator.py # Generación de datos
│   ├── visualizer.py     # Visualización
│   └── metrics.py        # Cálculo de métricas
│
└── data/                  # Datos de ejemplo
    └── sample_data.csv   # (Se genera automáticamente)
```

---

## 🔧 Configuración Avanzada

### Personalizar Parámetros

#### KD-Tree
- Sin parámetros ajustables por el usuario
- Construido automáticamente con división por mediana

#### Quadtree
- **Capacidad**: Número máximo de puntos por nodo hoja (2-8)
- Por defecto: 4

#### Grid File
- **Tamaño de Grid**: Número de divisiones en cada dimensión (5-20)
- Por defecto: 10

#### R-Tree
- **Capacidad**: Número máximo de entradas por nodo (2-8)
- Por defecto: 4

### Cargar Datos Personalizados

Tu archivo CSV debe tener al menos dos columnas numéricas para las coordenadas:
- Una columna para longitud (X)
- Una columna para latitud (Y)

Ejemplo:
```csv
name,lon,lat
Bogotá,-74.0721,4.7110
Medellín,-75.5812,6.2442
```

---

## 📊 Métricas de Comparación

El sistema compara las estructuras usando:

1. **Tiempo de Construcción**: Tiempo para indexar todos los puntos
2. **Tiempo de Consulta**: Tiempo para ejecutar la búsqueda
3. **Comparaciones**: Número de comparaciones/accesos realizados
4. **Resultados**: Cantidad de puntos encontrados
5. **Uso de Memoria**: Estimación del espacio ocupado (KB)

---

## 🎓 Uso Educativo

Este proyecto es ideal para:
- Estudiantes de estructuras de datos
- Cursos de bases de datos espaciales
- Análisis de algoritmos de indexación
- Comparación práctica de rendimiento

### Experimentos Sugeridos

1. **Efecto de la Distribución**
   - Genera datos con distribución uniforme vs. clusters
   - Observa qué estructura funciona mejor en cada caso

2. **Impacto del Tamaño**
   - Prueba con 50, 100, 200 y 500 puntos
   - Compara cómo escalan las estructuras

3. **Tipo de Consulta**
   - Ejecuta los tres tipos de consulta
   - Identifica las fortalezas de cada estructura

4. **Parámetros de Configuración**
   - Varía el tamaño del grid y la capacidad
   - Encuentra la configuración óptima

---

## 🐛 Solución de Problemas

### Error: "No module named 'streamlit'"
```bash
pip install -r requirements.txt
```

### La aplicación no se abre en el navegador
Abre manualmente: http://localhost:8501

### Errores con folium_static
```bash
pip install --upgrade streamlit-folium
```

### Problemas con visualización
Prueba limpiar el caché de Streamlit:
```bash
streamlit cache clear
```

---

## 📝 Requisitos del Proyecto

Este proyecto cumple con los siguientes requisitos:

✅ Implementación de 4 estructuras espaciales  
✅ Módulo de visualización interactiva con mapas  
✅ Módulo de consultas (rango, vecino más cercano, punto)  
✅ Panel de comparación de métricas con gráficos  
✅ Generación y carga de datos espaciales  
✅ Visualización del recorrido y nodos visitados  
✅ Interfaz funcional lista para usar  

---

## 🤝 Contribuciones

Este es un proyecto educativo. Sugerencias para mejoras:
- Implementar más tipos de consultas (intersección de polígonos)
- Añadir visualización 3D
- Soporte para datos en tiempo real
- Exportación de resultados

---

## 📄 Licencia

Proyecto educativo para uso académico.

---

## 👨‍💻 Autor

Proyecto Final - Estructura de Datos  
GeoIndex Explorer v1.0

---

## 📚 Referencias

- **KD-Tree**: Bentley, J. L. (1975). "Multidimensional binary search trees"
- **Quadtree**: Finkel, R. A., & Bentley, J. L. (1974). "Quad trees"
- **Grid File**: Nievergelt, J., et al. (1984). "The Grid File"
- **R-Tree**: Guttman, A. (1984). "R-trees: A dynamic index structure"

---

**¡Disfruta explorando los índices espaciales! 🚀**