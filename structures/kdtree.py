import numpy as np
from typing import List, Tuple, Optional
import time

class KDNode:
    def __init__(self, point, left=None, right=None, axis=0):
        self.point = point
        self.left = left
        self.right = right
        self.axis = axis

class KDTree:
    def __init__(self):
        self.root = None
        self.visited_nodes = []
        self.comparisons = 0
        self.build_time = 0
        
    def build(self, points):
        start = time.time()
        self.root = self._build_tree(points, depth=0)
        self.build_time = time.time() - start
        
    def _build_tree(self, points, depth):
        if len(points) == 0:
            return None
            
        k = len(points[0])
        axis = depth % k
        
        sorted_points = sorted(points, key=lambda x: x[axis])
        median = len(sorted_points) // 2
        
        node = KDNode(
            point=sorted_points[median],
            axis=axis,
            left=self._build_tree(sorted_points[:median], depth + 1),
            right=self._build_tree(sorted_points[median + 1:], depth + 1)
        )
        
        return node
    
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
            
        self.visited_nodes.append(node.point)
        self.comparisons += 1
        
        # Verificar si el punto está en el rango
        if all(min_bounds[i] <= node.point[i] <= max_bounds[i] for i in range(len(node.point))):
            result.append(node.point)
        
        axis = node.axis
        
        # Decidir qué subárbol explorar
        if min_bounds[axis] <= node.point[axis]:
            self._range_search(node.left, min_bounds, max_bounds, result)
        if max_bounds[axis] >= node.point[axis]:
            self._range_search(node.right, min_bounds, max_bounds, result)
    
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
            
        self.visited_nodes.append(node.point)
        self.comparisons += 1
        
        # Calcular distancia al punto actual
        dist = np.sqrt(sum((node.point[i] - query_point[i])**2 for i in range(len(query_point))))
        
        if dist < best[1]:
            best[0] = node.point
            best[1] = dist
        
        axis = node.axis
        diff = query_point[axis] - node.point[axis]
        
        # Explorar el lado más cercano primero
        if diff < 0:
            close, far = node.left, node.right
        else:
            close, far = node.right, node.left
            
        self._nearest_search(close, query_point, best)
        
        # Verificar si necesitamos explorar el otro lado
        if abs(diff) < best[1]:
            self._nearest_search(far, query_point, best)
    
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
            
        self.visited_nodes.append(node.point)
        self.comparisons += 1
        
        if all(node.point[i] == query_point[i] for i in range(len(query_point))):
            return node.point
        
        axis = node.axis
        
        if query_point[axis] < node.point[axis]:
            return self._point_search(node.left, query_point)
        else:
            return self._point_search(node.right, query_point)
    
    def get_all_points(self):
        points = []
        self._collect_points(self.root, points)
        return points
    
    def _collect_points(self, node, points):
        if node is not None:
            points.append(node.point)
            self._collect_points(node.left, points)
            self._collect_points(node.right, points)
    
    def get_divisions(self):
        divisions = []
        self._collect_divisions(self.root, divisions, float('-inf'), float('inf'), float('-inf'), float('inf'))
        return divisions
    
    def _collect_divisions(self, node, divisions, xmin, xmax, ymin, ymax):
        if node is None:
            return
        
        axis = node.axis
        if axis == 0:  # División vertical
            divisions.append({
                'type': 'vertical',
                'value': node.point[0],
                'range': (ymin, ymax)
            })
            self._collect_divisions(node.left, divisions, xmin, node.point[0], ymin, ymax)
            self._collect_divisions(node.right, divisions, node.point[0], xmax, ymin, ymax)
        else:  # División horizontal
            divisions.append({
                'type': 'horizontal',
                'value': node.point[1],
                'range': (xmin, xmax)
            })
            self._collect_divisions(node.left, divisions, xmin, xmax, ymin, node.point[1])
            self._collect_divisions(node.right, divisions, xmin, xmax, node.point[1], ymax)