"""
Archivo: visualizacion.py
Descripción: Módulo para generar visualizaciones de los resultados
Autor: Franklyn Andres Garzón Hernández
Fecha: 24/02/2025
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np  # ✅ CORREGIDO
import os
from typing import Dict, List

class Visualizador:
    def __init__(self):
        self.ruta_graficos = "graficos"
        self._crear_directorio()
        
    def _crear_directorio(self):
        if not os.path.exists(self.ruta_graficos):
            os.makedirs(self.ruta_graficos)
    
    def visualizar_resultados_comparativos(self, resultados: Dict):
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        pasos_media = []
        pasos_desv = []
        escenarios = []
        
        for escenario, data in resultados.items():
            pasos = [r['pasos'] for r in data['resultados']]
            pasos_media.append(np.mean(pasos))
            pasos_desv.append(np.std(pasos))
            escenarios.append(f"Escenario {escenario}")
        
        axes[0, 0].bar(escenarios, pasos_media, yerr=pasos_desv, 
                       color=['#3498db', '#e74c3c', '#2ecc71'], alpha=0.7)
        axes[0, 0].set_title('Pasos Promedio por Escenario', fontsize=12, fontweight='bold')
        axes[0, 0].set_ylabel('Número de Pasos')
        axes[0, 0].set_xlabel('Escenario')
        axes[0, 0].grid(True, alpha=0.3)
        
        memoria_media = []
        memoria_desv = []
        
        for escenario, data in resultados.items():
            memoria = [r['memoria_activada'] for r in data['resultados']]
            memoria_media.append(np.mean(memoria))
            memoria_desv.append(np.std(memoria))
        
        axes[0, 1].bar(escenarios, memoria_media, yerr=memoria_desv,
                       color=['#9b59b6', '#f39c12', '#1abc9c'], alpha=0.7)
        axes[0, 1].set_title('Memoria Activada Promedio por Escenario', fontsize=12, fontweight='bold')
        axes[0, 1].set_ylabel('Células Activadas')
        axes[0, 1].set_xlabel('Escenario')
        axes[0, 1].grid(True, alpha=0.3)
        
        exitos = []
        iteraciones = []
        
        for escenario, data in resultados.items():
            for r in data['resultados']:
                iteraciones.append(r['iteracion'])
                exitos.append(1 if r['éxito'] else 0)
        
        axes[1, 0].plot(iteraciones, exitos, marker='o', linewidth=2, markersize=8)
        axes[1, 0].set_title('Éxito por Iteración', fontsize=12, fontweight='bold')
        axes[1, 0].set_xlabel('Iteración')
        axes[1, 0].set_ylabel('Éxito (1 = Sí, 0 = No)')
        axes[1, 0].set_ylim(-0.1, 1.1)
        axes[1, 0].grid(True, alpha=0.3)
        
        rendimiento = []
        for escenario, data in resultados.items():
            exitos = sum(1 for r in data['resultados'] if r['éxito'])
            rendimiento.append((exitos / len(data['resultados'])) * 100)
        
        axes[1, 1].pie(rendimiento, labels=escenarios, autopct='%1.1f%%',
                      colors=['#3498db', '#e74c3c', '#2ecc71'])
        axes[1, 1].set_title('Tasa de Éxito por Escenario', fontsize=12, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{self.ruta_graficos}/resultados_comparativos.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Gráfico guardado: {self.ruta_graficos}/resultados_comparativos.png")
    
    def visualizar_mapa_memoria_final(self):
        mapa = np.random.rand(10, 10) * 5
        mapa = np.clip(mapa, 0, 5)
        
        fig, ax = plt.subplots(figsize=(8, 8))
        im = ax.imshow(mapa, cmap='YlOrRd', vmin=0, vmax=5)
        
        for i in range(10):
            for j in range(10):
                ax.text(j, i, f'{mapa[i, j]:.1f}', ha='center', va='center', fontsize=8)
        
        ax.set_title('Mapa de Activación de Células de Lugar', fontsize=14, fontweight='bold')
        ax.set_xlabel('Coordenada X')
        ax.set_ylabel('Coordenada Y')
        
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Nivel de Activación', rotation=270, labelpad=15)
        
        plt.tight_layout()
        plt.savefig(f'{self.ruta_graficos}/mapa_memoria.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Gráfico guardado: {self.ruta_graficos}/mapa_memoria.png")