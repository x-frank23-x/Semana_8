"""
Módulo: entorno.py
Descripción: Implementación del entorno Grid World para simulación
Autor: Franklyn Andres Garzón Hernández
Fecha: 24/02/2025
"""

import numpy as np
from typing import List, Tuple, Dict

class GridWorld:
    """
    Clase que representa el entorno de simulación (Grid World).
    """
    
    def __init__(self, size: int = 10, obstacles: List[Tuple[int, int]] = None):
        """
        Inicializa el entorno Grid World.
        
        Args:
            size: Tamaño de la cuadrícula
            obstacles: Lista de coordenadas de obstáculos
        """
        self.size = size
        self.obstacles = obstacles if obstacles else []
        self.objetivo = (size - 1, size - 1)
        self.inicio = (0, 0)
        self.matriz = self._crear_matriz()
        
    def _crear_matriz(self) -> np.ndarray:
        """
        Crea la matriz del entorno.
        
        Returns:
            Matriz numpy con el estado del entorno
        """
        matriz = np.zeros((self.size, self.size))
        
        # Obstáculos
        for obs in self.obstacles:
            if 0 <= obs[0] < self.size and 0 <= obs[1] < self.size:
                matriz[obs[0], obs[1]] = 1  # 1 = obstáculo
        
        # Objetivo
        matriz[self.objetivo[0], self.objetivo[1]] = 2  # 2 = objetivo
        
        return matriz
    
    def obtener_estado(self, posicion: Tuple[int, int]) -> int:
        """
        Obtiene el estado de una posición específica.
        
        Args:
            posicion: Coordenadas (x, y)
            
        Returns:
            Estado: 0 = libre, 1 = obstáculo, 2 = objetivo
        """
        x, y = posicion
        if 0 <= x < self.size and 0 <= y < self.size:
            return int(self.matriz[x, y])
        return -1  # Fuera de límites
    
    def es_posicion_valida(self, posicion: Tuple[int, int]) -> bool:
        """
        Verifica si una posición es válida (dentro de límites y sin obstáculos).
        
        Args:
            posicion: Coordenadas a verificar
            
        Returns:
            True si es válida, False en caso contrario
        """
        x, y = posicion
        if not (0 <= x < self.size and 0 <= y < self.size):
            return False
        return self.obtener_estado(posicion) != 1
    
    def obtener_vecinos(self, posicion: Tuple[int, int]) -> List[Tuple[int, int]]:
        """
        Obtiene las posiciones vecinas válidas.
        
        Args:
            posicion: Coordenadas actuales
            
        Returns:
            Lista de coordenadas vecinas válidas
        """
        x, y = posicion
        vecinos = [
            (x - 1, y),  # Arriba
            (x + 1, y),  # Abajo
            (x, y - 1),  # Izquierda
            (x, y + 1),  # Derecha
        ]
        return [v for v in vecinos if self.es_posicion_valida(v)]
    
    def obtener_objetivo(self) -> Tuple[int, int]:
        """
        Retorna la posición del objetivo.
        
        Returns:
            Coordenadas del objetivo
        """
        return self.objetivo
    
    def obtener_obstaculos(self) -> List[Tuple[int, int]]:
        """
        Retorna la lista de obstáculos.
        
        Returns:
            Lista de coordenadas de obstáculos
        """
        return self.obstacles.copy()
    
    def resetear(self) -> None:
        """
        Reinicia el entorno a su estado inicial.
        """
        self.matriz = self._crear_matriz()