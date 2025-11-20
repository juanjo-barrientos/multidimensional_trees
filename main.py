import streamlit as st
import numpy as np
import pandas as pd
import sys
import os

# Añadir el directorio actual al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from structures.kdtree import KDTree
from structures.quadtree import Quadtree
from structures.gridfile import GridFile
from structures.rtree import RTree
from utils.data_generator import (generate_uniform_points, generate_clustered_points,
                                  generate_linear_points, generate_city_like_points,
                                  load_sample_data)
from utils.visualizer import (plot_structure, create_folium_map_with_results, 
                               plot_comparison_metrics)
from utils.metrics import get_structure_metrics, compare_structures, format_metrics_table
from streamlit_folium import folium_static

# Configuración de la página
st.set_page_config(
    page_title="GeoIndex Explorer",
    page_icon="🗺️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("🗺️ GeoIndex Explorer")
st.markdown("### Comparativa Visual e Interactiva de Índices Espaciales Multidimensionales")

# Inicializar estado de sesión
if 'structures' not in st.session_state:
    st.session_state.structures = {}
if 'points' not in st.session_state:
    st.session_state.points = []
if 'bounds' not in st.session_state:
    st.session_state.bounds = (-76, -73, 3, 7)  # Bounds de Colombia aproximados
if 'metrics' not in st.session_state:
    st.session_state.metrics = {}

# Sidebar - Configuración
st.sidebar.header("⚙️ Configuración")

# Sección 1: Generación de Datos
st.sidebar.subheader("1. Datos")
data_source = st.sidebar.radio(
    "Fuente de datos:",
    ["Generar Sintéticos", "Datos de Ejemplo (Ciudades)", "Cargar CSV"]
)

if data_source == "Generar Sintéticos":
    n_points = st.sidebar.slider("Número de puntos:", 10, 500, 100)
    distribution = st.sidebar.selectbox(
        "Distribución:",
        ["Uniforme", "Clusters", "Lineal", "Ciudad"]
    )
    
    if st.sidebar.button("Generar Datos"):
        if distribution == "Uniforme":
            st.session_state.points = generate_uniform_points(n_points, st.session_state.bounds)
        elif distribution == "Clusters":
            st.session_state.points = generate_clustered_points(n_points, st.session_state.bounds)
        elif distribution == "Lineal":
            st.session_state.points = generate_linear_points(n_points, st.session_state.bounds)
        else:
            st.session_state.points = generate_city_like_points(n_points, st.session_state.bounds)
        
        st.session_state.structures = {}
        st.session_state.metrics = {}
        st.sidebar.success(f"✅ {n_points} puntos generados")

elif data_source == "Datos de Ejemplo (Ciudades)":
    if st.sidebar.button("Cargar Datos de Ciudades"):
        points, df = load_sample_data()
        st.session_state.points = points
        
        # Calcular bounds basados en los datos
        lons = [p[0] for p in points]
        lats = [p[1] for p in points]
        st.session_state.bounds = (min(lons) - 1, max(lons) + 1, min(lats) - 1, max(lats) + 1)
        
        st.session_state.structures = {}
        st.session_state.metrics = {}
        st.sidebar.success(f"✅ {len(points)} ciudades cargadas")

else:  # Cargar CSV
    uploaded_file = st.sidebar.file_uploader("Cargar archivo CSV", type=['csv'])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.sidebar.write("Columnas disponibles:", df.columns.tolist())
        
        col_lon = st.sidebar.selectbox("Columna Longitud:", df.columns)
        col_lat = st.sidebar.selectbox("Columna Latitud:", df.columns)
        
        if st.sidebar.button("Cargar Datos del CSV"):
            st.session_state.points = list(zip(df[col_lon].values, df[col_lat].values))
            
            lons = df[col_lon].values
            lats = df[col_lat].values
            st.session_state.bounds = (min(lons) - 1, max(lons) + 1, min(lats) - 1, max(lats) + 1)
            
            st.session_state.structures = {}
            st.session_state.metrics = {}
            st.sidebar.success(f"✅ {len(st.session_state.points)} puntos cargados")

# Sección 2: Construcción de Estructuras
st.sidebar.subheader("2. Estructuras")

structures_to_build = st.sidebar.multiselect(
    "Seleccionar estructuras:",
    ["KD-Tree", "Quadtree", "Grid File", "R-Tree"],
    default=["KD-Tree", "Quadtree"]
)

# Parámetros específicos
if "Grid File" in structures_to_build:
    grid_size = st.sidebar.slider("Tamaño de Grid:", 5, 20, 10)
else:
    grid_size = 10

if "Quadtree" in structures_to_build or "R-Tree" in structures_to_build:
    capacity = st.sidebar.slider("Capacidad de nodos:", 2, 8, 4)
else:
    capacity = 4

if st.sidebar.button("Construir Estructuras"):
    if not st.session_state.points:
        st.sidebar.error("⚠️ Primero genere o cargue datos")
    else:
        with st.spinner("Construyendo estructuras..."):
            st.session_state.structures = {}
            
            if "KD-Tree" in structures_to_build:
                kdtree = KDTree()
                kdtree.build(st.session_state.points)
                st.session_state.structures['KD-Tree'] = kdtree
            
            if "Quadtree" in structures_to_build:
                quadtree = Quadtree(st.session_state.bounds, capacity)
                quadtree.build(st.session_state.points)
                st.session_state.structures['Quadtree'] = quadtree
            
            if "Grid File" in structures_to_build:
                gridfile = GridFile(st.session_state.bounds, grid_size)
                gridfile.build(st.session_state.points)
                st.session_state.structures['Grid File'] = gridfile
            
            if "R-Tree" in structures_to_build:
                rtree = RTree(capacity)
                rtree.build(st.session_state.points)
                st.session_state.structures['R-Tree'] = rtree
            
            st.sidebar.success(f"✅ {len(st.session_state.structures)} estructuras construidas")

# Sección 3: Consultas
st.sidebar.subheader("3. Consultas")

query_type = st.sidebar.selectbox(
    "Tipo de consulta:",
    ["Consulta por Rango", "Vecino Más Cercano", "Consulta de Punto"]
)

# Contenido principal
if not st.session_state.points:
    st.info("👈 Comience generando o cargando datos desde el panel lateral")
else:
    # Tabs principales
    tab1, tab2, tab3 = st.tabs(["📊 Visualización", "📈 Métricas", "🔍 Consultas"])
    
    with tab1:
        st.header("Visualización de Estructuras")
        
        if not st.session_state.structures:
            st.info("Construya al menos una estructura para visualizar")
        else:
            # Mostrar cada estructura
            cols = st.columns(2)
            for idx, (name, structure) in enumerate(st.session_state.structures.items()):
                with cols[idx % 2]:
                    st.subheader(name)
                    fig = plot_structure(structure, name, st.session_state.points)
                    st.pyplot(fig)
                    
                    # Información de la estructura
                    with st.expander("ℹ️ Información"):
                        st.write(f"**Puntos almacenados:** {len(structure.get_all_points())}")
                        st.write(f"**Tiempo de construcción:** {structure.build_time*1000:.2f} ms")
    
    with tab2:
        st.header("Comparación de Métricas")
        
        if st.session_state.metrics:
            # Mostrar comparación
            comparison = compare_structures(st.session_state.metrics)
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("🏗️ Construcción más rápida", comparison['fastest_build'])
            with col2:
                st.metric("⚡ Consulta más rápida", comparison['fastest_query'])
            with col3:
                st.metric("🎯 Menos comparaciones", comparison['least_comparisons'])
            with col4:
                st.metric("💾 Menor memoria", comparison['most_efficient_memory'])
            
            # Tabla de métricas
            st.subheader("Tabla de Métricas")
            metrics_df = pd.DataFrame(st.session_state.metrics).T
            st.dataframe(metrics_df, use_container_width=True)
            
            # Gráficos de comparación
            st.subheader("Gráficos Comparativos")
            fig = plot_comparison_metrics(st.session_state.metrics)
            st.pyplot(fig)
        else:
            st.info("Ejecute una consulta para ver las métricas comparativas")
    
    with tab3:
        st.header("Ejecutar Consultas")
        
        if not st.session_state.structures:
            st.warning("⚠️ Primero construya al menos una estructura")
        else:
            # Configurar parámetros de consulta según el tipo
            if query_type == "Consulta por Rango":
                st.subheader("Definir Rango de Búsqueda")
                
                col1, col2 = st.columns(2)
                with col1:
                    x_min = st.number_input("X mínimo:", value=st.session_state.bounds[0])
                    y_min = st.number_input("Y mínimo:", value=st.session_state.bounds[2])
                with col2:
                    x_max = st.number_input("X máximo:", value=(st.session_state.bounds[0] + st.session_state.bounds[1])/2)
                    y_max = st.number_input("Y máximo:", value=(st.session_state.bounds[2] + st.session_state.bounds[3])/2)
                
                if st.button("🔍 Ejecutar Consulta por Rango", type="primary"):
                    min_bounds = (x_min, y_min)
                    max_bounds = (x_max, y_max)
                    
                    st.session_state.metrics = {}
                    results_by_structure = {}
                    
                    for name, structure in st.session_state.structures.items():
                        results, query_time = structure.range_query(min_bounds, max_bounds)
                        results_by_structure[name] = results
                        st.session_state.metrics[name] = get_structure_metrics(structure, query_time, results)
                    
                    # Mostrar resultados
                    st.success(f"✅ Consulta completada")
                    
                    # Visualización en mapa
                    st.subheader("Resultados en Mapa")
                    for name, results in results_by_structure.items():
                        with st.expander(f"🗺️ {name} - {len(results)} resultados"):
                            map_obj = create_folium_map_with_results(
                                st.session_state.points,
                                results,
                                (min_bounds, max_bounds)
                            )
                            folium_static(map_obj, width=700, height=500)
            
            elif query_type == "Vecino Más Cercano":
                st.subheader("Punto de Consulta")
                
                col1, col2 = st.columns(2)
                with col1:
                    query_x = st.number_input("Coordenada X:", 
                                             value=(st.session_state.bounds[0] + st.session_state.bounds[1])/2)
                with col2:
                    query_y = st.number_input("Coordenada Y:", 
                                             value=(st.session_state.bounds[2] + st.session_state.bounds[3])/2)
                
                if st.button("🔍 Buscar Vecino Más Cercano", type="primary"):
                    query_point = (query_x, query_y)
                    
                    st.session_state.metrics = {}
                    results_by_structure = {}
                    
                    for name, structure in st.session_state.structures.items():
                        nearest, query_time = structure.nearest_neighbor(query_point)
                        results_by_structure[name] = [nearest] if nearest else []
                        st.session_state.metrics[name] = get_structure_metrics(structure, query_time, results_by_structure[name])
                    
                    st.success(f"✅ Consulta completada")
                    
                    # Mostrar resultados
                    for name, results in results_by_structure.items():
                        if results and results[0]:
                            dist = np.sqrt((results[0][0] - query_x)**2 + (results[0][1] - query_y)**2)
                            st.write(f"**{name}:** Punto más cercano en ({results[0][0]:.4f}, {results[0][1]:.4f}) - Distancia: {dist:.4f}")
                    
                    # Visualización
                    st.subheader("Visualización")
                    for name, results in results_by_structure.items():
                        with st.expander(f"🗺️ {name}"):
                            map_obj = create_folium_map_with_results(
                                st.session_state.points,
                                results,
                                None
                            )
                            folium_static(map_obj, width=700, height=500)
            
            else:  # Consulta de Punto
                st.subheader("Punto a Buscar")
                
                # Seleccionar un punto existente
                if st.session_state.points:
                    point_options = [f"Punto {i}: ({p[0]:.4f}, {p[1]:.4f})" 
                                   for i, p in enumerate(st.session_state.points[:20])]
                    selected = st.selectbox("Seleccionar punto:", point_options)
                    idx = int(selected.split()[1].rstrip(':'))
                    query_point = st.session_state.points[idx]
                    
                    st.write(f"Buscando punto: ({query_point[0]:.4f}, {query_point[1]:.4f})")
                    
                    if st.button("🔍 Buscar Punto", type="primary"):
                        st.session_state.metrics = {}
                        results_by_structure = {}
                        
                        for name, structure in st.session_state.structures.items():
                            result, query_time = structure.point_query(query_point)
                            results_by_structure[name] = [result] if result else []
                            st.session_state.metrics[name] = get_structure_metrics(structure, query_time, results_by_structure[name])
                        
                        st.success(f"✅ Consulta completada")
                        
                        for name, results in results_by_structure.items():
                            if results and results[0]:
                                st.write(f"**{name}:** ✅ Punto encontrado")
                            else:
                                st.write(f"**{name}:** ❌ Punto no encontrado")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### 📚 Sobre el Proyecto")
st.sidebar.info(
    """
    **GeoIndex Explorer** es una herramienta educativa para comparar 
    estructuras de índices espaciales multidimensionales.
    
    Estructuras implementadas:
    - KD-Tree
    - Quadtree  
    - Grid File
    - R-Tree
    """
)