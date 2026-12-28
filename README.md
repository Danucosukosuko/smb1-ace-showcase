# SMB1 ACE Showcase

Ejecución de código arbitrario en **Super Mario Bros. (World)** de NES usando solo los dos mandos. El cartucho no se modifica: un fallo del nivel 1-2 hace que el procesador ejecute los botones como si fueran instrucciones, y a partir de ahí se escribe en la RAM un motor propio que representa una comedia de 13 minutos.

[![Vista previa: el juego, los dos mandos y la RAM en vivo](media/preview.gif)](media/smb1-ace-showcase-inputs-ram.mp4)

**[▶ Vídeo completo con los mandos y la RAM](media/smb1-ace-showcase-inputs-ram.mp4)** (14:49, 1080p60, con sonido). Enseña lo que se pulsa en cada mando y qué bytes cambian en los 2 KB de memoria. GitHub puede pedir que se descargue para verlo.

> **La puerta de entrada no es nuestra.** El fallo y la partida que llega hasta él son de **[Mikola Lysenko](https://github.com/mikolalysenko)**, publicados en [ratnes](https://github.com/mikolalysenko/ratnes) con licencia MIT. Este proyecto empieza donde su partida consigue el control. Más en [Créditos](#créditos).

| | | |
|---|---|---|
| ![Los botones ya son código](media/01-buttons-as-code.png) | ![El castillo](media/02-castle.png) | ![Pantallazo azul](media/03-blue-screen.png) |
| ![Nivel con scroll](media/04-sonic-level.png) | ![Huelga de goombas](media/05-goomba-strike.png) | ![Créditos](media/06-credits.png) |

## Películas

| Archivo | Contenido | Duración |
|---|---|---|
| [`smb1-ace-showcase.fm2`](movies/smb1-ace-showcase.fm2) | La demo principal, con todas las escenas | 14:25 |
| [`smb1-ace-showcase-short.fm2`](movies/smb1-ace-showcase-short.fm2) | Primera versión, corta | ~2 min |
| [`smb1-ace-snake.fm2`](movies/smb1-ace-snake.fm2) | Un Snake jugable: al acabar la película, Start y cruceta | 1:17 |

### Cómo verlas

1. Abre [FCEUX](https://fceux.com/) 2.6.6 y carga tu copia de *Super Mario Bros. (World)*. **La ROM no está incluida.** Sin la cabecera de 16 bytes, su MD5 es `8e3630186e35d477231bf8fd50e54cdd`. La versión europea no sirve.
2. `File > Movie > Play Movie…` y elige un `.fm2`.

Al terminar la demo principal, Start devuelve la consola al Mario original.

## Cómo funciona

### 1. La puerta de entrada (Mikola Lysenko)

El juego apunta lo que tiene que dibujar en una lista que empieza en `$0301` y tiene 63 bytes. En el 1-2, tres enemigos eliminados en el mismo frame, una moneda, el reloj y un ladrillo roto meten 86. Lo que sobra desencadena esto:

1. `$03EE`, el número de ladrillo golpeado, acaba valiendo `$47` cuando solo debería ser 0 o 1.
2. Los dos golpes siguientes escriben fuera de su sitio y dejan un valor imposible en `$1D`, el estado de Mario.
3. El juego usa ese estado para elegir a qué rutina saltar, lee más allá de la tabla y acaba ejecutando RAM.
4. Esos bytes cambian la tarea actual del juego (`$0772`) de 3 a 6, también fuera de su tabla. Desde entonces ejecuta `$06FC` una vez por frame.

`$06FC` y `$06FD` son donde el juego guarda los botones de los mandos 1 y 2, así que **el mando 1 es la instrucción y el mando 2 es la dirección**.

Este es un resumen. La explicación completa, con la traza instrucción a instrucción, está en [super-verification-bros](https://github.com/sadovsky/super-verification-bros).

### 2. De los botones a un programa

La partida de Lysenko se usa hasta la fila 3450 de la película. Desde ahí las pulsaciones son de este proyecto:

| Etapa | Frames | Qué hace |
|---|---:|---|
| Instrucciones a mano | 106 | `ASL`, `LSR`, `INC` y `DEC`, una por frame, van dando forma a un cargador de 19 bytes en `$0080` |
| Primer cargador | 118 | El mando 1 da un byte y el mando 2 dice dónde guardarlo. Escribe un segundo cargador en `$0094` |
| Segundo cargador | 404 | Recibe 2 bytes por frame y copia el motor en `$0487` |
| Motor | 47 904 | Los mandos pasan a ser un canal de datos |

### 3. El motor

Son 807 bytes de 6502 ([`kernel.asm`](src/engine/kernel.asm)). Cada frame lee los dos mandos, guarda los 2 bytes en un buffer circular (`$0300`-`$04FF`) y ejecuta las órdenes que encuentra:

| Orden | Efecto |
|---|---|
| `$01` / `$02` | Copiar o rellenar memoria de vídeo |
| `$03` | Escribir bytes en RAM o en registros |
| `$04` | Llamar a una rutina, propia o del juego |
| `$4x` | Dibujar una columna de nivel (con el módulo de scroll cargado) |
| `$80`-`$FF` | Esperar de 1 a 127 frames |

Además mueve hasta 16 actores con velocidad, gravedad y animación, escribe los diálogos letra a letra con voz y divide la pantalla para el scroll. Para sonar usa sus propias notas y también la rutina de sonido del juego.

En el PC, un pequeño lenguaje de guion en Python ([`script_engine.py`](src/engine/script_engine.py)) describe [las escenas](src/scenes/). El [compilador](src/engine/compiler.py) las convierte en bytes, decide en qué frame viaja cada uno y comprueba el resultado con un intérprete independiente.

### Límites

- **Los gráficos son los del cartucho.** Están en ROM y no se pueden cambiar: el personaje azul, el clip y el cursor son sprites existentes superpuestos o recoloreados.
- **2 bytes por frame** (unos 120 por segundo) para todo: texto, movimiento, música y código.
- **2 KB de RAM** y un máximo de 8 sprites por línea.

## Compilar

Hace falta Python 3 y la ROM en `rom/smb.nes` (o su ruta en la variable `SMB_ROM`). Las herramientas de prueba y vídeo están hechas para Windows. Todo lo generado va a `build/`.

```sh
pip install -r requirements.txt
python src/engine/compiler.py              # compila todas las escenas
python src/engine/build_movie.py           # escribe movies/smb1-ace-showcase.fm2
python src/snake/build_movie.py            # escribe movies/smb1-ace-snake.fm2
```

El resultado es idéntico byte a byte a las películas publicadas. Para probar una sola escena, o la demo entera, en FCEUX (con la variable `FCEUX` apuntando al ejecutable):

```sh
python src/engine/compiler.py scene_tech_support
python tools/verify/scene_test.py scene_tech_support
python tools/verify/verify_movie.py
```

## Estructura

| Carpeta | Contenido |
|---|---|
| `movies/` | Películas para FCEUX |
| `media/` | Vídeo e imágenes |
| `src/engine/` | Motor, ensamblador, lenguaje de guion y compilador |
| `src/scenes/` | Una escena por archivo |
| `src/snake/` | El Snake, su cargador y un simulador para probarlo sin emulador |
| `tools/` | Pruebas (`verify`), vídeo (`video`) y reproducción por lecturas de mando (`console`) |
| `console/` | Los datos que tendría que enviar una placa conectada a los puertos de mando |
| `third_party/ratnes/` | La película original de Lysenko y su licencia |

## Qué se ha comprobado

- **FCEUX 2.6.6:** la demo principal se reproduce entera, sin perder frames, y termina en la pantalla de título.
- **Mesen 2.1.1:** también llega al final, desde el encendido y con la RAM inicial al azar, entregando los datos por cada lectura del mando.
- **Mesen con el borrado de la memoria de sprites activado** (`enableOamDecay`): **el juego se cuelga en el desbordamiento**, antes de que empiece nuestro código. Partiendo de un punto ya pasado el fallo, la demo sí se completa.
- **Consola real: sin probar.** Por lo anterior, el fallo podría no funcionar en ella. Haría falta una NES NTSC y una placa que envíe [estos datos](console/smb1-ace-showcase-controller-reads.bin) (2 bytes por lectura).

## Créditos

- **[Mikola Lysenko](https://github.com/mikolalysenko)**: el fallo del 1-2 y la partida `mario-3416.fm2`, de [ratnes](https://github.com/mikolalysenko/ratnes). Las tres películas de este repositorio contienen sus pulsaciones hasta la fila 3450.
- Sus notas reconocen a su vez a **HappyLee** ([TASVideos #1715](https://tasvideos.org/1715M)) por la ruta de la primera parte del 1-1, a un autor sin identificar por la segunda y a **MrWint** ([smb-opt](https://github.com/MrWint/smb-opt)) por la búsqueda de la seta del 1-2.
- **[super-verification-bros](https://github.com/sadovsky/super-verification-bros)**: la explicación y la traza del fallo en las que se basa el resumen de arriba.
- **[Kan18/smb1](https://github.com/Kan18/smb1)**: documentación sobre la corrupción de memoria del juego.
- Motor, escenas y herramientas: Danucosukosuko, programados con Claude (Anthropic).

## Licencia

- El código de este repositorio se publica con licencia [MIT](LICENSE).
- `third_party/ratnes/mario-3416.fm2`, y las pulsaciones suyas incluidas en `movies/` y `console/`, son © 2026 Mikola Lysenko, con [su licencia MIT](third_party/ratnes/LICENSE).
- *Super Mario Bros.*, sus gráficos y su música pertenecen a Nintendo. Las demás marcas y personajes parodiados pertenecen a sus dueños. Nada de eso está cubierto por estas licencias. Proyecto de aficionado, sin relación con ninguno de ellos.
