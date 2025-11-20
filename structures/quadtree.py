import numpy as np
import time

class QuadTreeNode:
    def __init__(self, x_min, x_max, y_min, y_max, capacity=4):
        self.x_min = x_min
        self.x_max = x_max
        self.y_min = y_min
        self.y_max = y_max
        self.capacity = capacity
        self.points = []
        self.divided = False
        self.nw = None
        self.ne = None
        self.sw = None
        self.se = None
    
    def contains(self, point):
        x, y = point[0], point[1]
        return (self.x_min <= x < self.x_max and 
                self.y_min <= y < self.y_max)
    
    def subdivide(self):
        x_mid = (self.x_min + self.x_max) / 2
        y_mid = (self.y_min + self.y_max) / 2
        
        self.nw = QuadTreeNode(self.x_min, x_mid, y_mid, self.y_max, self.capacity)
        self.ne = QuadTreeNode(x_mid, self.x_max, y_mid, self.y_max, self.capacity)
        self.sw = QuadTreeNode(self.x_min, x_mid, self.y_min, y_mid, self.capacity)
        self.se = QuadTreeNode(x_mid, self.x_max, self.y_min, y_mid, self.capacity)
        
        self.divided = True
        
        # Redistribuir puntos existentes
        for point in self.points:
            self._insert_in_children(point)
        self.points = []
    
    def _insert_in_children(self, point):
        if self.nw.contains(point):
            self.nw.insert(point)
        elif self.ne.contains(point):
            self.ne.insert(point)
        elif self.sw.contains(point):
            self.sw.insert(point)
        elif self.se.contains(point):
            self.se.insert(point)
    
    def insert(self, point):
        if not self.contains(point):
            return False
        
        if not self.divided:
            if len(self.points) < self.capacity:
                self.points.append(point)
                return True
            else:
                self.subdivide()
                self._insert_in_children(point)
                return True
        else:
            return self._insert_in_children(point)

class Quadtree:
    def __init__(self, bounds, capacity=4):
        x_min, x_max, y_min, y_max = bounds
        self.root = QuadTreeNode(x_min, x_max, y_min, y_max, capacity)
        self.visited_nodes = []
        self.comparisons = 0
        self.build_time = 0
        
    def build(self, points):
        start = time.time()
        for point in points:
            self.root.insert(point)
        self.build_time = time.time() - start
    
    def range_query(self, min_bounds, max_bounds):
        self.visited_nodes = []
        self.comparisons = 0
        result = []
        start = time.time()
        self._range_search(self.root, min_bounds, max_bounds, result)
        query_time = time.time() - start
        return result, query_time
    
    def _range_search(self, node, min_bounds, max_bounds, result):
        if node is None:
            return
        
        self.comparisons += 1
        
        # Verificar si el nodo intersecta con el rango de búsqueda
        if not self._intersects(node, min_bounds, max_bounds):
            return
        
        # Si el nodo no está dividido, revisar sus puntos
        if not node.divided:
            for point in node.points:
                self.visited_nodes.append(point)
                if (min_bounds[0] <= point[0] <= max_bounds[0] and 
                    min_bounds[1] <= point[1] <= max_bounds[1]):
                    result.append(point)
        else:
            # Buscar en los hijos
            self._range_search(node.nw, min_bounds, max_bounds, result)
            self._range_search(node.ne, min_bounds, max_bounds, result)
            self._range_search(node.sw, min_bounds, max_bounds, result)
            self._range_search(node.se, min_bounds, max_bounds, result)
    
    def _intersects(self, node, min_bounds, max_bounds):
        return not (node.x_max < min_bounds[0] or node.x_min > max_bounds[0] or
                   node.y_max < min_bounds[1] or node.y_min > max_bounds[1])
    
    def nearest_neighbor(self, query_point):
        self.visited_nodes = []
        self.comparisons = 0
        start = time.time()
        best = [None, float('inf')]
        self._nearest_search(self.root, query_point, best)
        query_time = time.time() - start
        return best[0], query_time
    
    def _nearest_search(self, node, query_point, best):
        if node is None:
            return
        
        self.comparisons += 1
        
        # Verificar si este nodo puede contener un punto más cercano
        min_dist = self._min_distance_to_node(node, query_point)
        if min_dist > best[1]:
            return
        
        if not node.divided:
            for point in node.points:
                self.visited_nodes.append(point)
                dist = np.sqrt((point[0] - query_point[0])**2 + (point[1] - query_point[1])**2)
                if dist < best[1]:
                    best[0] = point
                    best[1] = dist
        else:
            # Ordenar hijos por distancia al punto de consulta
            children = [
                (node.nw, self._min_distance_to_node(node.nw, query_point)),
                (node.ne, self._min_distance_to_node(node.ne, query_point)),
                (node.sw, self._min_distance_to_node(node.sw, query_point)),
                (node.se, self._min_distance_to_node(node.se, query_point))
            ]
            children.sort(key=lambda x: x[1])
            
            for child, _ in children:
                self._nearest_search(child, query_point, best)
    
    def _min_distance_to_node(self, node, point):
        dx = max(node.x_min - point[0], 0, point[0] - node.x_max)
        dy = max(node.y_min - point[1], 0, point[1] - node.y_max)
        return np.sqrt(dx**2 + dy**2)
    
    def point_query(self, query_point):
        self.visited_nodes = []
        self.comparisons = 0
        start = time.time()
        result = self._point_search(self.root, query_point)
        query_time = time.time() - start
        return result, query_time
    
    def _point_search(self, node, query_point):
        if node is None or not node.contains(query_point):
            return None
        
        self.comparisons += 1
        
        if not node.divided:
            for point in node.points:
                self.visited_nodes.append(point)
                if point[0] == query_point[0] and point[1] == query_point[1]:
                    return point
            return None
        else:
            for child in [node.nw, node.ne, node.sw, node.se]:
                result = self._point_search(child, query_point)
                if result is not None:
                    return result
            return None
    
    def get_all_points(self):
        points = []
        self._collect_points(self.root, points)
        return points
    
    def _collect_points(self, node, points):
        if node is None:
            return
        
        if not node.divided:
            points.extend(node.points)
        else:
            self._collect_points(node.nw, points)
            self._collect_points(node.ne, points)
            self._collect_points(node.sw, points)
            self._collect_points(node.se, points)
    
    def get_divisions(self):
        divisions = []
        self._collect_divisions(self.root, divisions)
        return divisions
    
    def _collect_divisions(self, node, divisions):
        if node is None or not node.divided:
            return
        
        divisions.append({
            'x_min': node.x_min,
            'x_max': node.x_max,
            'y_min': node.y_min,
            'y_max': node.y_max
        })
        
        self._collect_divisions(node.nw, divisions)
        self._collect_divisions(node.ne, divisions)
        self._collect_divisions(node.sw, divisions)
        self._collect_divisions(node.se, divisions)