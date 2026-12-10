# Proyecto Final de Programación

Juego de plataformas en 2D hecho con Python y Pygame.
Ejecutable en /dist
Ejecutable hecho con la lib pyinstaller

## Módulos del programa

Listado de todos los módulos del proyecto (excluyendo `venv/`).

### Raíz

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `main` | `main.py` | Punto de entrada y bucle principal del juego. |
| `engine` | `engine.py` | Registro de hitboxes y detección de colisiones. |
| `sys_config` | `sys_config.py` | Constantes y configuración global (pantalla, física, jugador). |

### `animations`

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `__init__` | `animations/__init__.py` | Inicializador del paquete. |
| `player_animation` | `animations/player_animation.py` | Carga de sprites y animación del jugador (idle, caminar, correr, saltar). |

### `handler/events`

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `actions` | `handler/events/actions.py` | Acciones del juego: pausa, pantalla completa y salir. |
| `combinations` | `handler/events/combinations.py` | Utilidad para detectar combinaciones de teclas. |
| `manage` | `handler/events/manage.py` | Lectura y gestión central de eventos de teclado, ratón y menús. |

### `menus`

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `main.menu` | `menus/main/menu.py` | Menú principal. |
| `map.menu` | `menus/map/menu.py` | Menú de selección de mapas. |
| `pause.menu` | `menus/pause/menu.py` | Menú de pausa. |
| `restart.menu` | `menus/restart/menu.py` | Menú de reinicio. |
| `finish_level.menu` | `menus/finish_level/menu.py` | Menú de nivel completado. |

### `physics`

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `physics` | `physics/physics.py` | Integración de gravedad y movimiento vertical. |

### `player`

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `gen_player` | `player/gen_player.py` | Generación y dibujo del jugador junto con su animación. |
| `movement.movement` | `player/movement/movement.py` | Movimiento horizontal y dash. |
| `player` | `player/player.py` | Estado, física, colisiones y dibujo del jugador. |

### `resources`

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `colors` | `resources/colors.py` | Constantes de colores usadas en todo el juego. |

### `structures`

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `back` | `structures/back.py` | Fondo del mapa (imagen o color). |
| `custom` | `structures/custom.py` | Estructuras personalizadas definidas en JSON (ladrillos, pinturas, etc.). |
| `end_door` | `structures/end_door.py` | Puerta de fin de nivel. |
| `enemy` | `structures/enemy.py` | Enemigos: generación, física, dibujo y hitboxes (no integrado actualmente). |
| `floor` | `structures/floor.py` | Pisos y plataformas cargados desde el JSON del mapa. |
| `ground` | `structures/ground.py` | Suelo/base de la pantalla. |
| `lava` | `structures/lava.py` | Lava que sube con el tiempo y sus colisiones. |

### `tools`

| Módulo | Ruta | Descripción |
| --- | --- | --- |
| `json` | `tools/json.py` | Utilidad para leer archivos JSON y la configuración por defecto. |
