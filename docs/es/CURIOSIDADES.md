# Curiosidades

## Hallazgos

Lo que ha salido al desmontar el cartucho, con la prueba al lado. Lo que no
está cerrado está en [Preguntas abiertas](CURIOSIDADES.html).

### Lo que mata no es la altura a la que caes: es la altura desde la que caíste

No hay daño por caída ni altura mínima en ninguna parte. Lo que hay es un byte:
0xE13A, que se escribe **en el momento de pulsar el botón** (0x6DAA).

Normalmente es la Y desde la que saltaste más dieciséis —dieciséis puntos más
abajo en la pantalla, que saltando desde el suelo es el suelo mismo—. Pero si
saltas estando encima de una de las dos tablas centrales de los surtidores, con
la X entre 0x48 y 0x9F, es la altura de esa tabla, sin sumarle nada.

De ahí en adelante hay dos comprobaciones contra ese byte. Andando, 0x6960 te
mata si tu Y menos 0x11 ha llegado a él; aterrizando en una tabla, 0x656C hace
lo mismo con 0x10. Así que el mismo aterrizaje es inofensivo o mortal según
desde dónde empezara el salto, y saltar desde una tabla alta deja el suelo a
una distancia que mata.

### No lleva la marca oculta de Konami

Muchos cartuchos de la casa esconden al final de la ROM su número de catálogo y el título en katakana; lo descubrió **Manuel Pazos** ([@ManuelPazosMSX](https://twitter.com/ManuelPazosMSX)). Este no: el último byte con contenido está en 0x7C3C, y detrás solo hay 963 bytes de relleno 0xFF. Y no es que esté en otro sitio: se rastrearon las 16.384 posiciones con un buscador que sí la encuentra en los cartuchos de la serie que la llevan.

### El mundo son sesenta y cuatro bytes

Ni un mapa ni un generador: dos tablas de treinta y dos bytes, en 0x5C32 y
0x5C52, indexadas por **SCENE módulo 32**. Una dice con qué obstáculos fijos se
construye la pantalla y la otra qué se mueve en ella.

    5C32  03 82 20 04 88 00 01 20 41 10 C0 00 88 40 88 20
          01 04 50 80 50 40 10 20 10 82 00 05 41 88 01 50

    5C52  80 A0 08 08 08 0C 80 0C 10 08 60 08 00 80 18 02
          10 08 48 A0 40 C0 08 09 08 00 01 10 58 10 18 40

El SCENE, en 0xE054, es un contador pelado que sube o baja de uno en uno y, al
pasar de 255, cae a **56** (0x43F2) —no a 0, y no a 1—. Por el otro lado se
queda en 1 y te da la vuelta. Pasadas treinta y dos pantallas el parque se
repite; lo que no se repite es el número de fase, que retoca la pareja antes de
usarla.

### La liana son nueve dibujos, no una animación

No hay interpolación, ni péndulo, ni trigonometría. 0x555B es una tabla de
nueve punteros, y cada uno es un dibujito: tile, tile, y luego 0xFE, 0xFD o
0xFC para bajar una fila —una columna a la izquierda, la misma, o una a la
derecha— y 0xFF para terminar. Ese es el balanceo entero.

![Los nueve dibujos de la liana](../imagenes/liana.png)

El contador de fase va de 0 a 15, y del 9 en adelante se niega y se lee hacia
atrás (0x60D9), así que nueve dibujos hacen la ida y la vuelta. Se pintan dos
lianas por pantalla, doce columnas más allá una de otra, con dos contadores que
corren a ritmos distintos —cada 8 y cada 10 fotogramas—, y por eso no van nunca
a la vez.

Y detrás del 0xFF de cada dibujo van **tres bytes más**: la Y y las dos X del
cabo. Es el único sitio donde el juego sabe dónde acaba la cuerda, y es contra
lo que se comprueban tus manos (0x6C3C).

### La liana está dibujada a caballo de dos bancos de tiles, a propósito

En el modo gráfico 2 la pantalla son tres tercios y cada uno tiene sus propios
patrones. La liana cuelga desde la fila 6 y llega a la 12, así que cruza la
costura entre el primer tercio y el de en medio — y el cartucho carga sus tiles
en consecuencia: el **remate de arriba** de una liana son los tiles 0xB0-0xB6,
copiados al primer tercio (0x594C), y todo lo que va de la fila 8 hacia abajo
son los tiles 0x60-0x9B, copiados al de en medio (0x5940). Ninguno de los dos
juegos existe en el otro banco.

Eso no se ve jugando; sale de poner las direcciones del cargador al lado de los
números de tile de los dibujos.

### Los créditos están dentro del cartucho, en tiles corrientes

En 0x447E, a la vista, con el código de tile siendo el ASCII de la letra:

    ALL STAGE CLEAR
    PROGRAM  A.H  Y.I
    SOUND  Y.O
    CG  R.S  C.K

Se pintan en un solo sitio: 0x445B, cuando el contador de fase da la vuelta de
99 a 00. La lista de distribución que va delante (0x4468) tiene seis entradas
—una raya de 18 tiles en la fila 5, el ALL STAGE CLEAR en la 6, otra raya en la
7, y las tres líneas de créditos en las filas 16, 17 y 18—.

Ni un nombre completo: solo iniciales, y en el cartucho no hay más firma que el
KONAMI 1984 del título y del pie del marcador.

### Dos bytes que son una nota y un puntero a la vez

El reproductor de sonido tiene una tabla de periodos de nota en 0x7960 —diez
bytes— y, pegada detrás, una tabla de 34 punteros a pista en 0x796A. Las dos se
solapan a propósito: la undécima y la duodécima nota, los periodos 60 y 56, son
los bytes `3C 38`, y esos mismos dos bytes son **la entrada 0 de la tabla de
punteros**, que se lee como la dirección 0x383C.

La entrada 0 no se pide nunca —los números de sonido empiezan en 1—, así que no
rompe nada. Se ahorran dos bytes.

### Un sonido que ocupa un byte

El sonido 6 se pide cada vez que la abeja se va de la pantalla y cada vez que
dejas una pantalla, y lo único que hace es callar el canal de efectos: es la
única manera de parar el zumbido de la abeja, que se repite con un 0xFE.

Su pista es el único byte 0xFF de **0x79DB** — que no es una pista: es el 0xFF
con el que acaba el canal A de la fanfarria. Nueve de las 34 entradas de la
tabla apuntan a ese byte: el sonido 6 y los canales que no usa cada sonido de
tres canales.

### La tabla del surtidor lleva su propia altura

Los dieciocho bloques del surtidor (0x5701) son diecinueve bytes cada uno: 6×3
tiles de dibujo, y luego un byte que no se dibuja — la altura a la que queda la
tabla, de 0x52 abajo a 0x32 arriba, de dos en dos.

0x60B7 pinta el bloque y devuelve ese byte, y 0x604B guarda los cuatro en
0xE148-0xE14B. Cuando el jugador aterriza, 0x650E compara su Y contra esos
cuatro números. El dibujo y la física salen de los mismos diecinueve bytes, así
que no se pueden desajustar.

### El rótulo del título se va destapando columna a columna

El logotipo ATHLETIC LAND no es una imagen que se suba entera. Son 34 tiles,
del 0x40 al 0x61, que el descompresor desempaqueta una vez, y luego a 0x47CB se
le llama una vez por fotograma y cada llamada coloca **una columna**: dos
tiles, en las filas 5 y 6, en la columna 8 más las que ya hayan entrado.

![El rótulo del título, reconstruido del cartucho](../imagenes/logo.png)

Diecisiete llamadas dibujan el logotipo, y el contador sigue hasta 52: las
llamadas de la diecisiete en adelante pintan el KONAMI 1984 de debajo y luego
avisan de que ya no queda nada.

### Lo que sobra dentro del cartucho

Cosas que están y no se usan. Ninguna es una suposición: todas se han buscado.

- **Seis entradas a cero** en la tabla de estados del jugador (0x66C2). Los
  estados 9 a 14 son `0000`, y saltar ahí reiniciaría la máquina. Ninguna
  instrucción escribe un 9 a 14 en 0xE138.
- **Cinco bytes de código que no llama nadie**, en 0x4523: pondrían A en el
  registro 7 del VDP —el borde— y remandarían los ocho registros. Está justo
  delante de la rutina que hace lo mismo sin tocar el borde, y no lo alcanza
  nada.
- **Seis bytes** en 0x77F8, entre el último patrón de tile y el código del
  sonido.
- **962 bytes de 0xFF** desde 0x7C3E hasta el final: el relleno hasta los 16
  KB, y 0xFF en vez de 0x00.

## Preguntas abiertas

Cada byte del cartucho está asignado, el listado devuelve el original byte a
byte y sus 296 etiquetas tienen nombre. Eso no quiere decir que se entienda
todo. Esta página dice qué significan las cifras y qué sigue sin saberse.

### 199 destinos de salto siguen llamándose por su dirección

El listado tiene 296 etiquetas bautizadas y 199 que siguen siendo `L_XXXX`.
Esas 199 son **destinos de saltos dentro de una rutina** —el otro lado de un
`jr nz`, el final de un bucle—, y ninguna es el destino de un `call`: hay un
test que se pone rojo si una rutina a la que se llega con `call` se queda sin
nombre.

O sea que ahí no hay nada sin identificar; lo que falta es un buen nombre para
cada rama. Quien siga tiene un trabajo claro y mecánico esperándole.

### Seis estados que no existen

La tabla de estados del jugador (0x66C2) tiene diecisiete entradas y seis de
ellas son `0000`: los estados 9 a 14. Saltar ahí ejecutaría lo que haya en la
dirección cero y reiniciaría la máquina.

Ninguna instrucción trazada escribe un 9 a 14 en 0xE138, y los estados que sí
se escriben son del 0 al 8, el 15 y el 16. La lectura que encaja es que la
tabla se dejó con un hueco para que el 15 y el 16 conservaran su número, pero
**eso es una lectura, no una medida**: lo demostrado es que no se usan nunca.

### Cinco bytes de código que no llama nadie

0x4523 pone el registro 7 del VDP —el color del borde— con lo que traiga A y
luego remanda los ocho registros. Está bien formado, son tres instrucciones, y
en el cartucho no lo alcanza nada: se declaró como punto de entrada a mano, con
esa nota, porque si no el trazador no lo vería jamás.

Para qué era no se puede saber del binario.

### Algunos nombres salen de los dibujos, no del código

A los obstáculos se les puso nombre reconstruyendo la memoria de vídeo y
mirando el resultado (`tools/graficos.py`), lo cual es firme para las formas
pero no para las intenciones. A las cosas redondas de ocho patas que se
descuelgan de arriba este listado las llama arañas **por lo que parecen**; el
código solo las llama un patrón de sprite.

Con la misma prudencia: los nombres que el listado le da a las dos mitades de
la banda de arriba de la pantalla son internos, y lo que enseñan las imágenes
es una copa de hojas con un tronco a cada lado, en dos formas.

### La reconstrucción no está cotejada contra una captura

Todas las imágenes de esta web salen de repetir las copias y las llamadas de
dibujo del propio cartucho. Eso caza un rango mal etiquetado —saldría ruido—,
pero no se ha comparado píxel a píxel con una foto del juego corriendo.

Dos cosas faltan de ella a sabiendas: los sprites salen en blanco sobre negro,
porque el color de un sprite del MSX1 no está en su patrón sino en el registro
de atributos que el juego escribe en marcha; y las imágenes son las piezas que
pintan las rutinas, no pantallas enteras con sus obstáculos colocados.

Lo que sí se midió es lo que se le dice al VDP: los ocho registros se leyeron
en el emulador con el juego corriendo, y son los ocho bytes de 0x4545.

### El otro volcado

Hay un segundo volcado de este juego, de otra compilación: sha256
`ed5b214fdf7272a509f0fcb0496550cf766fff3b2c39cfc9ba37609da8f3447e`, también de
16384 bytes, que se diferencia de este en 14823. **No** está desensamblado
aquí, y nada de esta web dice nada de él.

### Qué respalda cada cifra, y qué no

- **Reensambla byte a byte.** El listado publicado ensambla y el sha256 es el
  del cartucho.
- **Ni un byte sin explicar.** Los 16384 repartidos en 7.448 de código
  alcanzados por el trazador y 8.936 dentro de rangos declarados, cada uno con
  la instrucción que lo lee anotada al lado.
- **Ninguna zona de datos se lee como código.** Es una comprobación aparte del
  reensamblado, que no puede cazar eso: si unos dibujos se leen como
  instrucciones, los bytes no cambian.
- **Ningún punto de entrada cae dentro de una zona de datos.** Sembrar el
  trazador con una dirección mal deducida inflaría la cobertura sin que saltara
  ninguna alarma.

Lo que el 100 % **no** quiere decir: que se sepa para qué sirve cada byte.
Quiere decir que cada byte está dentro de un rango con nombre, y que ese nombre
sale de leer la instrucción que lo consume. Los casos de las secciones de
arriba son la excepción, y por eso están escritos.

Los comentarios del listado están verificados por muestreo, no línea a línea.

### Cuatro avisos para quien siga

**Un periodo no es una velocidad.** El código dice fotogramas por paso —8, 9,
10, 11 para las fases, 256 para un tramo del reloj—; cuánto dura eso depende de
si la máquina interrumpe cincuenta o sesenta veces por segundo, y las dos cosas
se confunden con facilidad.

**Escribir en 0xE054 no repinta nada.** El SCENE solo se lee al montar una
pantalla, y lo único que monta una es el estado 17 (0x43F9), por 0x5A64 y
0x5AE3. Para recorrer el parque en el emulador hay que dejar que el juego
cambie de pantalla por su cuenta.

**Muestrear el contador de programa desde el encendido miente.** Antes de que
la BIOS mapee el cartucho, en la página 1 está la ROM del BASIC, y un muestreo
arrancado demasiado pronto devuelve direcciones del rango de este cartucho que
no son este cartucho. Todo lo que se mida hay que armarlo desde INIT (0x4077),
nunca desde el reset.

**Buscar punteros a lo bruto miente.** Una racha de bytes repetidos parece un
puntero, y leer un operando desde la mitad de una instrucción da direcciones
verosímiles que no existen. Toda pista salida de ahí se confirma contra el
listado; por eso las herramientas de este repositorio solo recorren principios
de instrucción.
