
import sys
import os
from simulacion import Simulador
from visualizacion import Visualizador
from agente import AgenteBioinspirado
from entorno import GridWorld
import numpy as np
import json

def main():
    """
    Función principal que ejecuta todas las simulaciones y visualizaciones.
    """
    print("="*70)
    print("PROYECTO: ARQUITECTURA COGNITIVA BIOINSPIRADA")
    print("Sistema de Memoria Espacial del Hipocampo Humano")
    print("="*70)
    
    # Configuración inicial
    grid_size = 10
    iteraciones = 5
    
    # Crear simulador
    simulador = Simulador(grid_size)
    
    # Ejecutar escenarios
    print("\n" + "="*70)
    print("INICIANDO SIMULACIONES")
    print("="*70)
    
    # Escenario A
    resultado_a = simulador.escenario_a(iteraciones)
    
    # Escenario B
    resultado_b = simulador.escenario_b(iteraciones)
    
    # Escenario C
    resultado_c = simulador.escenario_c(iteraciones)
    
    # Consolidar resultados
    todos_resultados = {
        'A': resultado_a,
        'B': resultado_b,
        'C': resultado_c
    }
    
    # Calcular estadísticas
    estadisticas = simulador.calcular_estadisticas(todos_resultados)
    
    # Visualizar resultados
    print("\n" + "="*70)
    print("GENERANDO VISUALIZACIONES")
    print("="*70)
    
    visualizador = Visualizador()
    visualizador.visualizar_resultados_comparativos(todos_resultados)
    visualizador.visualizar_mapa_memoria_final()
    visualizar_ruta_ejemplo()
    
    # Guardar resultados en archivo
    guardar_resultados(todos_resultados, estadisticas)
    
    print("\n" + "="*70)
    print("SIMULACIONES COMPLETADAS")
    print("="*70)
    print(f"\nResultados guardados en: resultados_simulacion.json")
    print("Visualizaciones guardadas en: graficos/")
    
    return todos_resultados

def visualizar_ruta_ejemplo():
    """
    Muestra un ejemplo de ruta ejecutada por el agente.
    """
    print("\n" + "="*70)
    print("EJEMPLO DE EJECUCIÓN INDIVIDUAL")
    print("="*70)
    
    # Crear entorno con obstáculos
    obstaculos = [(2, 2), (2, 3), (5, 5), (5, 6)]
    entorno = GridWorld(10, obstaculos)
    
    # Crear agente
    agente = AgenteBioinspirado(10)
    agente.configurar_entorno(entorno)
    
    # Ejecutar simulación
    ruta = []
    while not agente.éxito and agente.pasos < agente.max_pasos:
        ruta.append(agente.posicion_actual)
        agente.mover()
    
    ruta.append(agente.posicion_actual)  # Añadir posición final
    
    print(f"\nRuta completada en {agente.pasos} pasos")
    print(f"Éxito: {agente.éxito}")
    print(f"Posición final: {agente.posicion_actual}")
    print(f"Posición objetivo: {agente.objetivo}")
    
    # Mostrar primeros 10 pasos
    print("\nPrimeros 10 pasos de la ruta:")
    for i, paso in enumerate(ruta[:10]):
        print(f"  Paso {i+1}: {paso}")
    
    if len(ruta) > 10:
        print(f"  ... y {len(ruta) - 10} pasos más")

def guardar_resultados(resultados: dict, estadisticas: dict):
    """
    Guarda los resultados en un archivo JSON.
    
    Args:
        resultados: Diccionario con todos los resultados de simulación
        estadisticas: Diccionario con estadísticas calculadas
    """
    # Convertir numpy arrays a listas para JSON
    resultados_json = {}
    for escenario, data in resultados.items():
        resultados_json[escenario] = {
            'resultados': data['resultados']
        }
    
    datos_completos = {
        'resultados': resultados_json,
        'estadisticas': estadisticas
    }
    
    with open('resultados_simulacion.json', 'w') as f:
        json.dump(datos_completos, f, indent=2)
    
    print(f"\nResultados guardados en: resultados_simulacion.json")

if __name__ == "__main__":
    main()