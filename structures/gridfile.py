import numpy as np
import time

class GridFile:
    def __init__(self, bounds, grid_size=10):
        self.x_min, self.x_max, self.y_min, self.y_max = bounds
        self.grid_size = grid_size
        self.cell_width = (self.x_max - self.x_min) / grid_size
        self.cell_height = (self.y_max - self.y_min) / grid_size
        self.grid = [[[] for _ in range(grid_size)] for _ in range(grid_size)]
        self.visited_cells = []
        self.comparisons = 0
        self.build_time = 0
        
    def build(self, points):
        start = time.time()
        for point in points:
            self._insert(point)
        self.build_time = time.time() - start
    
    def _get_cell(self, point):
        x, y = point[0], point[1]
        col = int((x - self.x_min) / self.cell_width)
        row = int((y - self.y_min) / self.cell_height)
        
        # Manejar casos en los límites
        col = min(max(col, 0), self.grid_size - 1)
        row = min(max(row, 0), self.grid_size - 1)
        
        return row, col
    
    def _insert(self, point):
        row, col = self._get_cell(point)
        self.grid[row][col].append(point)
    
    def range_query(self, min_bounds, max_bounds):
        self.visited_cells = []
        self.comparisons = 0
        result = []
        start = time.time()
        
        # Determinar celdas que intersectan con el rango
        min_col = int((min_bounds[0] - self.x_min) / self.cell_width)
        max_col = int((max_bounds[0] - self.x_min) / self.cell_width)
        min_row = int((min_bounds[1] - self.y_min) / self.cell_height)
        max_row = int((max_bounds[1] - self.y_min) / self.cell_height)
        
        min_col = max(0, min_col)
        max_col = min(self.grid_size - 1, max_col)
        min_row = max(0, min_row)
        max_row = min(self.grid_size - 1, max_row)
        
        for row in range(min_row, max_row + 1):
            for col in range(min_col, max_col + 1):
                self.visited_cells.append((row, col))
                self.comparisons += 1
                
                for point in self.grid[row][col]:
                    if (min_bounds[0] <= point[0] <= max_bounds[0] and 
                        min_bounds[1] <= point[1] <= max_bounds[1]):
                        result.append(point)
        
        query_time = time.time() - start
        return result, query_time
    
    def nearest_neighbor(self, query_point):
        self.visited_cells = []
        self.comparisons = 0
        start = time.time()
        
        # Comenzar desde la celda del punto de consulta
        query_row, query_col = self._get_cell(query_point)
        best = [None, float('inf')]
        
        # Búsqueda en espiral desde la celda inicial
        max_distance = max(self.grid_size, self.grid_size)
        
        for distance in range(max_distance):
            cells_to_check = self._get_cells_at_distance(query_row, query_col, distance)
            
            for row, col in cells_to_check:
                if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
                    self.visited_cells.append((row, col))
                    self.comparisons += 1
                    
                    for point in self.grid[row][col]:
                        dist = np.sqrt((point[0] - query_point[0])**2 + 
                                     (point[1] - query_point[1])**2)
                        if dist < best[1]:
                            best[0] = point
                            best[1] = dist
            
            # Si encontramos un punto y la distancia mínima posible a celdas no visitadas
            # es mayor que el mejor encontrado, podemos parar
            if best[0] is not None:
                min_cell_dist = distance * min(self.cell_width, self.cell_height)
                if min_cell_dist > best[1]:
                    break
        
        query_time = time.time() - start
        return best[0], query_time
    
    def _get_cells_at_distance(self, center_row, center_col, distance):
        cells = []
        if distance == 0:
            return [(center_row, center_col)]
        
        for i in range(-distance, distance + 1):
            cells.append((center_row - distance, center_col + i))
            cells.append((center_row + distance, center_col + i))
            if abs(i) < distance:
                cells.append((center_row + i, center_col - distance))
                cells.append((center_row + i, center_col + distance))
        
        return cells
    
    def point_query(self, query_point):
        self.visited_cells = []
        self.comparisons = 0
        start = time.time()
        
        row, col = self._get_cell(query_point)
        self.visited_cells.append((row, col))
        self.comparisons += 1
        
        result = None
        for point in self.grid[row][col]:
            if point[0] == query_point[0] and point[1] == query_point[1]:
                result = point
                break
        
        query_time = time.time() - start
        return result, query_time
    
    def get_all_points(self):
        points = []
        for row in self.grid:
            for cell in row:
                points.extend(cell)
        return points
    
    def get_divisions(self):
        divisions = []
        
        # Líneas verticales
        for i in range(self.grid_size + 1):
            x = self.x_min + i * self.cell_width
            divisions.append({
                'type': 'vertical',
                'value': x,
                'range': (self.y_min, self.y_max)
            })
        
        # Líneas horizontales
        for i in range(self.grid_size + 1):
            y = self.y_min + i * self.cell_height
            divisions.append({
                'type': 'horizontal',
                'value': y,
                'range': (self.x_min, self.x_max)
            })
        
        return divisions
    
    def get_cell_info(self):
        cell_info = []
        for row in range(self.grid_size):
            for col in range(self.grid_size):
                x_min = self.x_min + col * self.cell_width
                x_max = self.x_min + (col + 1) * self.cell_width
                y_min = self.y_min + row * self.cell_height
                y_max = self.y_min + (row + 1) * self.cell_height
                
                cell_info.append({
                    'row': row,
                    'col': col,
                    'x_min': x_min,
                    'x_max': x_max,
                    'y_min': y_min,
                    'y_max': y_max,
                    'count': len(self.grid[row][col])
                })
        
        return cell_info