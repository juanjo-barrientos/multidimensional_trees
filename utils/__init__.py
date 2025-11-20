"""
Módulo de utilidades para visualización y métricas
"""

from .data_generator import (
    generate_uniform_points,
    generate_clustered_points,
    generate_linear_points,
    generate_city_like_points,
    load_sample_data
)

from .visualizer import (
    plot_structure,
    create_folium_map,
    create_folium_map_with_results,
    plot_comparison_metrics
)

from .metrics import (
    get_structure_metrics,
    compare_structures,
    format_metrics_table,
    calculate_efficiency_score
)

__all__ = [
    'generate_uniform_points',
    'generate_clustered_points', 
    'generate_linear_points',
    'generate_city_like_points',
    'load_sample_data',
    'plot_structure',
    'create_folium_map',
    'create_folium_map_with_results',
    'plot_comparison_metrics',
    'get_structure_metrics',
    'compare_structures',
    'format_metrics_table',
    'calculate_efficiency_score'
]