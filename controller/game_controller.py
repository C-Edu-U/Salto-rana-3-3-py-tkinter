"""
Controlador del juego Salto de Ranas 3 en 3
Maneja la lógica de interacción entre la vista y el modelo
"""

import tkinter as tk
from typing import Optional
from model.game_state import GameState, FrogType
from view.game_view import GameView
from utils.ai_solver import AISolver


class GameController:
    """Controlador principal del juego"""
    
    def __init__(self, root: tk.Tk):
        """
        Inicializa el controlador del juego
        
        Args:
            root: Ventana principal de tkinter
        """
        self.root = root
        self.game_state = GameState()
        self.view = GameView(root)
        self.ai_solver = AISolver()
        
        # Estado de la interfaz
        self.selected_cell: Optional[int] = None
        self.ai_solution: Optional[list] = None
        self.current_ai_move = 0
        
        # Configurar callbacks
        self._setup_callbacks()
        
        # Inicializar la vista
        self._update_view()
    
    def _setup_callbacks(self):
        """Configura los callbacks entre la vista y el controlador"""
        self.view.set_callbacks(
            on_cell_click=self._on_cell_click,
            on_new_game=self._on_new_game,
            on_ai_solve=self._on_ai_solve,
            on_ai_hint=self._on_ai_hint
        )
    
    def _on_cell_click(self, position: int):
        """
        Maneja el clic en una celda del tablero
        
        Args:
            position: Posición de la celda clickeada
        """
        if self.game_state.is_game_over():
            return
        
        board = self.game_state.get_board()
        
        # Si no hay celda seleccionada
        if self.selected_cell is None:
            # Solo permitir seleccionar ranas (no espacios vacíos)
            if board[position] != FrogType.EMPTY:
                self.selected_cell = position
                self.view.set_selected_cell(position)
                self._update_view()
        else:
            # Hay una celda seleccionada
            if position == self.selected_cell:
                # Deseleccionar si se hace clic en la misma celda
                self.selected_cell = None
                self.view.set_selected_cell(None)
                self._update_view()
            else:
                # Intentar hacer el movimiento
                if self._try_move(self.selected_cell, position):
                    # Movimiento exitoso
                    self.selected_cell = None
                    self.view.set_selected_cell(None)
                    self._update_view()
                    
                    # Verificar si el juego terminó
                    if self.game_state.is_game_over():
                        self.view.show_message(
                            "¡Felicidades!", 
                            f"¡Has completado el juego en {self.game_state.moves_count} movimientos!",
                            "info"
                        )
                else:
                    # Movimiento inválido
                    self.view.show_message(
                        "Movimiento inválido", 
                        "No puedes mover la rana a esa posición. Verifica las reglas del juego.",
                        "warning"
                    )
    
    def _try_move(self, from_pos: int, to_pos: int) -> bool:
        """
        Intenta realizar un movimiento
        
        Args:
            from_pos: Posición de origen
            to_pos: Posición de destino
            
        Returns:
            True si el movimiento fue exitoso
        """
        return self.game_state.make_move(from_pos, to_pos)
    
    def _on_new_game(self):
        """Maneja el inicio de un nuevo juego"""
        self.game_state = GameState()
        self.selected_cell = None
        self.ai_solution = None
        self.current_ai_move = 0
        self.view.set_selected_cell(None)
        self.view.enable_controls()
        self._update_view()
        self.view.show_message("Nuevo Juego", "¡Nuevo juego iniciado!", "info")
    
    def _on_ai_solve(self):
        """Maneja la resolución automática del juego con IA"""
        if self.game_state.is_game_over():
            self.view.show_message("Juego terminado", "El juego ya está resuelto!", "info")
            return
        
        self.view.show_message(
            "Resolución con IA", 
            "La IA está calculando la solución... Esto puede tomar unos segundos.",
            "info"
        )
        self._solve_with_ai()
    
    def _on_ai_hint(self):
        """Maneja la solicitud de pista de IA"""
        if self.game_state.is_game_over():
            self.view.show_message("Juego terminado", "El juego ya está resuelto!", "info")
            return
        
        hint = self.ai_solver.get_hint(self.game_state)
        self.view.show_message("Pista de IA", hint, "info")
    
    def _update_view(self):
        """Actualiza la vista con el estado actual del juego"""
        self.view.update_board(self.game_state)
        self.view.update_info(self.game_state)
    
    def _solve_with_ai(self):
        """
        Resuelve el juego automáticamente usando IA
        """
        # Deshabilitar controles durante la resolución
        self.view.disable_controls()
        
        # Intentar resolver con A*
        solution = self.ai_solver.solve_astar(self.game_state)
        
        if solution is None:
            # Si A* falla, intentar con BFS
            solution = self.ai_solver.solve_bfs(self.game_state)
        
        if solution is None:
            # Si ambos fallan, intentar con DFS
            solution = self.ai_solver.solve_dfs(self.game_state)
        
        if solution is None:
            self.view.show_message(
                "Error de IA", 
                "No se pudo encontrar una solución en el tiempo límite.",
                "error"
            )
            self.view.enable_controls()
            return
        
        # Guardar la solución y ejecutarla paso a paso
        self.ai_solution = solution
        self.current_ai_move = 0
        self._execute_ai_move()
    
    def _execute_ai_move(self):
        """Ejecuta el siguiente movimiento de la IA"""
        if (self.ai_solution is None or 
            self.current_ai_move >= len(self.ai_solution) or 
            self.game_state.is_game_over()):
            
            # Resolución completada
            stats = self.ai_solver.get_statistics()
            self.view.show_message(
                "Resolución completada", 
                f"¡La IA resolvió el juego en {len(self.ai_solution)} movimientos!\n\n"
                f"Estadísticas:\n"
                f"• Nodos explorados: {stats['nodes_explored']}\n"
                f"• Tiempo: {stats['elapsed_time']:.2f} segundos\n"
                f"• Nodos/segundo: {stats['nodes_per_second']:.0f}",
                "info"
            )
            self.view.enable_controls()
            return
        
        # Ejecutar el siguiente movimiento
        move = self.ai_solution[self.current_ai_move]
        from_pos, to_pos = move
        
        # Resaltar el movimiento
        self.view.highlight_move(from_pos, to_pos, 500)
        
        # Ejecutar el movimiento después del resaltado
        self.root.after(600, lambda: self._perform_ai_move(from_pos, to_pos))
    
    def _perform_ai_move(self, from_pos: int, to_pos: int):
        """Realiza un movimiento de la IA"""
        if self.game_state.make_move(from_pos, to_pos):
            self.current_ai_move += 1
            self._update_view()
            
            # Continuar con el siguiente movimiento
            self.root.after(1000, self._execute_ai_move)
        else:
            # Error en el movimiento
            self.view.show_message("Error de IA", "Error al ejecutar movimiento de IA", "error")
            self.view.enable_controls()
    
    def _get_ai_hint(self):
        """
        Obtiene una pista de IA para el siguiente movimiento
        TODO: Implementar sistema de pistas
        """
        # TODO: Implementar sistema de pistas
        # Por ahora, mostrar movimientos posibles
        possible_moves = self.game_state.get_possible_moves()
        
        if not possible_moves:
            self.view.show_message(
                "Sin movimientos", 
                "No hay movimientos posibles disponibles.",
                "warning"
            )
        else:
            moves_text = "Movimientos posibles:\n"
            for from_pos, to_pos in possible_moves:
                moves_text += f"• Mover desde posición {from_pos} a posición {to_pos}\n"
            
            self.view.show_message("Pista", moves_text, "info")
    
    def get_game_state(self) -> GameState:
        """Retorna el estado actual del juego"""
        return self.game_state
    
    def get_view(self) -> GameView:
        """Retorna la vista del juego"""
        return self.view
