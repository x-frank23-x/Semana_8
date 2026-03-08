

from hipocampo import HipocampoSimulado
from entorno import GridWorld
from typing import  Tuple, Optional
import numpy as np
class AgenteBioinspirado:
    """
    Clase que representa el agente autónomo con memoria espacial bioinspirada.
    """
    
    def __init__(self, grid_size: int = 10, decay_rate: float = 0.1):
        """
        Inicializa el agente bioinspirado.
        
        Args:
            grid_size: Tamaño del entorno
            decay_rate: Tasa de olvido de la memoria
        """
        self.grid_size = grid_size
        self.hipocampo = HipocampoSimulado(grid_size, decay_rate)
        self.entorno: Optional[GridWorld] = None
        self.posicion_actual = (0, 0)
        self.objetivo = None
        self.pasos = 0
        self.max_pasos = 100
        self.éxito = False
        
    def configurar_entorno(self, entorno: GridWorld) -> None:
        """
        Configura el entorno para el agente.
        
        Args:
            entorno: Instancia de GridWorld
        """
        self.entorno = entorno
        self.objetivo = entorno.obtener_objetivo()
        self.posicion_actual = entorno.inicio
        
    def tomar_decision(self) -> Tuple[int, int]:
        """
        Toma una decisión basada en la memoria y percepción.
        
        Returns:
            Nueva posición a mover
        """
        vecinos = self.entorno.obtener_vecinos(self.posicion_actual)
        
        if not vecinos:
            return self.posicion_actual  # No hay movimientos posibles
        
        # Evaluar vecinos usando memoria
        mejor_vecino = None
        mejor_puntuacion = float('-inf')
        
        for vecino in vecinos:
            puntuacion = self._evaluar_vecino(vecino)
            if puntuacion > mejor_puntuacion:
                mejor_puntuacion = puntuacion
                mejor_vecino = vecino
        
        return mejor_vecino if mejor_vecino else vecinos[0]
    
    def _evaluar_vecino(self, vecino: Tuple[int, int]) -> float:
        """
        Evalúa un vecino basado en memoria y distancia al objetivo.
        
        Args:
            vecino: Coordenadas del vecino a evaluar
            
        Returns:
            Puntuación del vecino
        """
        # Distancia al objetivo (heurística)
        distancia = abs(vecino[0] - self.objetivo[0]) + \
                    abs(vecino[1] - self.objetivo[1])
        
        # Penalización por memoria de riesgo
        riesgo = self.hipocampo.obtener_memoria_riesgo(vecino)
        
        # Penalización por ya visitado
        visitado = 1 if self.hipocampo.verificar_posicion_visitada(vecino) else 0
        
        # Puntuación final
        puntuacion = (100 - distancia) - (riesgo * 50) - (visitado * 20)
        
        return puntuacion
    
    def mover(self) -> bool:
        """
        Ejecuta un movimiento del agente.
        
        Returns:
            True si el movimiento fue exitoso, False en caso contrario
        """
        nueva_posicion = self.tomar_decision()
        
        if self.entorno.es_posicion_valida(nueva_posicion):
            self.posicion_actual = nueva_posicion
            self.pasos += 1
            
            # Registrar experiencia en memoria
            self.hipocampo.registrar_experiencia(self.posicion_actual)
            
            # Verificar si llegó al objetivo
            if self.posicion_actual == self.objetivo:
                self.éxito = True
                return True
            
            return True
        return False
    
    def aplicar_olvido(self) -> None:
        """
        Aplica el mecanismo de olvido en la memoria.
        """
        self.hipocampo.aplicar_olvido()
    
    def obtener_estado(self) -> dict:
        """
        Retorna el estado actual del agente.
        
        Returns:
            Diccionario con el estado del agente
        """
        return {
            'posicion': self.posicion_actual,
            'pasos': self.pasos,
            'éxito': self.éxito,
            'objetivo': self.objetivo,
            'memoria_activada': int(np.sum(self.hipocampo.obtener_mapa_activacion() > 0))
        }
    
    def reiniciar(self) -> None:
        """
        Reinicia el agente a su estado inicial.
        """
        self.posicion_actual = self.entorno.inicio
        self.pasos = 0
        self.éxito = False
        self.hipocampo.limpiar_memoria()