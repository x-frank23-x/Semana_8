"""
Módulo: simulacion.py
Descripción: Módulo para ejecutar las simulaciones de prueba
Autor: Franklyn Andres Garzón Hernández
Fecha: 24/02/2025
"""

from agente import AgenteBioinspirado
from entorno import GridWorld
from typing import List, Dict
import numpy as np

class Simulador:
    """
    Clase para ejecutar y gestionar las simulaciones.
    """
    
    def __init__(self, grid_size: int = 10):
        """
        Inicializa el simulador.
        
        Args:
            grid_size: Tamaño del entorno
        """
        self.grid_size = grid_size
        self.resultados: List[Dict] = []
        
    def escenario_a(self, iteraciones: int = 5) -> Dict:
        """
        Escenario A: Navegación directa (Objetivo visible).
        
        Args:
            iteraciones: Número de iteraciones de prueba
            
        Returns:
            Diccionario con los resultados
        """
        print("\n" + "="*60)
        print("ESCENARIO A: Navegación Directa (Objetivo Visible)")
        print("="*60)
        
        resultados = []
        
        for i in range(iteraciones):
            entorno = GridWorld(self.grid_size)
            agente = AgenteBioinspirado(self.grid_size)
            agente.configurar_entorno(entorno)
            
            while not agente.éxito and agente.pasos < agente.max_pasos:
                agente.mover()
            
            resultados.append({
                'iteracion': i + 1,
                'éxito': agente.éxito,
                'pasos': agente.pasos,
                'memoria_activada': agente.obtener_estado()['memoria_activada']
            })
            
            print(f"Iteración {i + 1}: Pasos = {agente.pasos}, "
                  f"Éxito = {agente.éxito}, Memoria = {agente.obtener_estado()['memoria_activada']}")
        
        return {'escenario': 'A', 'resultados': resultados}
    
    def escenario_b(self, iteraciones: int = 5) -> Dict:
        """
        Escenario B: Obstáculos dinámicos (Objetivo oculto).
        
        Args:
            iteraciones: Número de iteraciones de prueba
            
        Returns:
            Diccionario con los resultados
        """
        print("\n" + "="*60)
        print("ESCENARIO B: Obstáculos Dinámicos (Objetivo Oculto)")
        print("="*60)
        
        # Obstáculos fijos
        obstaculos = [
            (2, 2), (2, 3), (2, 4),
            (5, 5), (5, 6), (5, 7),
            (8, 1), (8, 2), (8, 3)
        ]
        
        resultados = []
        
        for i in range(iteraciones):
            entorno = GridWorld(self.grid_size, obstaculos)
            agente = AgenteBioinspirado(self.grid_size)
            agente.configurar_entorno(entorno)
            
            while not agente.éxito and agente.pasos < agente.max_pasos:
                agente.mover()
            
            resultados.append({
                'iteracion': i + 1,
                'éxito': agente.éxito,
                'pasos': agente.pasos,
                'memoria_activada': agente.obtener_estado()['memoria_activada']
            })
            
            print(f"Iteración {i + 1}: Pasos = {agente.pasos}, "
                  f"Éxito = {agente.éxito}, Memoria = {agente.obtener_estado()['memoria_activada']}")
        
        return {'escenario': 'B', 'resultados': resultados}
    
    def escenario_c(self, iteraciones: int = 5) -> Dict:
        """
        Escenario C: Aprendizaje iterativo (El agente recuerda rutas fallidas).
        
        Args:
            iteraciones: Número de iteraciones de prueba
            
        Returns:
            Diccionario con los resultados
        """
        print("\n" + "="*60)
        print("ESCENARIO C: Aprendizaje Iterativo (Rutas Fallidas)")
        print("="*60)
        
        # Obstáculos fijos
        obstaculos = [
            (2, 2), (2, 3), (2, 4),
            (5, 5), (5, 6), (5, 7),
            (8, 1), (8, 2), (8, 3)
        ]
        
        resultados = []
        
        for i in range(iteraciones):
            entorno = GridWorld(self.grid_size, obstaculos)
            agente = AgenteBioinspirado(self.grid_size)
            agente.configurar_entorno(entorno)
            
            # Simular aprendizaje: el agente recuerda rutas fallidas
            # y evita repetir los mismos errores
            while not agente.éxito and agente.pasos < agente.max_pasos:
                agente.mover()
                # Aplicar olvido parcial después de cada movimiento
                if i > 0:
                    agente.aplicar_olvido()
            
            resultados.append({
                'iteracion': i + 1,
                'éxito': agente.éxito,
                'pasos': agente.pasos,
                'memoria_activada': agente.obtener_estado()['memoria_activada']
            })
            
            print(f"Iteración {i + 1}: Pasos = {agente.pasos}, "
                  f"Éxito = {agente.éxito}, Memoria = {agente.obtener_estado()['memoria_activada']}")
        
        return {'escenario': 'C', 'resultados': resultados}
    
    def ejecutar_todas_simulaciones(self, iteraciones: int = 5) -> Dict:
        """
        Ejecuta todas las simulaciones y consolida los resultados.
        
        Args:
            iteraciones: Número de iteraciones por escenario
            
        Returns:
            Diccionario con todos los resultados
        """
        print("\n" + "="*70)
        print("INICIANDO SIMULACIONES COMPLETAS")
        print("="*70)
        
        resultado_a = self.escenario_a(iteraciones)
        resultado_b = self.escenario_b(iteraciones)
        resultado_c = self.escenario_c(iteraciones)
        
        todos_resultados = {
            'A': resultado_a,
            'B': resultado_b,
            'C': resultado_c
        }
        
        print("\n" + "="*70)
        print("SIMULACIONES COMPLETADAS")
        print("="*70)
        
        return todos_resultados
    
    def calcular_estadisticas(self, resultados: Dict) -> Dict:
        """
        Calcula estadísticas de los resultados.
        
        Args:
            resultados: Diccionario con resultados de simulaciones
            
        Returns:
            Diccionario con estadísticas
        """
        estadisticas = {}
        
        for escenario, data in resultados.items():
            pasos = [r['pasos'] for r in data['resultados']]
            exitos = [1 if r['éxito'] else 0 for r in data['resultados']]
            
            estadisticas[escenario] = {
                'pasos_promedio': np.mean(pasos),
                'pasos_desviacion': np.std(pasos),
                'tasa_exito': (sum(exitos) / len(exitos)) * 100,
                'memoria_promedio': np.mean([r['memoria_activada'] for r in data['resultados']])
            }
        
        return estadisticas