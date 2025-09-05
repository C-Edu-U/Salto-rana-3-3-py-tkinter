#!/usr/bin/env python3
"""
Juego Salto de Ranas 3 en 3
Un juego clásico de lógica con interfaz gráfica y capacidades de IA

Autor: Proyecto de Inteligencia Artificial
Fecha: 2024
"""

import tkinter as tk
import sys
import os

# Agregar el directorio raíz al path para importaciones
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from controller.game_controller import GameController


def main():
    """Función principal del juego"""
    try:
        # Crear la ventana principal
        root = tk.Tk()
        
        # Configurar la ventana
        root.title("🐸 Salto de Ranas 3 en 3 - IA Demo 🐸")
        root.geometry("900x700")
        root.resizable(False, False)
        
        # Centrar la ventana en la pantalla
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (900 // 2)
        y = (root.winfo_screenheight() // 2) - (700 // 2)
        root.geometry(f"900x700+{x}+{y}")
        
        # Crear el controlador del juego
        controller = GameController(root)
        
        # Mostrar mensaje de bienvenida
        controller.get_view().show_message(
            "¡Bienvenido!",
            "🐸 ¡Bienvenido al juego Salto de Ranas 3 en 3! 🐸\n\n"
            "🎯 Objetivo: Intercambiar las posiciones de las ranas\n"
            "🐸 Las ranas verdes (L) van hacia la derecha\n"
            "🐸 Las ranas azules (R) van hacia la izquierda\n"
            "📝 Haz clic en una rana y luego en el espacio vacío para moverla\n"
            "🦘 Puedes saltar sobre una rana si hay un espacio vacío al otro lado\n\n"
            "¡Usa los botones de IA para obtener pistas o resolver automáticamente!",
            "info"
        )
        
        # Iniciar el bucle principal
        root.mainloop()
        
    except Exception as e:
        print(f"Error al ejecutar el juego: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
