"""
Módulo: hipocampo.py
Descripción: Implementación del sistema de memoria espacial bioinspirado
Autor: [Tu Nombre]
Fecha: [Fecha Actual]
"""

import numpy as np
from typing import List, Tuple, Dict

class HipocampoSimulado:
    """
    Clase que simula el hipocampo humano con células de lugar y de rejilla.
    """
    
    def __init__(self, grid_size: int, decay_rate: float = 0.1):
        """
        Inicializa el hipocampo simulado.
        
        Args:
            grid_size: Tamaño de la cuadrícula (grid_size x grid_size)
            decay_rate: Tasa de olvido de la memoria (0.0 a 1.0)
        """
        self.grid_size = grid_size
        self.decay_rate = decay_rate
        self.mapa_memoria = np.zeros((grid_size, grid_size))
        self.posicion_actual = [0, 0]
        self.ruta_visitada: List[Tuple[int, int]] = []
        self.memoria_experiencias: Dict[str, int] = {}
        
    def registrar_experiencia(self, posicion: Tuple[int, int]) -> None:
        """
        Registra una nueva experiencia en la memoria espacial.
        
        Args:
            posicion: Coordenadas (x, y) de la nueva posición
        """
        x, y = posicion
        self.posicion_actual = [x, y]
        self.ruta_visitada.append(posicion)
        
        # Activar célula de lugar
        self.mapa_memoria[x, y] += 1
        
        # Guardar experiencia
        experiencia_key = f"{x},{y}"
        self.memoria_experiencias[experiencia_key] = \
            self.memoria_experiencias.get(experiencia_key, 0) + 1
        
    def aplicar_olvido(self) -> None:
        """
        Aplica el mecanismo de olvido para liberar memoria.
        """
        self.mapa_memoria = self.mapa_memoria * (1 - self.decay_rate)
        self.mapa_memoria = np.maximum(self.mapa_memoria, 0)
        
    def obtener_mapa_activacion(self) -> np.ndarray:
        """
        Retorna el mapa actual de activación de células de lugar.
        
        Returns:
            Matriz numpy con los niveles de activación
        """
        return self.mapa_memoria.copy()
    
    def obtener_ruta_visitada(self) -> List[Tuple[int, int]]:
        """
        Retorna la ruta completa visitada.
        
        Returns:
            Lista de coordenadas visitadas
        """
        return self.ruta_visitada.copy()
    
    def verificar_posicion_visitada(self, posicion: Tuple[int, int]) -> bool:
        """
        Verifica si una posición ya fue visitada.
        
        Args:
            posicion: Coordenadas a verificar
            
        Returns:
            True si la posición fue visitada, False en caso contrario
        """
        return posicion in self.ruta_visitada
    
    def obtener_memoria_riesgo(self, posicion: Tuple[int, int]) -> float:
        """
        Obtiene el nivel de riesgo de una posición basado en experiencias previas.
        
        Args:
            posicion: Coordenadas a evaluar
            
        Returns:
            Nivel de riesgo (0.0 a 1.0)
        """
        x, y = posicion
        if 0 <= x < self.grid_size and 0 <= y < self.grid_size:
            return self.mapa_memoria[x, y] / max(1, np.max(self.mapa_memoria))
        return 0.0
    
    def limpiar_memoria(self) -> None:
        """
        Limpia toda la memoria del hipocampo.
        """
        self.mapa_memoria = np.zeros((self.grid_size, self.grid_size))
        self.ruta_visitada = []
        self.memoria_experiencias = {}
        self.posicion_actual = [0, 0]