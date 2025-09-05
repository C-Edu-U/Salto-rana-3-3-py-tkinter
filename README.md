# 🐸 Salto de Ranas 3 en 3 - Demo de IA

Un juego clásico de lógica implementado con Python y tkinter, que demuestra diferentes algoritmos de búsqueda heurística en inteligencia artificial.

## 🎯 Descripción del Juego

El "Salto de Ranas 3 en 3" es un juego de lógica donde tienes:
- 3 ranas verdes (L) que van hacia la derecha
- 3 ranas azules (R) que van hacia la izquierda
- 1 espacio vacío en el medio

**Objetivo**: Intercambiar las posiciones de las ranas, de modo que las ranas verdes estén a la derecha y las ranas azules a la izquierda.

## 🎮 Reglas del Juego

1. **Movimiento simple**: Una rana puede moverse al espacio vacío adyacente
2. **Salto**: Una rana puede saltar sobre otra rana si hay un espacio vacío al otro lado
3. **Dirección**: Las ranas verdes solo pueden moverse hacia la derecha, las azules hacia la izquierda

## 🏗️ Arquitectura del Proyecto

El proyecto sigue el patrón **MVC (Model-View-Controller)**:

```
├── model/              # Lógica del juego
│   ├── __init__.py
│   └── game_state.py   # Estado del juego y reglas
├── view/               # Interfaz gráfica
│   ├── __init__.py
│   └── game_view.py    # Interfaz con tkinter
├── controller/         # Control de eventos
│   ├── __init__.py
│   └── game_controller.py  # Manejo de interacciones
├── utils/              # Utilidades y algoritmos de IA
│   ├── __init__.py
│   └── ai_solver.py    # Algoritmos de búsqueda
├── main.py             # Punto de entrada
└── README.md           # Este archivo
```

## 🤖 Algoritmos de IA Implementados

### 1. **A* (A-Star)**
- Algoritmo de búsqueda heurística óptimo
- Usa función de evaluación f(n) = g(n) + h(n)
- Encuentra la solución óptima en el menor número de movimientos

### 2. **BFS (Búsqueda en Amplitud)**
- Explora todos los nodos a la misma profundidad antes de avanzar
- Garantiza encontrar la solución con el menor número de movimientos
- Puede ser más lento que A* para problemas complejos

### 3. **DFS (Búsqueda en Profundidad)**
- Explora un camino hasta el final antes de retroceder
- Más eficiente en memoria que BFS
- No garantiza la solución óptima

### 4. **Heurísticas Implementadas**
- **Heurística básica**: Cuenta ranas en posiciones incorrectas
- **Distancia de Manhattan**: Calcula distancia mínima al objetivo
- **Heurística de bloqueo**: Penaliza ranas que bloquean a otras

## 🚀 Instalación y Ejecución

### Requisitos
- Python 3.7 o superior
- tkinter (incluido con Python)

### Ejecución
```bash
# Navegar al directorio del proyecto
cd "Salto de ranas 3 en 3"

# Ejecutar el juego
python main.py
```

## 🎮 Cómo Jugar

1. **Inicio**: El juego comienza con las ranas en posiciones iniciales
2. **Selección**: Haz clic en una rana para seleccionarla
3. **Movimiento**: Haz clic en el espacio vacío para mover la rana
4. **Pistas**: Usa el botón "Pista IA" para obtener sugerencias
5. **Resolución automática**: Usa "Resolver con IA" para ver la solución completa

## 🔧 Características Técnicas

### Funcionalidades de IA
- **Resolución automática**: Encuentra la solución óptima
- **Sistema de pistas**: Sugiere el mejor movimiento
- **Múltiples algoritmos**: A*, BFS, DFS con fallback
- **Estadísticas**: Muestra nodos explorados y tiempo de ejecución

### Interfaz de Usuario
- **Visualización clara**: Ranas con colores distintivos
- **Feedback visual**: Resaltado de movimientos
- **Información en tiempo real**: Contador de movimientos y estado
- **Controles intuitivos**: Interfaz fácil de usar

## 📊 Análisis de Rendimiento

El juego permite analizar el rendimiento de diferentes algoritmos:

- **A***: Generalmente el más eficiente para este problema
- **BFS**: Garantiza solución óptima pero puede ser más lento
- **DFS**: Más rápido en algunos casos pero no garantiza optimalidad

## 🎓 Propósito Educativo

Este proyecto demuestra:
- **Algoritmos de búsqueda**: Implementación práctica de A*, BFS, DFS
- **Heurísticas**: Diferentes estrategias de evaluación
- **Arquitectura de software**: Patrón MVC
- **Interfaz gráfica**: Desarrollo con tkinter
- **Optimización**: Comparación de rendimiento entre algoritmos

## 🔮 Posibles Mejoras

- [ ] Implementar más heurísticas avanzadas
- [ ] Agregar diferentes niveles de dificultad
- [ ] Implementar aprendizaje por refuerzo
- [ ] Agregar animaciones más fluidas
- [ ] Implementar guardado de partidas
- [ ] Agregar modo multijugador

## 📝 Notas Técnicas

- El juego está optimizado para tableros de 7 posiciones (3 ranas por lado)
- Los algoritmos tienen límites de tiempo y profundidad para evitar bucles infinitos
- La interfaz es responsive y maneja errores graciosamente

## 👨‍💻 Autor

Proyecto desarrollado para demostrar capacidades de inteligencia artificial en juegos de lógica.

---

¡Disfruta explorando las capacidades de la IA en este clásico juego de lógica! 🐸✨
