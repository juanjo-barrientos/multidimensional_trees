import numpy as np
import pandas as pd

def generate_uniform_points(n, bounds):
    """Genera puntos distribuidos uniformemente"""
    x_min, x_max, y_min, y_max = bounds
    x = np.random.uniform(x_min, x_max, n)
    y = np.random.uniform(y_min, y_max, n)
    return list(zip(x, y))

def generate_clustered_points(n, bounds, n_clusters=5):
    """Genera puntos en clusters"""
    x_min, x_max, y_min, y_max = bounds
    points = []
    
    # Generar centros de clusters
    cluster_centers = [
        (np.random.uniform(x_min, x_max), np.random.uniform(y_min, y_max))
        for _ in range(n_clusters)
    ]
    
    points_per_cluster = n // n_clusters
    cluster_radius = min(x_max - x_min, y_max - y_min) / (n_clusters * 2)
    
    for center in cluster_centers:
        for _ in range(points_per_cluster):
            angle = np.random.uniform(0, 2 * np.pi)
            radius = np.random.uniform(0, cluster_radius)
            x = center[0] + radius * np.cos(angle)
            y = center[1] + radius * np.sin(angle)
            
            # Asegurar que esté dentro de los límites
            x = np.clip(x, x_min, x_max)
            y = np.clip(y, y_min, y_max)
            
            points.append((x, y))
    
    return points

def generate_linear_points(n, bounds):
    """Genera puntos en patrones lineales"""
    x_min, x_max, y_min, y_max = bounds
    points = []
    
    n_lines = 3
    points_per_line = n // n_lines
    
    for i in range(n_lines):
        # Línea con pendiente aleatoria
        start_x = np.random.uniform(x_min, x_max)
        start_y = np.random.uniform(y_min, y_max)
        end_x = np.random.uniform(x_min, x_max)
        end_y = np.random.uniform(y_min, y_max)
        
        for j in range(points_per_line):
            t = j / points_per_line
            x = start_x + t * (end_x - start_x)
            y = start_y + t * (end_y - start_y)
            
            # Añadir ruido
            x += np.random.normal(0, (x_max - x_min) * 0.02)
            y += np.random.normal(0, (y_max - y_min) * 0.02)
            
            x = np.clip(x, x_min, x_max)
            y = np.clip(y, y_min, y_max)
            
            points.append((x, y))
    
    return points

def generate_city_like_points(n, bounds):
    """Genera puntos simulando puntos de interés en una ciudad"""
    x_min, x_max, y_min, y_max = bounds
    points = []
    
    # Zonas de alta densidad (centros urbanos)
    high_density_zones = [
        ((x_min + x_max) / 2, (y_min + y_max) / 2, 0.4),  # Centro
        (x_min + (x_max - x_min) * 0.3, y_min + (y_max - y_min) * 0.3, 0.3),
        (x_min + (x_max - x_min) * 0.7, y_min + (y_max - y_min) * 0.7, 0.3),
    ]
    
    for i in range(n):
        # Elegir zona aleatoriamente
        zone = high_density_zones[i % len(high_density_zones)]
        cx, cy, intensity = zone
        
        # Generar punto con distribución normal alrededor del centro
        sigma_x = (x_max - x_min) * intensity / 4
        sigma_y = (y_max - y_min) * intensity / 4
        
        x = np.random.normal(cx, sigma_x)
        y = np.random.normal(cy, sigma_y)
        
        x = np.clip(x, x_min, x_max)
        y = np.clip(y, y_min, y_max)
        
        points.append((x, y))
    
    return points

def load_sample_data():
    """Carga datos de ejemplo predefinidos"""
    # Coordenadas de ejemplo de ciudades colombianas
    cities = {
        'name': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena', 
                 'Bucaramanga', 'Pereira', 'Manizales', 'Ibagué', 'Santa Marta'],
        'lat': [4.7110, 6.2442, 3.4516, 10.9685, 10.3910, 
                7.1254, 4.8133, 5.0703, 4.4389, 11.2408],
        'lon': [-74.0721, -75.5812, -76.5320, -74.7813, -75.4794,
                -73.1198, -75.6961, -75.5138, -75.2322, -74.1990]
    }
    
    df = pd.DataFrame(cities)
    points = list(zip(df['lon'].values, df['lat'].values))
    
    return points, df

def create_sample_csv():
    """Crea un archivo CSV de muestra"""
    points, df = load_sample_data()
    df.to_csv('data/sample_data.csv', index=False)
    return df