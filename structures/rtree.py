import numpy as np
import time

class Rectangle:
    def __init__(self, x_min, x_max, y_min, y_max):
        self.x_min = x_min
        self.x_max = x_max
        self.y_min = y_min
        self.y_max = y_max
    
    def area(self):
        return (self.x_max - self.x_min) * (self.y_max - self.y_min)
    
    def intersects(self, other):
        return not (self.x_max < other.x_min or self.x_min > other.x_max or
                   self.y_max < other.y_min or self.y_min > other.y_max)
    
    def contains_point(self, point):
        return (self.x_min <= point[0] <= self.x_max and 
                self.y_min <= point[1] <= self.y_max)
    
    def contains_rect(self, other):
        return (self.x_min <= other.x_min and self.x_max >= other.x_max and
                self.y_min <= other.y_min and self.y_max >= other.y_max)
    
    def expand_to_include(self, point):
        self.x_min = min(self.x_min, point[0])
        self.x_max = max(self.x_max, point[0])
        self.y_min = min(self.y_min, point[1])
        self.y_max = max(self.y_max, point[1])
    
    def expand_to_include_rect(self, rect):
        self.x_min = min(self.x_min, rect.x_min)
        self.x_max = max(self.x_max, rect.x_max)
        self.y_min = min(self.y_min, rect.y_min)
        self.y_max = max(self.y_max, rect.y_max)
    
    def enlargement_needed(self, point):
        new_rect = Rectangle(
            min(self.x_min, point[0]),
            max(self.x_max, point[0]),
            min(self.y_min, point[1]),
            max(self.y_max, point[1])
        )
        return new_rect.area() - self.area()

class RTreeNode:
    def __init__(self, is_leaf=True, max_entries=4):
        self.is_leaf = is_leaf
        self.max_entries = max_entries
        self.entries = []  # (mbr, data/child)
        self.mbr = None
    
    def update_mbr(self):
        if not self.entries:
            self.mbr = None
            return
        
        mbr = self.entries[0][0]
        self.mbr = Rectangle(mbr.x_min, mbr.x_max, mbr.y_min, mbr.y_max)
        
        for entry_mbr, _ in self.entries[1:]:
            self.mbr.expand_to_include_rect(entry_mbr)

class RTree:
    def __init__(self, max_entries=4):
        self.root = RTreeNode(is_leaf=True, max_entries=max_entries)
        self.max_entries = max_entries
        self.visited_nodes = []
        self.comparisons = 0
        self.build_time = 0
        
    def build(self, points):
        start = time.time()
        for point in points:
            self.insert(point)
        self.build_time = time.time() - start
    
    def insert(self, point):
        # Crear MBR para el punto
        mbr = Rectangle(point[0], point[0], point[1], point[1])
        
        # Encontrar la hoja apropiada
        leaf = self._choose_leaf(self.root, mbr)
        
        # Insertar en la hoja
        leaf.entries.append((mbr, point))
        leaf.update_mbr()
        
        # Dividir si es necesario
        if len(leaf.entries) > self.max_entries:
            self._split_node(leaf)
    
    def _choose_leaf(self, node, mbr):
        # Caso 1: si es hoja, devolvemos directamente
        if node.is_leaf:
            return node

        # Caso 2: si el nodo está vacío, lo convertimos en hoja para evitar NoneType
        if not node.entries:
            node.is_leaf = True
            return node

        # Caso 3: seleccionar mejor hijo por menor ampliación del MBR
        best_child = None
        best_enlargement = float('inf')

        for entry_mbr, child in node.entries:
            enlargement = entry_mbr.enlargement_needed((mbr.x_min, mbr.y_min))
            if enlargement < best_enlargement:
                best_enlargement = enlargement
                best_child = child

        # Como ya controlamos nodo vacío, esto nunca será None
        return self._choose_leaf(best_child, mbr)

    def _split_node(self, node):
        # Implementación simplificada de split lineal
        if node == self.root:
            # Crear nueva raíz
            new_root = RTreeNode(is_leaf=False, max_entries=self.max_entries)
            self.root = new_root
        
        # Dividir entradas (método simple: mitad y mitad)
        mid = len(node.entries) // 2
        entries1 = node.entries[:mid]
        entries2 = node.entries[mid:]
        
        # Crear dos nodos nuevos
        node1 = RTreeNode(is_leaf=node.is_leaf, max_entries=self.max_entries)
        node2 = RTreeNode(is_leaf=node.is_leaf, max_entries=self.max_entries)
        
        node1.entries = entries1
        node2.entries = entries2
        
        node1.update_mbr()
        node2.update_mbr()
        
        # Actualizar el padre
        if node == self.root:
            self.root.entries = [(node1.mbr, node1), (node2.mbr, node2)]
            self.root.update_mbr()
        else:
            # En una implementación completa, aquí se actualizaría el padre
            pass
    
    def range_query(self, min_bounds, max_bounds):
        self.visited_nodes = []
        self.comparisons = 0
        result = []
        query_rect = Rectangle(min_bounds[0], max_bounds[0], min_bounds[1], max_bounds[1])
        start = time.time()
        self._range_search(self.root, query_rect, result)
        query_time = time.time() - start
        return result, query_time
    
    def _range_search(self, node, query_rect, result):
        if node is None:
            return
        
        self.comparisons += 1
        
        if node.is_leaf:
            for mbr, point in node.entries:
                self.visited_nodes.append(point)
                if query_rect.contains_point(point):
                    result.append(point)
        else:
            for mbr, child in node.entries:
                if mbr.intersects(query_rect):
                    self._range_search(child, query_rect, result)
    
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
        
        if node.is_leaf:
            for mbr, point in node.entries:
                self.visited_nodes.append(point)
                dist = np.sqrt((point[0] - query_point[0])**2 + 
                             (point[1] - query_point[1])**2)
                if dist < best[1]:
                    best[0] = point
                    best[1] = dist
        else:
            # Ordenar hijos por distancia mínima
            children = []
            for mbr, child in node.entries:
                min_dist = self._min_distance_to_rect(mbr, query_point)
                children.append((min_dist, child))
            
            children.sort(key=lambda x: x[0])
            
            for min_dist, child in children:
                if min_dist < best[1]:
                    self._nearest_search(child, query_point, best)
    
    def _min_distance_to_rect(self, rect, point):
        dx = max(rect.x_min - point[0], 0, point[0] - rect.x_max)
        dy = max(rect.y_min - point[1], 0, point[1] - rect.y_max)
        return np.sqrt(dx**2 + dy**2)
    
    def point_query(self, query_point):
        self.visited_nodes = []
        self.comparisons = 0
        start = time.time()
        result = self._point_search(self.root, query_point)
        query_time = time.time() - start
        return result, query_time
    
    def _point_search(self, node, query_point):
        if node is None:
            return None
        
        self.comparisons += 1
        
        if node.is_leaf:
            for mbr, point in node.entries:
                self.visited_nodes.append(point)
                if point[0] == query_point[0] and point[1] == query_point[1]:
                    return point
            return None
        else:
            for mbr, child in node.entries:
                if mbr.contains_point(query_point):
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
        
        if node.is_leaf:
            for mbr, point in node.entries:
                points.append(point)
        else:
            for mbr, child in node.entries:
                self._collect_points(child, points)
    
    def get_rectangles(self):
        rectangles = []
        self._collect_rectangles(self.root, rectangles, level=0)
        return rectangles
    
    def _collect_rectangles(self, node, rectangles, level):
        if node is None or node.mbr is None:
            return
        
        if not node.is_leaf:
            for mbr, child in node.entries:
                rectangles.append({
                    'x_min': mbr.x_min,
                    'x_max': mbr.x_max,
                    'y_min': mbr.y_min,
                    'y_max': mbr.y_max,
                    'level': level
                })
                self._collect_rectangles(child, rectangles, level + 1)