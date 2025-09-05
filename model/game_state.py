"""
Modelo del estado del juego Salto de Ranas 3 en 3
Representa el tablero y las reglas del juego
"""

from typing import List, Tuple, Optional
from enum import Enum


class FrogType(Enum):
    """Tipos de ranas en el juego"""
    LEFT_FROG = "L"    # Rana que va hacia la derecha
    RIGHT_FROG = "R"   # Rana que va hacia la izquierda
    EMPTY = "."        # Espacio vacío


class GameState:
    """Representa el estado actual del juego"""
    
    def __init__(self, board_size: int = 7):
        """
        Inicializa el estado del juego
        
        Args:
            board_size: Tamaño del tablero (debe ser impar, por defecto 7)
        """
        if board_size % 2 == 0:
            raise ValueError("El tamaño del tablero debe ser impar")
        
        self.board_size = board_size
        self.board = self._create_initial_board()
        self.moves_count = 0
        self.game_over = False
        self.winner = None
    
    def _create_initial_board(self) -> List[FrogType]:
        """Crea el tablero inicial con 3 ranas de cada lado"""
        board = []
        frogs_per_side = (self.board_size - 1) // 2
        
        # Ranas izquierdas (van hacia la derecha)
        for _ in range(frogs_per_side):
            board.append(FrogType.LEFT_FROG)
        
        # Espacio vacío en el medio
        board.append(FrogType.EMPTY)
        
        # Ranas derechas (van hacia la izquierda)
        for _ in range(frogs_per_side):
            board.append(FrogType.RIGHT_FROG)
        
        return board
    
    def get_board(self) -> List[FrogType]:
        """Retorna una copia del tablero actual"""
        return self.board.copy()
    
    def get_empty_position(self) -> int:
        """Retorna la posición del espacio vacío"""
        return self.board.index(FrogType.EMPTY)
    
    def is_valid_move(self, from_pos: int, to_pos: int) -> bool:
        """
        Verifica si un movimiento es válido
        
        Args:
            from_pos: Posición de origen
            to_pos: Posición de destino
            
        Returns:
            True si el movimiento es válido
        """
        # Verificar límites
        if not (0 <= from_pos < self.board_size and 0 <= to_pos < self.board_size):
            return False
        
        # Verificar que la posición de origen no esté vacía
        if self.board[from_pos] == FrogType.EMPTY:
            return False
        
        # Verificar que la posición de destino esté vacía
        if self.board[to_pos] != FrogType.EMPTY:
            return False
        
        frog = self.board[from_pos]
        
        # Verificar dirección del movimiento según el tipo de rana
        if frog == FrogType.LEFT_FROG:
            # Las ranas izquierdas solo pueden moverse hacia la derecha
            if to_pos <= from_pos:
                return False
        elif frog == FrogType.RIGHT_FROG:
            # Las ranas derechas solo pueden moverse hacia la izquierda
            if to_pos >= from_pos:
                return False
        
        # Verificar distancia del movimiento
        distance = abs(to_pos - from_pos)
        if distance == 1:
            # Movimiento simple (un espacio)
            return True
        elif distance == 2:
            # Salto sobre otra rana
            middle_pos = (from_pos + to_pos) // 2
            return self.board[middle_pos] != FrogType.EMPTY
        else:
            # Distancia inválida
            return False
    
    def make_move(self, from_pos: int, to_pos: int) -> bool:
        """
        Realiza un movimiento en el tablero
        
        Args:
            from_pos: Posición de origen
            to_pos: Posición de destino
            
        Returns:
            True si el movimiento fue exitoso
        """
        if not self.is_valid_move(from_pos, to_pos):
            return False
        
        # Realizar el movimiento
        self.board[to_pos] = self.board[from_pos]
        self.board[from_pos] = FrogType.EMPTY
        self.moves_count += 1
        
        # Verificar si el juego terminó
        self._check_game_over()
        
        return True
    
    def _check_game_over(self):
        """Verifica si el juego ha terminado"""
        frogs_per_side = (self.board_size - 1) // 2
        
        # Verificar si todas las ranas izquierdas están en la derecha
        left_frogs_in_right = all(
            self.board[i] == FrogType.LEFT_FROG 
            for i in range(self.board_size - frogs_per_side, self.board_size)
        )
        
        # Verificar si todas las ranas derechas están en la izquierda
        right_frogs_in_left = all(
            self.board[i] == FrogType.RIGHT_FROG 
            for i in range(frogs_per_side)
        )
        
        if left_frogs_in_right and right_frogs_in_left:
            self.game_over = True
            self.winner = "Jugador"  # Por ahora siempre es el jugador
    
    def is_game_over(self) -> bool:
        """Retorna True si el juego ha terminado"""
        return self.game_over
    
    def get_possible_moves(self) -> List[Tuple[int, int]]:
        """
        Retorna una lista de todos los movimientos posibles
        
        Returns:
            Lista de tuplas (from_pos, to_pos) con movimientos válidos
        """
        moves = []
        empty_pos = self.get_empty_position()
        
        # Verificar movimientos desde cada posición
        for i in range(self.board_size):
            if self.is_valid_move(i, empty_pos):
                moves.append((i, empty_pos))
        
        return moves
    
    def get_heuristic_value(self) -> int:
        """
        Calcula el valor heurístico del estado actual
        Menor valor = mejor estado (más cerca de la solución)
        
        Returns:
            Valor heurístico del estado
        """
        frogs_per_side = (self.board_size - 1) // 2
        heuristic = 0
        
        # Contar ranas izquierdas que no están en su posición objetivo
        for i in range(self.board_size - frogs_per_side, self.board_size):
            if self.board[i] != FrogType.LEFT_FROG:
                heuristic += 1
        
        # Contar ranas derechas que no están en su posición objetivo
        for i in range(frogs_per_side):
            if self.board[i] != FrogType.RIGHT_FROG:
                heuristic += 1
        
        # Penalizar por ranas que están muy lejos de su objetivo
        for i, frog in enumerate(self.board):
            if frog == FrogType.LEFT_FROG:
                # Las ranas izquierdas quieren estar en las posiciones finales (derecha)
                target_start = self.board_size - frogs_per_side
                if i < target_start:
                    heuristic += (target_start - i) * 2
            elif frog == FrogType.RIGHT_FROG:
                # Las ranas derechas quieren estar en las posiciones iniciales (izquierda)
                if i >= frogs_per_side:
                    heuristic += (i - frogs_per_side + 1) * 2
        
        return heuristic
    
    def copy(self) -> 'GameState':
        """Crea una copia del estado actual"""
        new_state = GameState(self.board_size)
        new_state.board = self.board.copy()
        new_state.moves_count = self.moves_count
        new_state.game_over = self.game_over
        new_state.winner = self.winner
        return new_state
    
    def __str__(self) -> str:
        """Representación string del tablero"""
        return "".join(frog.value for frog in self.board)
    
    def __repr__(self) -> str:
        """Representación detallada del estado"""
        return f"GameState(board='{self}', moves={self.moves_count}, game_over={self.game_over})"
