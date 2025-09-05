"""
Vista del juego Salto de Ranas 3 en 3
Interfaz gráfica usando tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable, Optional
from model.game_state import GameState, FrogType


class GameView:
    """Vista principal del juego usando tkinter"""
    
    def __init__(self, root: tk.Tk):
        """
        Inicializa la vista del juego
        
        Args:
            root: Ventana principal de tkinter
        """
        self.root = root
        self.root.title("Salto de Ranas 3 en 3")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        
        # Callbacks para el controlador
        self.on_cell_click: Optional[Callable[[int], None]] = None
        self.on_new_game: Optional[Callable[[], None]] = None
        self.on_ai_solve: Optional[Callable[[], None]] = None
        self.on_ai_hint: Optional[Callable[[], None]] = None
        
        # Estado de la interfaz
        self.selected_cell: Optional[int] = None
        self.cell_buttons: List[tk.Button] = []
        
        self._create_widgets()
        self._setup_styles()
    
    def _create_widgets(self):
        """Crea todos los widgets de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título
        title_label = ttk.Label(
            main_frame, 
            text="🐸 Salto de Ranas 3 en 3 🐸", 
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Frame del tablero
        board_frame = ttk.LabelFrame(main_frame, text="Tablero", padding="10")
        board_frame.grid(row=1, column=0, columnspan=3, pady=(0, 20))
        
        # Crear botones del tablero
        self._create_board_buttons(board_frame)
        
        # Frame de información
        info_frame = ttk.LabelFrame(main_frame, text="Información", padding="10")
        info_frame.grid(row=2, column=0, columnspan=3, pady=(0, 20), sticky=(tk.W, tk.E))
        
        # Información del juego
        self.moves_label = ttk.Label(info_frame, text="Movimientos: 0")
        self.moves_label.grid(row=0, column=0, sticky=tk.W)
        
        self.status_label = ttk.Label(info_frame, text="Estado: En juego")
        self.status_label.grid(row=0, column=1, sticky=tk.W, padx=(20, 0))
        
        # Frame de controles
        controls_frame = ttk.Frame(main_frame)
        controls_frame.grid(row=3, column=0, columnspan=3, pady=(0, 20))
        
        # Botones de control
        self.new_game_btn = ttk.Button(
            controls_frame, 
            text="Nuevo Juego", 
            command=self._on_new_game_click
        )
        self.new_game_btn.grid(row=0, column=0, padx=(0, 10))
        
        self.ai_hint_btn = ttk.Button(
            controls_frame, 
            text="Pista IA", 
            command=self._on_ai_hint_click
        )
        self.ai_hint_btn.grid(row=0, column=1, padx=(0, 10))
        
        self.ai_solve_btn = ttk.Button(
            controls_frame, 
            text="Resolver con IA", 
            command=self._on_ai_solve_click
        )
        self.ai_solve_btn.grid(row=0, column=2, padx=(0, 10))
        
        # Frame de instrucciones
        instructions_frame = ttk.LabelFrame(main_frame, text="Instrucciones", padding="10")
        instructions_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        instructions_text = (
            "🎯 Objetivo: Intercambiar las posiciones de las ranas\n"
            "🐸 Las ranas verdes (L) van hacia la derecha\n"
            "🐸 Las ranas azules (R) van hacia la izquierda\n"
            "📝 Haz clic en una rana y luego en el espacio vacío para moverla\n"
            "🦘 Puedes saltar sobre una rana si hay un espacio vacío al otro lado"
        )
        
        instructions_label = ttk.Label(
            instructions_frame, 
            text=instructions_text, 
            justify=tk.LEFT
        )
        instructions_label.grid(row=0, column=0, sticky=tk.W)
    
    def _create_board_buttons(self, parent):
        """Crea los botones del tablero"""
        self.cell_buttons = []
        
        for i in range(7):  # Tablero de 7 posiciones
            btn = tk.Button(
                parent,
                text="",
                width=6,
                height=3,
                font=("Arial", 14, "bold"),
                command=lambda pos=i: self._on_cell_click(pos)
            )
            btn.grid(row=0, column=i, padx=2)
            self.cell_buttons.append(btn)
    
    def _setup_styles(self):
        """Configura los estilos de la interfaz"""
        # Configurar colores para los botones
        self.root.option_add('*Button.activeBackground', '#e0e0e0')
    
    def _on_cell_click(self, position: int):
        """Maneja el clic en una celda del tablero"""
        if self.on_cell_click:
            self.on_cell_click(position)
    
    def _on_new_game_click(self):
        """Maneja el clic en el botón de nuevo juego"""
        if self.on_new_game:
            self.on_new_game()
    
    def _on_ai_hint_click(self):
        """Maneja el clic en el botón de pista IA"""
        if self.on_ai_hint:
            self.on_ai_hint()
    
    def _on_ai_solve_click(self):
        """Maneja el clic en el botón de resolver con IA"""
        if self.on_ai_solve:
            self.on_ai_solve()
    
    def update_board(self, game_state: GameState):
        """
        Actualiza la visualización del tablero
        
        Args:
            game_state: Estado actual del juego
        """
        board = game_state.get_board()
        
        for i, frog_type in enumerate(board):
            btn = self.cell_buttons[i]
            
            if frog_type == FrogType.LEFT_FROG:
                btn.config(text="🐸", bg="#90EE90", fg="darkgreen")
            elif frog_type == FrogType.RIGHT_FROG:
                btn.config(text="🐸", bg="#87CEEB", fg="darkblue")
            else:  # EMPTY
                btn.config(text="", bg="#F0F0F0", fg="black")
            
            # Resaltar celda seleccionada
            if i == self.selected_cell:
                btn.config(relief=tk.SUNKEN, bd=3)
            else:
                btn.config(relief=tk.RAISED, bd=1)
    
    def update_info(self, game_state: GameState):
        """
        Actualiza la información del juego
        
        Args:
            game_state: Estado actual del juego
        """
        self.moves_label.config(text=f"Movimientos: {game_state.moves_count}")
        
        if game_state.is_game_over():
            self.status_label.config(text="Estado: ¡Ganaste! 🎉")
            messagebox.showinfo("¡Felicidades!", "¡Has completado el juego!")
        else:
            self.status_label.config(text="Estado: En juego")
    
    def set_selected_cell(self, position: Optional[int]):
        """
        Establece la celda seleccionada
        
        Args:
            position: Posición de la celda seleccionada (None para deseleccionar)
        """
        self.selected_cell = position
    
    def show_message(self, title: str, message: str, message_type: str = "info"):
        """
        Muestra un mensaje al usuario
        
        Args:
            title: Título del mensaje
            message: Contenido del mensaje
            message_type: Tipo de mensaje ("info", "warning", "error")
        """
        if message_type == "info":
            messagebox.showinfo(title, message)
        elif message_type == "warning":
            messagebox.showwarning(title, message)
        elif message_type == "error":
            messagebox.showerror(title, message)
    
    def highlight_move(self, from_pos: int, to_pos: int, duration: int = 1000):
        """
        Resalta un movimiento en el tablero
        
        Args:
            from_pos: Posición de origen
            to_pos: Posición de destino
            duration: Duración del resaltado en milisegundos
        """
        # Resaltar posición de origen
        self.cell_buttons[from_pos].config(bg="yellow")
        
        # Resaltar posición de destino
        self.cell_buttons[to_pos].config(bg="orange")
        
        # Programar la restauración del color
        self.root.after(duration, self._restore_colors)
    
    def _restore_colors(self):
        """Restaura los colores originales de los botones"""
        # Esta función será llamada después del resaltado
        pass
    
    def disable_controls(self):
        """Deshabilita los controles durante la resolución automática"""
        self.new_game_btn.config(state=tk.DISABLED)
        self.ai_hint_btn.config(state=tk.DISABLED)
        self.ai_solve_btn.config(state=tk.DISABLED)
        
        for btn in self.cell_buttons:
            btn.config(state=tk.DISABLED)
    
    def enable_controls(self):
        """Habilita los controles"""
        self.new_game_btn.config(state=tk.NORMAL)
        self.ai_hint_btn.config(state=tk.NORMAL)
        self.ai_solve_btn.config(state=tk.NORMAL)
        
        for btn in self.cell_buttons:
            btn.config(state=tk.NORMAL)
    
    def set_callbacks(self, 
                     on_cell_click: Callable[[int], None] = None,
                     on_new_game: Callable[[], None] = None,
                     on_ai_solve: Callable[[], None] = None,
                     on_ai_hint: Callable[[], None] = None):
        """
        Establece los callbacks para la comunicación con el controlador
        
        Args:
            on_cell_click: Callback para clic en celda
            on_new_game: Callback para nuevo juego
            on_ai_solve: Callback para resolver con IA
            on_ai_hint: Callback para pista de IA
        """
        self.on_cell_click = on_cell_click
        self.on_new_game = on_new_game
        self.on_ai_solve = on_ai_solve
        self.on_ai_hint = on_ai_hint
