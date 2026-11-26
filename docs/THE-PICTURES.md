# What the cartridge draws

Each of these pictures is a routine of the cartridge replayed outside it: the tiles are loaded the way the ROM loads them and then whatever paints them is called, with its own pointers and its own video addresses. Under each caption is the address of the routine that draws it.

![0x5E8D — the top band: a canopy of leaves with a trunk on each side. Each half comes in two shapes, and bits 1-2 of SCENE pick the pair through the table at 0x5E85](imagenes/cerros-0.png)

*0x5E8D — the top band: a canopy of leaves with a trunk on each side. Each half comes in two shapes, and bits 1-2 of SCENE pick the pair through the table at 0x5E85*

![0x5E97 — the other pair, the two level halves. The same two calls with different lists: none of this is stored as a screen](imagenes/cerros-2.png)

*0x5E97 — the other pair, the two level halves. The same two calls with different lists: none of this is stored as a screen*

![0x5CC2 — one of the four skies: six rows of bands over a line of hills. Bits 2-3 of SCENE choose which, through 0x5C7F](imagenes/cielo-azul-amarillo.png)

*0x5CC2 — one of the four skies: six rows of bands over a line of hills. Bits 2-3 of SCENE choose which, through 0x5C7F*

![0x5CE0 — another of the four: the same list of counts with a different tile list. The sky scenery is used when there are no vines, trampolines or spiders](imagenes/cielo-rojo-verde.png)

*0x5CE0 — another of the four: the same list of counts with a different tile list. The sky scenery is used when there are no vines, trampolines or spiders*

![0x5C91 — the hedge of rows 10 to 12 and the grass, drawn only if the screen has no water jets and no posts](imagenes/seto.png)

*0x5C91 — the hedge of rows 10 to 12 and the grass, drawn only if the screen has no water jets and no posts*

![0x5CF4 — the pond, bit 7 of the fixed obstacles: rows 16 to 18, columns 9 to 22. Step into it and you drown](imagenes/estanque.png)

*0x5CF4 — the pond, bit 7 of the fixed obstacles: rows 16 to 18, columns 9 to 22. Step into it and you drown*

![0x5E58 — the CHILD PARK sign, on every screen whose number ends in 0: the entrance and each stage's finishing line, and always empty](imagenes/child-park.png)

*0x5E58 — the CHILD PARK sign, on every screen whose number ends in 0: the entrance and each stage's finishing line, and always empty*

![0x555B — the nine drawings of the vine, side by side. There is no animation: nine drawings read forwards and then backwards](imagenes/liana.png)

*0x555B — the nine drawings of the vine, side by side. There is no animation: nine drawings read forwards and then backwards*
