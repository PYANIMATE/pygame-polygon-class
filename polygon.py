import pygame
from math import  radians, cos, sin
from pygame.math import Vector2

class Polygon:
    def __init__(self, points, rotation_axis : list, color):
        self.rotation_axis = rotation_axis.copy()
        self.vectors = [Vector2(point[0] - self.rotation_axis[0], point[1] - self.rotation_axis[1]) for point in points]  
        self.color = color
        self.dir_vector = Vector2(1, 0)
        self.angles = [self.dir_vector.angle_to(vector) for vector in self.vectors]
   
    def rotate_polygon(self, d_angle):
        self.dir_vector = Vector2(cos(radians(d_angle)), sin(radians(d_angle)))
        for vect, angle in zip(self.vectors, self.angles):
            magnitude = vect.magnitude()
            vect.x = cos(radians(angle + d_angle)) * magnitude
            vect.y = sin(radians(angle + d_angle)) * magnitude        
    
    def check_collision(self, polygon):
        axis_vects = self.get_axis_vect(self) + self.get_axis_vect(polygon)
        edge_vects1 = [Vector2(*vect)  for vect in self.get_coordinates()]
        edge_vects2 = [Vector2(*vect)  for vect in polygon.get_coordinates()]

        for axis_vect in axis_vects:
            dot_product1 = []
            dot_product2 = []
            for vect in edge_vects1: dot_product1.append(axis_vect.dot(vect))     
            for vect in edge_vects2: dot_product2.append(axis_vect.dot(vect))     

            if max(dot_product1) < min(dot_product2) or min(dot_product1) > max(dot_product2):
                return False  
        return True

    def move_in_dir(self, steps):
        self.move_polygon(self.dir_vector.x * steps, self.dir_vector.y * steps)

    def move_polygon(self, dx, dy):
        self.rotation_axis[0] += dx
        self.rotation_axis[1] += dy
            
    def draw_polygon(self, window, border = 0, b_color = (0, 0, 0)):
        pygame.draw.polygon(window, self.color, self.get_coordinates())
        if border != 0:
            pygame.draw.polygon(window, b_color, self.get_coordinates(), width=border)

    def get_coordinates(self):
        return [[point[0] + self.rotation_axis[0], point[1] + self.rotation_axis[1]] for point in list(self.vectors)]
       
    def get_axis_vect(self, polygon):
        vectors = []
        for i, vect in enumerate(polygon.vectors):       
            if i < len(polygon.vectors) - 1:
                axis_vect = polygon.vectors[i + 1] - vect
            else: axis_vect = polygon.vectors[0] - vect
            axis_vect = axis_vect.rotate(90)
            vectors.append(axis_vect)
        return vectors
