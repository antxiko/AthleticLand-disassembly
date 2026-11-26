# Por dentro

## Empezar

### Lo que hace falta

`pasmo` y `z80dasm` para ensamblar y desensamblar, y Python 3 para las
herramientas. No hay más dependencias.

El cartucho no se distribuye con este repositorio: hace falta tu propia copia,
con el nombre `athletic.rom` en la raíz del proyecto. Son 16384 bytes exactos
con este sha256:

    7bd280ae4147a5bf5676b15fde310a8106887786c78873344d97a1cd81285485

Con otro volcado el listado no reensamblará. `make comprueba` lo dice en una
línea.

### Las órdenes

```sh
make          # traza, genera el listado y lo comprueba todo
make verify   # ensambla el listado y compara el sha256 con el cartucho
make sanity   # lo que el reensamblado no puede cazar
make test     # los 17 tests del listado, que no necesitan el cartucho
make web      # las imágenes y estas páginas
```

`make` falla si el listado deja de reproducir el cartucho byte a byte, si el
trazador se mete en una zona declarada como datos, si un punto de entrada cae
dentro de una, o si queda un byte de los 16384 sin dueño.

### La prueba que decide

Un desensamblado es fiable si al ensamblarlo vuelve a salir el original. Eso es
`make verify`:

    ensamblado : 16384 bytes  7bd280ae...81285485
    original   : 16384 bytes  7bd280ae...81285485
    OK: reproducible byte a byte

### La segunda prueba

Un listado puede reensamblar perfecto y estar mal: si unos dibujos se leen como
instrucciones, los bytes no cambian —solo cambia lo que se dice de ellos—.
`make sanity` cruza los rangos de datos contra el trazado y termina con el
reparto:

      codigo trazado              7448   45.46 %
      datos identificados         8936   54.54 %
      sin explicar                   0    0.00 %
      ==========================================
      explicado                  16384  100.00 %

### La tercera prueba, la de los gráficos

Ninguna de las dos anteriores caza una tabla de tiles leída con un byte de
desfase: los bytes siguen ensamblando y el rango sigue declarado. Así que los
gráficos se comprueban dibujándolos. `tools/graficos.py` reconstruye la memoria
de vídeo repitiendo las copias del propio cartucho —en el mismo orden, a las
mismas direcciones, con sus espejos por bits y sus sustituciones de color— y
`tools/imagenes_web.py` repite encima las llamadas concretas que pintan cada
cosa. De ahí salen todas las imágenes de esta web: el rótulo del título, los
decorados, los nueve dibujos de la liana, los dieciocho bloques del surtidor,
los tiles y los sprites. Un rango mal etiquetado saldría ruido.

### Sin el cartucho

El trabajo está en `src/athletic.asm` y en las notas: 6.882 líneas con 296
rutinas y tablas bautizadas, 348 comentarios anclados a su dirección y 166
rangos de datos con su explicación al lado. Los 17 tests corren sin el binario.

### Cómo está organizado

El listado **no se toca a mano**: se genera, y lo gobiernan tres ficheros.

| | |
|---|---|
| `src/athletic.entries` | los puntos de entrada: por dónde empieza el trazado |
| `src/athletic.nocode` | las zonas que NO son código, y cómo se sabe |
| `src/athletic.notes` | los nombres, los comentarios y los rangos de datos |

De ahí sale `src/athletic.asm`. Cada nota está anclada a su dirección, así que
sobrevive a un retrazado.

El `.entries` tiene 48 puntos de entrada porque el cartucho declara **uno
solo** —la BIOS lee la cabecera "AB" y llama a 0x4077— y todo lo demás se
alcanza por caminos que ningún trazador estático puede seguir: el gancho de
interrupción (0x4038), que es donde corre el juego entero, y las cinco tablas
del despachador, que 0x40A9 lee de detrás de su propio `call`, declaradas una a
una con la instrucción que las alcanza anotada al lado.

Lleva además una directiva propia, `!skip 0x5F65 6`: el motor de decorados coge
seis bytes de parámetros que van **detrás** de su `call`, así que el trazador
tiene que saltárselos en vez de ejecutarlos. Esos 19 bloques de seis bytes
salen del trazado como datos, y cada uno está declarado en las notas.

El `.nocode` es corto —5 rangos— y son las cinco tablas del despachador, por
las que el trazador se metería de largo.

### Cómo salen los bloques de datos

Cada rango de datos declarado en el `.notes` sale como un bloque aparte: su
cabecera diciendo para qué sirve, su etiqueta y el volcado alineado a su primer
byte, de modo que se ve de un golpe dónde acaba una tabla y empieza la
siguiente. Una línea opcional le da al bloque la anchura de fila de su
estructura real, y eso es lo que hace legibles las tablas en el propio listado:

| | |
|---|---|
| `F 0x48CE 8` | los 48 glifos de la fuente, un glifo por fila |
| `F 0x7608 8` | los patrones de los tiles, un patrón por fila |
| `F 0x6B8A 4` | las catorce poses del jugador, los cuatro patrones de cada una en su fila |
| `F 0x6C06 5` | las poses de muerte, de cinco patrones |
| `F 0x5AAF 4` | atributos de sprite, un registro —Y, X, patrón, color— por fila |
| `F 0x5701 19` | los dieciocho bloques del surtidor: 6×3 tiles y la altura de la tabla, un bloque por fila |
| `F 0x700D 6` y `F 0x707C 3` | bloques de tiles a su anchura de verdad, seis y tres columnas |
| `F 0x5E54 3,1` | los tres tiles de la piedra en la primera fila y el 0xFF de fin en la suya |
| `F 0x4149 w1` | una tabla de punteros como `defw`, uno por fila |
| `F 0x445E w3` | los seis bytes de parámetros de una llamada al motor: tres palabras, que es lo que son |

Y cuando un puntero cae en un bloque que tiene nombre, ese nombre se escribe al
lado: las veinte entradas de la tabla de estados salen con su
`-> ESTADO_00_ARRANCA`, `-> ESTADO_01_LOGO` y así, y las seis que valen 0x0000
se ven por lo que son.

### Las herramientas

En `tools/`, cada una con su cabecera:

| | |
|---|---|
| `z80trace.py` | sigue el flujo desde los puntos de entrada, saltándose los parámetros en línea |
| `mkasm.py` | monta el listado con las notas ancladas |
| `presupuesto.py` | el reparto de los 16384 bytes, y lo que queda sin dueño |
| `refs.py` | qué instrucciones apuntan a un rango, sin inventar punteros |
| `quien_apunta.py` | para cada hueco, quién lo lee desde código trazado |
| `graficos.py` | reconstruye la memoria de vídeo como la carga el cartucho, y la dibuja |
| `imagenes_web.py` | las imágenes de esta web, cada una una rutina repetida |
| `check_datos_como_codigo.py` | ningún rango declarado como datos puede salir como código |
| `check_entradas.py` | ningún punto de entrada puede caer dentro de uno |
| `omsx_*.tcl` | los arneses de openMSX con los que se midió quién lee qué |

## El cartucho

16384 bytes. Sin cargador y sin bloques: el MSX mapea el cartucho en
0x4000-0x7FFF —la página 1— y ese es el mapa de memoria entero, sin solapes:
ninguna dirección significa dos cosas distintas en dos momentos distintos.

### Por dónde entra

Los dieciséis primeros bytes son la cabecera que lee la BIOS:

    41 42 77 40 00 00 00 00 00 00 00 00 00 00 00 00
    'A' 'B'  \_ INIT = 0x4077

Las dos letras marcan un cartucho ejecutable; de los cuatro vectores solo está
puesto INIT —STATEMENT, DEVICE y TEXT, los de BASIC, van a cero—.

### Lo que hace el arranque

INIT (0x4077), por orden:

- `di`, modo de interrupción 1 y la pila en 0xE400;
- borra 0xE000-0xE3FF de un `ldir` (0x407D), que es donde va a vivir todo el
  estado;
- escribe `jp 0x4038` en el gancho H.KEYI, 0xFD9A —primero el byte 0xC3 y luego
  la dirección (0x408A-0x4094)—;
- echa el candado de 0xE005 mientras prepara el VDP y el PSG (0x44FD) y carga
  la fuente (0x4626);
- suelta el candado, `ei`, y se cae en el `jr $` de 0x40A7.

Esos dos bytes son el programa principal. **El juego entero corre dentro de la
interrupción**, cincuenta o sesenta veces por segundo, y el programa ya no
vuelve.

### El candado

Como el juego es la interrupción, un fotograma que se pase de tiempo se
reentraría a sí mismo. 0xE005 lo impide: el gancho (0x4038) lee el estado del
VDP para bajar la petición, toca el sonido —siempre, antes que nada— y solo
entonces mira el candado. Si está echado, eso es todo lo que hace esa
interrupción (0x4067): la música sigue y al fotograma que aún corre no se le
toca.

### Dónde vive el estado

Todo lo que el juego guarda cabe en el kilobyte que empieza en 0xE000, con la
pila encima, en 0xE400.

| | |
|---|---|
| 0xE000 / 0xE001 | el estado del juego, 0 a 19, y su subestado |
| 0xE002 | las opciones: teclado, dos jugadores, partida en marcha, de quién es el turno |
| 0xE005 | el candado: la interrupción está dentro |
| 0xE008 / 0xE009 | lo pulsado el fotograma pasado y este, en formato de joystick |
| 0xE010-0xE02D | los tres canales de sonido, diez bytes cada uno |
| 0xE038-0xE03F | la copia de los ocho registros del VDP |
| 0xE040-0xE048 | el récord y los puntos de los dos jugadores, en BCD |
| 0xE050-0xE06F | el jugador en juego: vidas, fase, SCENE, tiempo, sentido… |
| 0xE080-0xE09F | la copia del otro jugador, que se intercambia en cada turno |
| 0xE0B0-0xE12F | los 32 atributos de sprite, que suben enteros cada fotograma |
| 0xE130-0xE14F | los contadores y las fases de las lianas y los surtidores |
| 0xE134-0xE13C | el jugador: Y, X, pose, hacia dónde mira, su estado |
| 0xE150-0xE155 | los seis bytes de parámetros que el motor de decorados copia de la ROM |
| 0xE156 / 0xE158 | los obstáculos fijos de esta pantalla y los que se mueven |
| 0xE18C-0xE1AE | las X de los obstáculos y lo que vale cada uno |
| 0xE200-0xE205 | el salto: qué arco, en qué sentido, cuántos fotogramas |

### La pantalla: los colores abajo y los patrones arriba

El VDP se programa con una tabla de ocho bytes en 0x4545, que se copia a 0xE038
y se manda registro a registro (0x4528):

| registro | valor | lo que dice |
|---|---|---|
| 0 | 0x02 | modo gráfico 2 |
| 1 | 0xE2 | 16 KB, pantalla encendida, interrupciones, sprites de 16×16 |
| 2 | 0x0E | la tabla de nombres en 0x3800 |
| 3 | 0x7F | **la tabla de colores en 0x0000** |
| 4 | 0x07 | **la tabla de patrones en 0x2000** |
| 5 | 0x76 | los atributos de sprite en 0x3B00 |
| 6 | 0x03 | los patrones de sprite en 0x1800 |
| 7 | 0xE1 | el borde |

Los colores abajo y los patrones arriba es justo al revés del reparto
habitual, y es la razón de que todas las direcciones de este listado parezcan
descolocadas si se leen esperando el otro.

En este modo la pantalla son **tres tercios**, cada uno con su banco de
patrones y de colores, y el juego lo aprovecha: la fuente se carga una vez y se
copia a los otros dos tercios (0x4583 y 0x4594), mientras que los tiles del
decorado se cargan solo en el tercio donde se van a dibujar. La liana es el
caso más claro: su fila de arriba se dibuja con los tiles 0xB0-0xB6, que están
en el **primer** tercio, y todo lo de abajo con los 0x60-0x9B, que están en el
**de en medio**.

### Cómo están guardados los dibujos

Tres maneras, y cada una para lo que le va:

- **Comprimido**, solo para los dos logotipos. El descompresor es 0x4BB3, 37
  bytes: un cero termina, un byte por debajo de 0x80 repite el siguiente esas
  veces, y un byte de 0x80 en adelante copia esos bytes tal cual. Lleva la
  dirección de destino delante de los datos. Descomprime el logotipo ATHLETIC
  LAND (0x47FB) y el KONAMI grande (0x4BD8), y nada más.
- **Tal cual**, para todo lo que es un patrón: los 48 glifos de la fuente, los
  tiles y los 64 sprites van a la memoria de vídeo de una copia seguida
  (0x454D).
- **Un motorcito**, 0x5F65, para las distribuciones: en vez de guardar una
  pantalla de números de tile, guarda una lista de cuentas —copia n, o rellena
  n posiciones con un solo tile— y los tiles que hay que usar. Diecinueve
  llamadas, y cuatro de ellas escriben la tabla de **colores** en vez de la de
  nombres.

Dos de las llamadas más pequeñas, repetidas aquí: la tira de hierba de la fila
15 (0x5E71) y la tierra de las filas 16 a 19 (0x5CEA). Entre las dos, doce
bytes de parámetros y dos listas cortas.

![La tira de hierba de la fila 15](../imagenes/hierba.png)

![La tierra de las filas 16 a 19](../imagenes/tierra.png)

Las mitades que miran a la izquierda no están guardadas. 0x5A4B le da la vuelta
a los bits de un tile y 0x5A09 hace lo mismo cruzando las dos mitades de un
sprite de 16×16, y las dos corren al cargar: el cartucho lleva 23 sprites y en
la memoria de vídeo hay 46.

### El reparto completo

Ni un byte sin dueño: 7.448 de código alcanzados por el trazador y 8.936 de
datos, cada uno dentro de un rango declarado con la instrucción que lo lee
anotada al lado.

| | |
|---|---|
| 0x4000-0x4010 | la cabecera |
| 0x4010-0x4038 | las primitivas del VDP, y cuatro 0xFF de relleno |
| 0x4038-0x4077 | la interrupción |
| 0x4077-0x4149 | INIT, el bucle principal de dos bytes, el despachador, los mandos y un paso del juego |
| 0x4149-0x4171 | la tabla de veinte estados |
| 0x4171-0x4468 | los veinte estados: título, menú, demo, partida, muerte, game over, fase superada, cambio de pantalla |
| 0x4468-0x44C8 | los créditos, en tiles |
| 0x44C8-0x4626 | partida nueva, arranque del VDP y del PSG, las rutinas de copia y la cortinilla |
| 0x4626-0x4795 | la carga de la fuente, los puntos, las vidas extra, el récord, el marcador y las vidas |
| 0x4795-0x47FB | la pantalla del título y sus columnas |
| 0x47FB-0x48CE | el logotipo ATHLETIC LAND, comprimido |
| 0x48CE-0x4A4E | los 48 glifos de la fuente |
| 0x4A4E-0x4B52 | los rótulos del marcador y las cuatro opciones del menú |
| 0x4B52-0x4BD8 | la carga del logotipo KONAMI y el descompresor |
| 0x4BD8-0x4C6B | el logotipo KONAMI, comprimido |
| 0x4C6B-0x503B | los tiles del juego y sus colores |
| 0x503B-0x555B | los 64 sprites |
| 0x555B-0x56DD | la liana: nueve punteros y nueve dibujos |
| 0x56DD-0x5857 | los surtidores: dieciocho punteros y dieciocho bloques |
| 0x5857-0x5C32 | el fotograma, los mandos de la demo, la carga de gráficos, los espejos y el montaje de la pantalla |
| 0x5C32-0x5C72 | las dos tablas de treinta y dos pantallas |
| 0x5C72-0x5F65 | el decorado: los cielos, el seto, la tierra, el estanque, los obstáculos y la entrada del jugador |
| 0x5F65-0x5FD2 | el motor de decorados |
| 0x5FD2-0x66A6 | los contadores y las once cosas que se mueven, el reloj y los puntos |
| 0x66A6-0x6DD4 | el jugador: diecisiete estados, los choques, sus sprites y los arcos de salto |
| 0x6DD4-0x70A5 | las listas del decorado y los tiles que usan |
| 0x70A5-0x714F | la carga de los patrones y los colores |
| 0x714F-0x77F8 | las listas de color, los colores y los patrones de los tiles |
| 0x77F8-0x77FE | seis bytes sin uso, entre los patrones y el sonido |
| 0x77FE-0x7960 | el sonido: la petición, el reproductor y los dos formatos |
| 0x7960-0x7C3E | los periodos de las notas, la tabla de 34 pistas y las pistas |
| 0x7C3E-0x8000 | el relleno hasta los 16 KB: 962 bytes, todos 0xFF |

## El código

### Todo pasa dentro de la interrupción

El programa principal son dos bytes: `jr $` en 0x40A7. El juego corre en el
gancho H.KEYI, al que la BIOS llama en cada barrido de pantalla, y que siempre
hace las mismas tres cosas (0x4038):

    785D   el sonido, siempre, aunque el fotograma anterior no acabara
    40B3   los mandos, solo con partida en marcha
    412A   un paso del juego: el estado que diga 0xE000

y nada más. No hay un bucle principal al que volver.

### La llamada que no vuelve

Los saltos a direcciones calculadas son aquí una rutina propia, 0x40A9, y usa
un truco que aparece por todo el cartucho: **la tabla va pegada detrás de su
propio `call`**.

```asm
DESPACHA:
    add a,a                   ; 40a9
    pop hl                    ; 40aa   la direccion de retorno ES la tabla
    call HL_MAS_A             ; 40ab
    ld e,(hl)                 ; 40ae
    inc hl                    ; 40af
    ld d,(hl)                 ; 40b0
    ex de,hl                  ; 40b1
    jp (hl)                   ; 40b2
```

El `pop hl` recoge la dirección de retorno, que es donde empieza la tabla, la
indexa y salta. Nunca vuelve al que le llamó. Hay cinco tablas así:

| Tabla | Cuántas | Lo que elige |
|---|---|---|
| 0x4149 | 20 | el estado del juego |
| 0x41F8 | 2 | los dos pasos del menú |
| 0x5C7F | 4 | cuál de los cuatro cielos se pinta |
| 0x5E85 | 4 | qué combinación de copas de árbol va arriba |
| 0x66C2 | 17 | lo que está haciendo el jugador |

Como la tabla son datos en mitad del camino del código, un trazador estático se
mete de largo. Para eso está `src/athletic.nocode`: cinco rangos, uno por
tabla.

### Una sola rutina dibuja todo el decorado

0x5F65 es lo único que pone una distribución en pantalla, y coge sus argumentos
igual: **seis bytes detrás del `call`**, dos punteros y una dirección de vídeo.

```asm
MOTOR_DE_ROTULOS:
    pop hl                    ; 5f65   los seis bytes de parametros
    ld de,0e150h              ; 5f66
    ld bc,00006h              ; 5f69
    ldir                      ; 5f6c
    push hl                   ; 5f6e   se sigue detras de ellos
```

La lista es una tira de cuentas: *n* copia n tiles de la lista de tiles, *n* con
el bit 7 puesto rellena n posiciones con un solo tile, un 0x80 suelto dice que
detrás va una dirección nueva, y un cero termina. Diecinueve llamadas, y
**cuatro de ellas escriben la tabla de colores** en vez de la de nombres (de
0x70F0 en adelante): el mismo motor, apuntando a 0x0000 y no a 0x3800.

Por eso el trazador necesita la directiva `!skip 0x5F65 6`: esos seis bytes no
son instrucciones, y ejecutarlos descarrilaría todo lo que viene detrás.

### El fotograma

0x585E, por orden: los 128 bytes de atributos de sprite suben a la memoria de
vídeo de una sola copia —los 32 sprites, cada fotograma—; justo en el paso
veinticuatro se encienden los obstáculos que se mueven; y luego, solo mientras
el jugador esté vivo, el reloj, los contadores y las once cosas que se mueven,
y al final él.

Los contadores son el detalle fino. 0xE130 cuenta fotogramas, y encima de él
hay cuatro más que corren cada **8, 9, 10 y 11** fotogramas (0x5FD2). Esos
cuatro son las fases: las dos lianas se llevan el de 8 y el de 10, y las cuatro
tablas de los surtidores una cada uno, así que las cuatro tablas no suben y
bajan nunca a la vez. Y son lo único que sobrevive al borrado de la pantalla
(0x5A64): entras en una pantalla nueva y las lianas están donde estaban.

### El salto es una tabla leída de ida y de vuelta

No hay una velocidad vertical en ninguna parte. Un salto es una lista de
incrementos entre un 0xFE y un 0xFF, recorrida en un sentido **restando** —hacia
arriba, cada vez menos— y en el otro **sumando** (0x61B7). Al tocar el 0xFF se
da la vuelta; al volver al 0xFE se acaba el salto.

El salto normal son estos dieciséis bytes de 0x6CF5:

    4 4 3 3 3 3 2 2 2 2 1 1 1 1 0 0

Dieciséis fotogramas de subida y dieciséis de bajada, 32 puntos de altura, y la
caída es la subida leída al revés: exactamente simétrica, porque son los mismos
bytes. Hay cuatro listas así, y todo lo que se despega del suelo usa una:

| | |
|---|---|
| 0x6CF5 | el salto normal, el bote sin botón, y caerse de una tabla o de un poste |
| 0x63C9 | el bote alto del trampolín, y la bola que bota |
| 0x63A5 | una bola que rueda dando botes altos |
| 0x63B7 | una bola que rueda casi plana |
| 0x6CE3 | hundirse, y una bola a medio camino |

El arco del jugador se recorre a un incremento por fotograma, y mientras está
en el aire la misma rutina mira además si ha tocado el cabo de una liana
(0x6C3C).

### El jugador son cuatro sprites y una sombra

Un sprite del MSX1 es de un color, así que el niño son cuatro: dos arriba
—cabeza y cuerpo, rojo y amarillo— y dos abajo —las piernas, magenta y azul—.
La pose 0xE136 indexa la tabla de 0x6B8A, catorce registros de cuatro patrones:
del 0 al 6 mirando a la derecha, del 7 al 13 los mismos mirando a la izquierda.

Debajo, el sprite 8: su misma X, patrón 0xD4, negro. Se queda en Y 0x8C
mientras él está en el suelo o colgado de una liana, desaparece mientras está
en el aire, y le sigue dieciséis puntos por debajo mientras va encima de un
trampolín, de una tabla, de un poste o del tronco — que es lo que te dice dónde
estás.

Estos son los 64 patrones de sprite, reconstruidos de la memoria de vídeo tal
como la carga el cartucho. Los 23 que miran a la derecha están dibujados en el
cartucho, los 23 siguientes son esos mismos espejados bit a bit al cargar, y
los 18 últimos son todo lo demás: los peces, las bolas, la araña, la sombra,
los rótulos de 50/100/200, las cuatro caras y la fruta. Salen en blanco sobre
negro porque el color no está en el patrón: el juego lo escribe en el registro
de atributos.

![Los 64 patrones de sprite del cartucho](../imagenes/sprites.png)

### Los tiles, en tres tercios

En el modo gráfico 2 cada tercio de la pantalla tiene su propio banco, y el
cartucho los usa como tres juegos de tiles distintos. Esta es la tabla de
patrones con sus colores, reconstruida repitiendo las copias del propio
cartucho: la fuente está en los tres tercios —se carga una vez y se copia dos—,
el decorado va donde se va a dibujar, y el tercio de en medio se lleva las
lianas y los surtidores.

![Los tres tercios de la tabla de tiles](../imagenes/tiles.png)

### El surtidor son dieciocho dibujos y un byte diecinueve

La tabla que sube en el chorro no se mueve: se vuelve a dibujar. 0x56DD es una
tabla de dieciocho punteros, y cada uno apunta a diecinueve bytes: un bloque de
6×3 tiles, y luego **un byte más, la altura de la tabla** —0x52 abajo, 0x32
arriba, de dos en dos—. 0x60B7 pinta el bloque y devuelve ese byte, que es
sobre lo que luego se pone el jugador.

La fase va de 0 a 31: del 18 en adelante se lee hacia atrás, así que dieciocho
dibujos hacen una subida y una bajada enteras.

![Los dieciocho bloques del surtidor, subiendo](../imagenes/surtidor.png)

### El sonido no toca el chip más de lo necesario

Tres canales, diez bytes de estado cada uno, desde 0xE010: cuántos fotogramas
le quedan a la nota, su duración, qué sonido está sonando, el puntero a su
pista, cuántas octavas hacia abajo, y el volumen con su envolvente.

Pedir un sonido es llamar a 0x77FE con un número. Por debajo de 0x8E es un
efecto y se lleva el canal C solo; 0x8E es la música de la partida y se lleva
el A y el B; del 0x90 en adelante, los tres. El número es la prioridad: uno
nuevo solo desplaza a otro más bajo (0x781C). La tabla de 0x796A tiene 34
punteros, con los canales de cada sonido seguidos.

El reproductor lee dos formatos, que distingue por el bit 7 del número del
sonido:

| | |
|---|---|
| efecto | `0x2n` fija la duración de las notas, y luego dos bytes: volumen y un periodo de 12 bits |
| música | `0xFD oo` fija la octava y el volumen de arranque, y luego un byte por nota: duración en el nibble alto, nota en el bajo, y el 12 es silencio |

`0xFE` vuelve a empezar la pista —así se repite la música de la partida— y
`0xFF` apaga el canal. La envolvente solo la lleva la música: la nota arranca a
su volumen, baja tres pasos en tres fotogramas, se mantiene, y baja dos más al
acabar.

Y un sonido se ríe de los demás: **el número 6 es una pista que solo contiene
0xFF**. Se pide cuando la abeja se va de la pantalla y cuando dejas una
pantalla, y lo único que hace es apagar el canal de efectos — que es la única
manera de callar el zumbido.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**29** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Cabbage Patch Kids](https://antxiko.github.io/CabbagePatchKids-disassembly/es/) | 72 | 1.114 | `COBRA_PUNTOS` (0x6642) |
| [Monkey Academy](https://antxiko.github.io/MonkeyAcademy-disassembly/es/) | 17 | 255 | `SUENA_PASO` (0x7880) |
| [Antarctic Adventure](https://antxiko.github.io/AntarcticAdventure-disassembly/es/) | 14 | 222 | `SUENA_PASO` (0x7880) = `CANAL_SIGUE` |
| [Super Cobra](https://antxiko.github.io/SuperCobra-disassembly/es/) | 11 | 116 | `MUSICA_PERIODO` (0x793A) |
| [Circus Charlie](https://antxiko.github.io/CircusCharlie-disassembly/es/) | 10 | 87 | `COPIA_VRAM_A_VRAM` (0x4573) = `copia_vram_a_vram` |
| [Magical Tree](https://antxiko.github.io/MagicalTree-disassembly/es/) | 8 | 85 | `PINTA_FASE` (0x4707) = `pinta_el_numero_de_fase` |
| [Konami’s Billiards](https://antxiko.github.io/KonamisBilliards-disassembly/es/) | 6 | 111 | `SUENA_PASO` (0x7880) = `paso_de_un_canal` |
| [Konami’s Mahjong Dojo](https://antxiko.github.io/KonamisMahjongDojo-disassembly/es/) | 5 | 43 | `COPIA_VRAM_A_VRAM` (0x4573) = `copia_dentro_de_la_vram` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
