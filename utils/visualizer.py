import matplotlib.pyplot as plt
import matplotlib.patches as patches
import folium
from folium import plugins
import numpy as np

def plot_structure(structure, structure_name, points, query_result=None, query_bounds=None):
    """Visualiza una estructura espacial con matplotlib"""
    fig, ax = plt.subplots(figsize=(10, 10))
    
    # Dibujar puntos
    if points:
        x_coords = [p[0] for p in points]
        y_coords = [p[1] for p in points]
        ax.scatter(x_coords, y_coords, c='blue', s=30, alpha=0.6, label='Puntos')
    
    # Dibujar divisiones según la estructura
    if structure_name == 'KD-Tree':
        divisions = structure.get_divisions()
        for div in divisions:
            if div['type'] == 'vertical':
                ax.axvline(x=div['value'], color='red', linestyle='--', alpha=0.3, linewidth=1)
            else:
                ax.axhline(y=div['value'], color='red', linestyle='--', alpha=0.3, linewidth=1)
    
    elif structure_name == 'Quadtree':
        divisions = structure.get_divisions()
        for div in divisions:
            rect = patches.Rectangle(
                (div['x_min'], div['y_min']),
                div['x_max'] - div['x_min'],
                div['y_max'] - div['y_min'],
                linewidth=1, edgecolor='red', facecolor='none', alpha=0.5
            )
            ax.add_patch(rect)
    
    elif structure_name == 'Grid File':
        divisions = structure.get_divisions()
        for div in divisions:
            if div['type'] == 'vertical':
                ax.axvline(x=div['value'], color='green', linestyle='-', alpha=0.3, linewidth=1)
            else:
                ax.axhline(y=div['value'], color='green', linestyle='-', alpha=0.3, linewidth=1)
    
    elif structure_name == 'R-Tree':
        rectangles = structure.get_rectangles()
        colors = ['red', 'orange', 'yellow']
        for rect_info in rectangles:
            level = rect_info['level']
            color = colors[min(level, len(colors) - 1)]
            rect = patches.Rectangle(
                (rect_info['x_min'], rect_info['y_min']),
                rect_info['x_max'] - rect_info['x_min'],
                rect_info['y_max'] - rect_info['y_min'],
                linewidth=2, edgecolor=color, facecolor='none', alpha=0.5
            )
            ax.add_patch(rect)
    
    # Dibujar rango de consulta si existe
    if query_bounds:
        min_b, max_b = query_bounds
        rect = patches.Rectangle(
            (min_b[0], min_b[1]),
            max_b[0] - min_b[0],
            max_b[1] - min_b[1],
            linewidth=2, edgecolor='purple', facecolor='purple', 
            alpha=0.2, label='Rango de consulta'
        )
        ax.add_patch(rect)
    
    # Resaltar resultados de consulta
    if query_result and len(query_result) > 0:
        x_coords = [p[0] for p in query_result]
        y_coords = [p[1] for p in query_result]
        ax.scatter(x_coords, y_coords, c='lime', s=100, marker='*', 
                  edgecolors='black', linewidth=1, label='Resultados', zorder=5)
    
    # Resaltar nodos visitados
    if hasattr(structure, 'visited_nodes') and structure.visited_nodes:
        x_coords = [p[0] for p in structure.visited_nodes]
        y_coords = [p[1] for p in structure.visited_nodes]
        ax.scatter(x_coords, y_coords, c='orange', s=50, alpha=0.5, 
                  label='Nodos visitados', zorder=3)
    
    ax.set_xlabel('X (Longitud)')
    ax.set_ylabel('Y (Latitud)')
    ax.set_title(f'{structure_name} - Visualización')
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_aspect('equal', adjustable='box')
    
    return fig

def create_folium_map(points, center=None, zoom=6):
    """Crea un mapa interactivo con Folium"""
    if center is None:
        if points:
            center = [np.mean([p[1] for p in points]), np.mean([p[0] for p in points])]
        else:
            center = [4.5709, -74.2973]  # Colombia
    
    m = folium.Map(location=center, zoom_start=zoom, tiles='OpenStreetMap')
    
    # Añadir puntos al mapa
    for point in points:
        folium.CircleMarker(
            location=[point[1], point[0]],
            radius=5,
            color='blue',
            fill=True,
            fillColor='blue',
            fillOpacity=0.6,
            popup=f'Coord: ({point[0]:.4f}, {point[1]:.4f})'
        ).add_to(m)
    
    return m

def create_folium_map_with_results(points, query_results, query_bounds=None, center=None, zoom=6):
    """Crea un mapa con resultados de consulta resaltados"""
    if center is None:
        if points:
            center = [np.mean([p[1] for p in points]), np.mean([p[0] for p in points])]
        else:
            center = [4.5709, -74.2973]
    
    m = folium.Map(location=center, zoom_start=zoom, tiles='OpenStreetMap')
    
    # Puntos normales
    for point in points:
        is_result = any(abs(point[0] - r[0]) < 0.0001 and abs(point[1] - r[1]) < 0.0001 
                       for r in query_results)
        
        if is_result:
            folium.CircleMarker(
                location=[point[1], point[0]],
                radius=8,
                color='green',
                fill=True,
                fillColor='lime',
                fillOpacity=0.8,
                popup=f'RESULTADO: ({point[0]:.4f}, {point[1]:.4f})'
            ).add_to(m)
        else:
            folium.CircleMarker(
                location=[point[1], point[0]],
                radius=4,
                color='blue',
                fill=True,
                fillColor='blue',
                fillOpacity=0.4,
                popup=f'({point[0]:.4f}, {point[1]:.4f})'
            ).add_to(m)
    
    # Dibujar rectángulo de consulta si existe
    if query_bounds:
        min_b, max_b = query_bounds
        folium.Rectangle(
            bounds=[[min_b[1], min_b[0]], [max_b[1], max_b[0]]],
            color='purple',
            fill=True,
            fillColor='purple',
            fillOpacity=0.2,
            weight=2
        ).add_to(m)
    
    return m

def plot_comparison_metrics(metrics_dict):
    """Crea gráficos de comparación de métricas"""
    structures = list(metrics_dict.keys())
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Comparación de Métricas entre Estructuras', fontsize=16, fontweight='bold')
    
    # Tiempo de construcción
    build_times = [metrics_dict[s]['build_time'] * 1000 for s in structures]
    axes[0, 0].bar(structures, build_times, color='skyblue')
    axes[0, 0].set_ylabel('Tiempo (ms)')
    axes[0, 0].set_title('Tiempo de Construcción')
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Tiempo de consulta
    query_times = [metrics_dict[s]['query_time'] * 1000 for s in structures]
    axes[0, 1].bar(structures, query_times, color='lightcoral')
    axes[0, 1].set_ylabel('Tiempo (ms)')
    axes[0, 1].set_title('Tiempo de Consulta')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Comparaciones realizadas
    comparisons = [metrics_dict[s]['comparisons'] for s in structures]
    axes[1, 0].bar(structures, comparisons, color='lightgreen')
    axes[1, 0].set_ylabel('Número')
    axes[1, 0].set_title('Comparaciones Realizadas')
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # Resultados encontrados
    results = [metrics_dict[s]['results_count'] for s in structures]
    axes[1, 1].bar(structures, results, color='plum')
    axes[1, 1].set_ylabel('Cantidad')
    axes[1, 1].set_title('Resultados Encontrados')
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    return fig