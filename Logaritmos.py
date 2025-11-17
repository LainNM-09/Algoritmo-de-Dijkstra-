import heapq
from collections import defaultdict

class Grafo:
    def __init__(self):
        self.grafo = defaultdict(list)
    
    def agregar_arista(self, origen, destino, peso):
        """Agrega una arista al grafo"""
        self.grafo[origen].append((destino, peso))
    
    def dijkstra(self, inicio):
        """
        Implementación del algoritmo de Dijkstra
        Retorna un diccionario con las distancias mínimas desde el nodo inicio
        y otro con los caminos
        """
        # Obtener todos los nodos (incluyendo los que son solo destinos)
        todos_nodos = set(self.grafo.keys())
        for vecinos in self.grafo.values():
            for vecino, _ in vecinos:
                todos_nodos.add(vecino)
        
        # Inicializar distancias con infinito
        distancias = {nodo: float('inf') for nodo in todos_nodos}
        distancias[inicio] = 0
        
        # Diccionario para rastrear el camino
        previos = {nodo: None for nodo in todos_nodos}
        
        # Cola de prioridad: (distancia, nodo)
        cola_prioridad = [(0, inicio)]
        
        # Conjunto de nodos visitados
        visitados = set()
        
        while cola_prioridad:
            distancia_actual, nodo_actual = heapq.heappop(cola_prioridad)
            
            # Si ya visitamos este nodo, continuar
            if nodo_actual in visitados:
                continue
            
            visitados.add(nodo_actual)
            
            # Explorar vecinos
            for vecino, peso in self.grafo[nodo_actual]:
                distancia = distancia_actual + peso
                
                # Si encontramos un camino más corto
                if distancia < distancias[vecino]:
                    distancias[vecino] = distancia
                    previos[vecino] = nodo_actual
                    heapq.heappush(cola_prioridad, (distancia, vecino))
        
        return distancias, previos
    
    def obtener_camino(self, previos, inicio, destino):
        """Reconstruye el camino desde inicio hasta destino"""
        camino = []
        nodo_actual = destino
        
        while nodo_actual is not None:
            camino.append(nodo_actual)
            nodo_actual = previos[nodo_actual]
        
        camino.reverse()
        
        # Verificar que el camino comience en el inicio
        if camino[0] == inicio:
            return camino
        else:
            return []  # No hay camino


# Ejemplo de uso
if __name__ == "__main__":
    # Crear el grafo
    g = Grafo()
    
    # Agregar aristas (origen, destino, peso)
    g.agregar_arista('A', 'B', 4)
    g.agregar_arista('A', 'C', 2)
    g.agregar_arista('B', 'C', 1)
    g.agregar_arista('B', 'D', 5)
    g.agregar_arista('C', 'D', 8)
    g.agregar_arista('C', 'E', 10)
    g.agregar_arista('D', 'E', 2)
    g.agregar_arista('D', 'F', 6)
    g.agregar_arista('E', 'F', 3)
    
    # Ejecutar Dijkstra desde el nodo 'A'
    inicio = 'A'
    distancias, previos = g.dijkstra(inicio)
    
    print(f"Distancias más cortas desde '{inicio}':")
    for nodo, distancia in sorted(distancias.items()):
        print(f"  {inicio} -> {nodo}: {distancia}")
    
    print("\nCaminos:")
    for nodo in sorted(distancias.keys()):
        if nodo != inicio:
            camino = g.obtener_camino(previos, inicio, nodo)
            if camino:
                print(f"  {inicio} -> {nodo}: {' -> '.join(camino)}")