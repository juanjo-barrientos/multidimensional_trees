import sys
import numpy as np

def calculate_memory_usage(structure):
    """Calcula el uso de memoria aproximado de una estructura"""
    return sys.getsizeof(structure) / 1024  # KB

def get_structure_metrics(structure, query_time, results):
    """Obtiene métricas de una estructura después de una consulta"""
    metrics = {
        'build_time': getattr(structure, 'build_time', 0),
        'query_time': query_time,
        'comparisons': getattr(structure, 'comparisons', 0),
        'results_count': len(results),
        'memory_kb': calculate_memory_usage(structure)
    }
    
    # Métricas específicas por estructura
    if hasattr(structure, 'visited_nodes'):
        metrics['visited_nodes_count'] = len(structure.visited_nodes)
    
    if hasattr(structure, 'visited_cells'):
        metrics['visited_cells_count'] = len(structure.visited_cells)
    
    return metrics

def compare_structures(metrics_dict):
    """Compara las métricas de múltiples estructuras"""
    comparison = {
        'fastest_build': None,
        'fastest_query': None,
        'least_comparisons': None,
        'most_efficient_memory': None
    }
    
    if not metrics_dict:
        return comparison
    
    # Encontrar la más rápida en construcción
    min_build = min(metrics_dict.items(), key=lambda x: x[1]['build_time'])
    comparison['fastest_build'] = min_build[0]
    
    # Encontrar la más rápida en consulta
    min_query = min(metrics_dict.items(), key=lambda x: x[1]['query_time'])
    comparison['fastest_query'] = min_query[0]
    
    # Encontrar la con menos comparaciones
    min_comp = min(metrics_dict.items(), key=lambda x: x[1]['comparisons'])
    comparison['least_comparisons'] = min_comp[0]
    
    # Encontrar la más eficiente en memoria
    min_mem = min(metrics_dict.items(), key=lambda x: x[1]['memory_kb'])
    comparison['most_efficient_memory'] = min_mem[0]
    
    return comparison

def format_metrics_table(metrics_dict):
    """Formatea las métricas en una tabla legible"""
    if not metrics_dict:
        return "No hay métricas disponibles"
    
    structures = list(metrics_dict.keys())
    
    table = "| Métrica | " + " | ".join(structures) + " |\n"
    table += "|---------|" + "|".join(["----------" for _ in structures]) + "|\n"
    
    # Tiempo de construcción
    table += "| Tiempo Construcción (ms) | "
    table += " | ".join([f"{metrics_dict[s]['build_time']*1000:.3f}" for s in structures])
    table += " |\n"
    
    # Tiempo de consulta
    table += "| Tiempo Consulta (ms) | "
    table += " | ".join([f"{metrics_dict[s]['query_time']*1000:.3f}" for s in structures])
    table += " |\n"
    
    # Comparaciones
    table += "| Comparaciones | "
    table += " | ".join([f"{metrics_dict[s]['comparisons']}" for s in structures])
    table += " |\n"
    
    # Resultados
    table += "| Resultados | "
    table += " | ".join([f"{metrics_dict[s]['results_count']}" for s in structures])
    table += " |\n"
    
    # Memoria
    table += "| Memoria (KB) | "
    table += " | ".join([f"{metrics_dict[s]['memory_kb']:.2f}" for s in structures])
    table += " |\n"
    
    return table

def calculate_efficiency_score(metrics):
    """Calcula un score de eficiencia basado en múltiples métricas"""
    # Normalizar y ponderar métricas (menor es mejor)
    score = 0
    
    # Tiempo de consulta (40%)
    score += metrics['query_time'] * 0.4
    
    # Comparaciones (30%)
    score += metrics['comparisons'] * 0.3
    
    # Memoria (20%)
    score += metrics['memory_kb'] * 0.2
    
    # Tiempo de construcción (10%)
    score += metrics['build_time'] * 0.1
    
    return score