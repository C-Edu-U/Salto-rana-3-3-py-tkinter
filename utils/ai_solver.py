"""
Algoritmos de IA para resolver el juego Salto de Ranas 3 en 3
Implementa diferentes estrategias de búsqueda heurística
"""

import heapq
import time
from typing import List, Tuple, Optional, Set, Dict
from model.game_state import GameState


class Node:
    """Nodo para el algoritmo de búsqueda"""
    
    def __init__(self, state: GameState, parent: Optional['Node'] = None, 
                 move: Optional[Tuple[int, int]] = None, g_cost: int = 0):
        """
        Inicializa un nodo
        
        Args:
            state: Estado del juego
            parent: Nodo padre
            move: Movimiento que llevó a este estado
            g_cost: Costo real desde el inicio
        """
        self.state = state
        self.parent = parent
        self.move = move
        self.g_cost = g_cost
        self.h_cost = state.get_heuristic_value()
        self.f_cost = self.g_cost + self.h_cost
    
    def __lt__(self, other):
        """Comparación para la cola de prioridad"""
        return self.f_cost < other.f_cost
    
    def get_path(self) -> List[Tuple[int, int]]:
        """Retorna el camino desde la raíz hasta este nodo"""
        path = []
        current = self
        while current.parent is not None:
            path.append(current.move)
            current = current.parent
        return list(reversed(path))


class AISolver:
    """Solver de IA para el juego de ranas"""
    
    def __init__(self, max_depth: int = 50, max_time: float = 10.0):
        """
        Inicializa el solver de IA
        
        Args:
            max_depth: Profundidad máxima de búsqueda
            max_time: Tiempo máximo de búsqueda en segundos
        """
        self.max_depth = max_depth
        self.max_time = max_time
        self.nodes_explored = 0
        self.start_time = 0
    
    def solve_astar(self, initial_state: GameState) -> Optional[List[Tuple[int, int]]]:
        """
        Resuelve el juego usando el algoritmo A*
        
        Args:
            initial_state: Estado inicial del juego
            
        Returns:
            Lista de movimientos para resolver el juego, o None si no se encuentra solución
        """
        self.nodes_explored = 0
        self.start_time = time.time()
        
        # Verificar si ya está resuelto
        if initial_state.is_game_over():
            return []
        
        # Inicializar estructuras de búsqueda
        open_list = [Node(initial_state)]
        closed_set: Set[str] = set()
        visited_states: Dict[str, int] = {}
        
        while open_list and (time.time() - self.start_time) < self.max_time:
            # Obtener el nodo con menor f_cost
            current_node = heapq.heappop(open_list)
            current_state_str = str(current_node.state)
            
            # Verificar si ya visitamos este estado con mejor costo
            if current_state_str in visited_states:
                if visited_states[current_state_str] <= current_node.g_cost:
                    continue
            
            visited_states[current_state_str] = current_node.g_cost
            closed_set.add(current_state_str)
            self.nodes_explored += 1
            
            # Verificar si hemos encontrado la solución
            if current_node.state.is_game_over():
                return current_node.get_path()
            
            # Verificar límite de profundidad
            if current_node.g_cost >= self.max_depth:
                continue
            
            # Expandir nodos hijos
            for move in current_node.state.get_possible_moves():
                child_state = current_node.state.copy()
                if child_state.make_move(move[0], move[1]):
                    child_state_str = str(child_state)
                    
                    # Evitar ciclos
                    if child_state_str not in closed_set:
                        child_node = Node(
                            child_state, 
                            current_node, 
                            move, 
                            current_node.g_cost + 1
                        )
                        heapq.heappush(open_list, child_node)
        
        return None  # No se encontró solución
    
    def solve_bfs(self, initial_state: GameState) -> Optional[List[Tuple[int, int]]]:
        """
        Resuelve el juego usando búsqueda en amplitud (BFS)
        
        Args:
            initial_state: Estado inicial del juego
            
        Returns:
            Lista de movimientos para resolver el juego, o None si no se encuentra solución
        """
        self.nodes_explored = 0
        self.start_time = time.time()
        
        # Verificar si ya está resuelto
        if initial_state.is_game_over():
            return []
        
        # Inicializar cola y conjunto de visitados
        queue = [Node(initial_state)]
        visited: Set[str] = set()
        
        while queue and (time.time() - self.start_time) < self.max_time:
            current_node = queue.pop(0)
            current_state_str = str(current_node.state)
            
            # Evitar estados ya visitados
            if current_state_str in visited:
                continue
            
            visited.add(current_state_str)
            self.nodes_explored += 1
            
            # Verificar si hemos encontrado la solución
            if current_node.state.is_game_over():
                return current_node.get_path()
            
            # Verificar límite de profundidad
            if current_node.g_cost >= self.max_depth:
                continue
            
            # Expandir nodos hijos
            for move in current_node.state.get_possible_moves():
                child_state = current_node.state.copy()
                if child_state.make_move(move[0], move[1]):
                    child_state_str = str(child_state)
                    
                    if child_state_str not in visited:
                        child_node = Node(
                            child_state, 
                            current_node, 
                            move, 
                            current_node.g_cost + 1
                        )
                        queue.append(child_node)
        
        return None  # No se encontró solución
    
    def solve_dfs(self, initial_state: GameState) -> Optional[List[Tuple[int, int]]]:
        """
        Resuelve el juego usando búsqueda en profundidad (DFS)
        
        Args:
            initial_state: Estado inicial del juego
            
        Returns:
            Lista de movimientos para resolver el juego, o None si no se encuentra solución
        """
        self.nodes_explored = 0
        self.start_time = time.time()
        
        # Verificar si ya está resuelto
        if initial_state.is_game_over():
            return []
        
        # Usar recursión con memoización
        visited: Set[str] = set()
        
        def dfs_recursive(node: Node, depth: int) -> Optional[List[Tuple[int, int]]]:
            if (time.time() - self.start_time) >= self.max_time or depth >= self.max_depth:
                return None
            
            current_state_str = str(node.state)
            if current_state_str in visited:
                return None
            
            visited.add(current_state_str)
            self.nodes_explored += 1
            
            # Verificar si hemos encontrado la solución
            if node.state.is_game_over():
                return node.get_path()
            
            # Expandir nodos hijos
            for move in node.state.get_possible_moves():
                child_state = node.state.copy()
                if child_state.make_move(move[0], move[1]):
                    child_node = Node(child_state, node, move, node.g_cost + 1)
                    result = dfs_recursive(child_node, depth + 1)
                    if result is not None:
                        return result
            
            return None
        
        initial_node = Node(initial_state)
        return dfs_recursive(initial_node, 0)
    
    def get_best_move(self, current_state: GameState) -> Optional[Tuple[int, int]]:
        """
        Obtiene el mejor movimiento para el estado actual
        
        Args:
            current_state: Estado actual del juego
            
        Returns:
            El mejor movimiento (from_pos, to_pos) o None si no hay movimientos
        """
        possible_moves = current_state.get_possible_moves()
        
        if not possible_moves:
            return None
        
        best_move = None
        best_heuristic = float('inf')
        
        # Evaluar cada movimiento posible
        for move in possible_moves:
            test_state = current_state.copy()
            if test_state.make_move(move[0], move[1]):
                heuristic = test_state.get_heuristic_value()
                if heuristic < best_heuristic:
                    best_heuristic = heuristic
                    best_move = move
        
        return best_move
    
    def get_hint(self, current_state: GameState) -> str:
        """
        Obtiene una pista para el jugador
        
        Args:
            current_state: Estado actual del juego
            
        Returns:
            Mensaje de pista
        """
        best_move = self.get_best_move(current_state)
        
        if best_move is None:
            return "No hay movimientos disponibles."
        
        from_pos, to_pos = best_move
        distance = abs(to_pos - from_pos)
        
        if distance == 1:
            return f"Intenta mover la rana desde la posición {from_pos} a la posición {to_pos} (movimiento simple)."
        else:
            return f"Intenta mover la rana desde la posición {from_pos} a la posición {to_pos} (salto sobre otra rana)."
    
    def get_statistics(self) -> Dict[str, any]:
        """
        Retorna estadísticas de la última búsqueda
        
        Returns:
            Diccionario con estadísticas
        """
        elapsed_time = time.time() - self.start_time
        return {
            "nodes_explored": self.nodes_explored,
            "elapsed_time": elapsed_time,
            "nodes_per_second": self.nodes_explored / elapsed_time if elapsed_time > 0 else 0
        }


class HeuristicAnalyzer:
    """Analizador de diferentes heurísticas"""
    
    @staticmethod
    def manhattan_distance_heuristic(state: GameState) -> int:
        """
        Heurística basada en distancia de Manhattan
        
        Args:
            state: Estado del juego
            
        Returns:
            Valor heurístico
        """
        frogs_per_side = (state.board_size - 1) // 2
        heuristic = 0
        
        for i, frog in enumerate(state.board):
            if frog == state.FrogType.LEFT_FROG:
                # Las ranas izquierdas quieren estar en las posiciones finales
                target_start = state.board_size - frogs_per_side
                if i < target_start:
                    heuristic += target_start - i
            elif frog == state.FrogType.RIGHT_FROG:
                # Las ranas derechas quieren estar en las posiciones iniciales
                if i >= frogs_per_side:
                    heuristic += i - frogs_per_side + 1
        
        return heuristic
    
    @staticmethod
    def blocking_heuristic(state: GameState) -> int:
        """
        Heurística que penaliza ranas que bloquean a otras
        
        Args:
            state: Estado del juego
            
        Returns:
            Valor heurístico
        """
        frogs_per_side = (state.board_size - 1) // 2
        heuristic = 0
        
        # Contar ranas que están en posiciones incorrectas
        for i, frog in enumerate(state.board):
            if frog == state.FrogType.LEFT_FROG:
                target_start = state.board_size - frogs_per_side
                if i < target_start:
                    heuristic += 1
            elif frog == state.FrogType.RIGHT_FROG:
                if i >= frogs_per_side:
                    heuristic += 1
        
        # Penalizar por ranas que bloquean el camino de otras
        for i in range(state.board_size - 1):
            if (state.board[i] == state.FrogType.LEFT_FROG and 
                state.board[i + 1] == state.FrogType.RIGHT_FROG):
                heuristic += 2  # Penalización por bloqueo mutuo
        
        return heuristic
