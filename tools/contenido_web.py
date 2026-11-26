#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Athletic Land'
EDITOR = ''
ANIO = 1984
REPOSITORIO = 'https://github.com/antxiko/AthleticLand-disassembly'

CODIGO = 7448
DATOS = 8936
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
FASES = 99
PANTALLAS = 32

PIE_LEGAL = {'es': '<em>Athletic Land</em> lo publico Konami en 1984 para MSX; su numero de catalogo es RC-700. El cartucho firma dos veces, y las dos en tiles corrientes: el <b>KONAMI 1984</b> del titulo y del pie del marcador, y los creditos que solo aparecen al superar la fase 99 —<b>PROGRAM A.H Y.I</b>, <b>SOUND Y.O</b>, <b>CG R.S C.K</b>—. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion.', 'en': '<em>Athletic Land</em> was published by Konami in 1984 for the MSX; its catalogue number is RC-700. The cartridge signs itself twice, both times in plain tiles: the <b>KONAMI 1984</b> on the title screen and at the foot of the scoreboard, and the credits that only show up after stage 99 —<b>PROGRAM A.H Y.I</b>, <b>SOUND Y.O</b>, <b>CG R.S C.K</b>—. All rights in the game remain with their holders. This is preservation, study and documentation work.'}

PORTADA = {
    'es': dict(
        titulo='Athletic Land (1984) — desensamblado comentado',
        claim='Un cartucho de 16 KB de 1984, desmontado byte a byte. El juego entero corre dentro de la interrupción, el mundo son sesenta y cuatro bytes de tabla, la liana son nueve dibujos y los créditos están dentro, escritos en tiles corrientes.',
        ficha=['Konami · <b>1984</b>', 'Cartucho <b>RC-700</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>7bd280ae…</b>'],
        h_num='El juego en cifras',
        cifras=[('100 %', 'del binario explicado'), ('32', 'pantallas en la tabla'), ('99', 'fases hasta el final'), ('7.448', 'bytes de código'), ('8.936', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentación y preservación sobre un juego de 1984: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aquí no hay ni una captura de pantalla.</b> Todas las imágenes están dibujadas repitiendo lo que hace el cartucho: se reconstruye la memoria de vídeo con sus mismas copias y luego se repiten las llamadas que pintan cada cosa. Son las piezas que dibujan las rutinas, no pantallas de partida. Lo demás —el listado y las cifras— sale del binario y se reproduce con <code>make</code>.',
    ),
    'en': dict(
        titulo='Athletic Land (1984) — a commented disassembly',
        claim='A 16 KB cartridge from 1984, taken apart byte by byte. The whole game runs inside the interrupt, the world is sixty-four bytes of table, the vine is nine drawings, and the credits are in there, written in ordinary tiles.',
        ficha=['Konami · <b>1984</b>', 'An <b>RC-700</b> 16 KB cartridge', 'MSX1 · <b>page 1</b>', 'Dump <b>7bd280ae…</b>'],
        h_num='The game in numbers',
        cifras=[('100%', 'of the binary explained'), ('32', 'screens in the table'), ('99', 'stages to the end'), ('7,448', 'bytes of code'), ('8,936', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work on a 1984 game: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso='<b>There is not one screenshot here.</b> Every picture is drawn by repeating what the cartridge does: video memory is rebuilt with its own copies and then the calls that paint each thing are replayed. They are the pieces the routines draw, not screens of anyone playing. Everything else —the listing and the numbers— comes from the binary and is reproducible with <code>make</code>.',
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge and the code',
      'empezar, el cartucho y el c&oacute;digo')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'logo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('cerros-0.png',
  '0x5E8D — la banda de arriba: una copa de hojas con un tronco a cada lado. Cada mitad viene en '
  'dos formas, y los bits 1-2 del SCENE eligen la pareja por la tabla de 0x5E85',
  '0x5E8D — the top band: a canopy of leaves with a trunk on each side. Each half comes in two '
  'shapes, and bits 1-2 of SCENE pick the pair through the table at 0x5E85'),
 ('cerros-2.png',
  '0x5E97 — la otra pareja, las dos mitades a nivel. Las mismas dos llamadas con otras listas: '
  'nada de esto está guardado como pantalla',
  '0x5E97 — the other pair, the two level halves. The same two calls with different lists: none of '
  'this is stored as a screen'),
 ('cielo-azul-amarillo.png',
  '0x5CC2 — uno de los cuatro cielos: seis filas de franjas sobre una línea de cerros. Los bits '
  '2-3 del SCENE eligen cuál, por 0x5C7F',
  '0x5CC2 — one of the four skies: six rows of bands over a line of hills. Bits 2-3 of SCENE '
  'choose which, through 0x5C7F'),
 ('cielo-rojo-verde.png',
  '0x5CE0 — otro de los cuatro: la misma lista de cuentas con otra lista de tiles. El decorado con '
  'cielo sale cuando no hay lianas, trampolines ni arañas',
  '0x5CE0 — another of the four: the same list of counts with a different tile list. The sky '
  'scenery is used when there are no vines, trampolines or spiders'),
 ('seto.png',
  '0x5C91 — el seto de las filas 10 a 12 y la hierba, que solo se pinta si la pantalla no lleva '
  'surtidores ni postes',
  '0x5C91 — the hedge of rows 10 to 12 and the grass, drawn only if the screen has no water jets '
  'and no posts'),
 ('estanque.png',
  '0x5CF4 — el estanque, el bit 7 de los obstáculos fijos: filas 16 a 18, columnas 9 a 22. Pisar '
  'dentro de él ahoga',
  '0x5CF4 — the pond, bit 7 of the fixed obstacles: rows 16 to 18, columns 9 to 22. Step into it '
  'and you drown'),
 ('child-park.png',
  '0x5E58 — el rótulo CHILD PARK, en toda pantalla cuyo número acabe en 0: la entrada y las metas '
  'de cada fase, y siempre vacías',
  '0x5E58 — the CHILD PARK sign, on every screen whose number ends in 0: the entrance and each '
  "stage's finishing line, and always empty"),
 ('liana.png',
  '0x555B — los nueve dibujos de la liana, uno al lado de otro. No hay animación: nueve dibujos '
  'leídos hacia delante y hacia atrás',
  '0x555B — the nine drawings of the vine, side by side. There is no animation: nine drawings read '
  'forwards and then backwards')]
