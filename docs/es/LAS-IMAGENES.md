# Lo que el cartucho dibuja

Cada una de estas imágenes es una rutina del cartucho repetida fuera de él: los tiles se cargan como los carga la ROM y luego se llama a lo que los pinta, con sus mismos punteros y sus mismas direcciones de vídeo. Debajo de cada pie está la dirección de la rutina que la dibuja.

![0x5E8D — la banda de arriba: una copa de hojas con un tronco a cada lado. Cada mitad viene en dos formas, y los bits 1-2 del SCENE eligen la pareja por la tabla de 0x5E85](../imagenes/cerros-0.png)

*0x5E8D — la banda de arriba: una copa de hojas con un tronco a cada lado. Cada mitad viene en dos formas, y los bits 1-2 del SCENE eligen la pareja por la tabla de 0x5E85*

![0x5E97 — la otra pareja, las dos mitades a nivel. Las mismas dos llamadas con otras listas: nada de esto está guardado como pantalla](../imagenes/cerros-2.png)

*0x5E97 — la otra pareja, las dos mitades a nivel. Las mismas dos llamadas con otras listas: nada de esto está guardado como pantalla*

![0x5CC2 — uno de los cuatro cielos: seis filas de franjas sobre una línea de cerros. Los bits 2-3 del SCENE eligen cuál, por 0x5C7F](../imagenes/cielo-azul-amarillo.png)

*0x5CC2 — uno de los cuatro cielos: seis filas de franjas sobre una línea de cerros. Los bits 2-3 del SCENE eligen cuál, por 0x5C7F*

![0x5CE0 — otro de los cuatro: la misma lista de cuentas con otra lista de tiles. El decorado con cielo sale cuando no hay lianas, trampolines ni arañas](../imagenes/cielo-rojo-verde.png)

*0x5CE0 — otro de los cuatro: la misma lista de cuentas con otra lista de tiles. El decorado con cielo sale cuando no hay lianas, trampolines ni arañas*

![0x5C91 — el seto de las filas 10 a 12 y la hierba, que solo se pinta si la pantalla no lleva surtidores ni postes](../imagenes/seto.png)

*0x5C91 — el seto de las filas 10 a 12 y la hierba, que solo se pinta si la pantalla no lleva surtidores ni postes*

![0x5CF4 — el estanque, el bit 7 de los obstáculos fijos: filas 16 a 18, columnas 9 a 22. Pisar dentro de él ahoga](../imagenes/estanque.png)

*0x5CF4 — el estanque, el bit 7 de los obstáculos fijos: filas 16 a 18, columnas 9 a 22. Pisar dentro de él ahoga*

![0x5E58 — el rótulo CHILD PARK, en toda pantalla cuyo número acabe en 0: la entrada y las metas de cada fase, y siempre vacías](../imagenes/child-park.png)

*0x5E58 — el rótulo CHILD PARK, en toda pantalla cuyo número acabe en 0: la entrada y las metas de cada fase, y siempre vacías*

![0x555B — los nueve dibujos de la liana, uno al lado de otro. No hay animación: nueve dibujos leídos hacia delante y hacia atrás](../imagenes/liana.png)

*0x555B — los nueve dibujos de la liana, uno al lado de otro. No hay animación: nueve dibujos leídos hacia delante y hacia atrás*
