# Athletic Land (Konami, 1984, MSX1) - desensamblado
#
# El orden de las cosas: trazar el flujo -> generar el listado -> comprobar que
# vuelve a dar la ROM byte a byte -> las comprobaciones que el reensamblado NO
# cubre.
#
# La ROM no se distribuye. Hace falta en la raiz como athletic.rom, y
# `make comprueba` verifica el sha256.

ROM      = athletic.rom
SHA      = 7bd280ae4147a5bf5676b15fde310a8106887786c78873344d97a1cd81285485
SRC      = src
WORK     = work
ORG      = 0x4000
TITULO   = ATHLETIC LAND - Konami (1984) - MSX1 - cartucho RC-700 de 16 KB en la pagina 1

# Los arneses de openMSX (tools/omsx_*.tcl) dejan aqui lo que midan; la web no
# los necesita.
OMSX     = $(WORK)/omsx

all: listado verify sanity test

$(ROM):
	@echo "=================================================================="
	@echo " Falta $(ROM), y este repositorio NO lo distribuye."
	@echo ""
	@echo " Es Athletic Land (Konami, RC-700, 1984) para MSX, 16384 bytes exactos."
	@echo " Ponlo aqui con ese nombre. Para comprobar que es el mismo:"
	@echo "     shasum -a 256 $(ROM)"
	@echo "     $(SHA)"
	@echo ""
	@echo " Sin el se puede leer el listado ya generado en $(SRC)/, y los"
	@echo " tests que no dependen del binario siguen pasando."
	@echo "=================================================================="
	@false

comprueba: $(ROM)
	@echo "$(SHA)  $(ROM)" | shasum -a 256 -c -

# El trazado sigue el flujo desde los puntos de entrada. Los que no se pueden
# deducir estaticamente -ganchos de interrupcion, destinos de saltos
# indirectos- estan declarados en el .entries, cada uno con su justificacion.
$(WORK)/athletic.trace.json: $(ROM) $(SRC)/athletic.entries $(SRC)/athletic.nocode
	@mkdir -p $(WORK)
	python3 tools/z80trace.py $(ROM) $(ORG) $(SRC)/athletic.entries \
	        $(WORK)/athletic $(SRC)/athletic.nocode

trace: $(WORK)/athletic.trace.json

listado: $(WORK)/athletic.trace.json $(SRC)/athletic.notes
	python3 tools/mkasm.py $(ROM) $(ORG) $(WORK)/athletic.trace.json \
	        $(SRC)/athletic.notes work/msx.sym $(SRC)/athletic.asm "$(TITULO)"

# La prueba que decide si el desensamblado es fiable.
verify: $(SRC)/athletic.asm $(ROM)
	@sh tools/verify_build.sh $(SRC)/athletic.asm $(ROM) $(ORG)

# Lo que el reensamblado NO puede cazar: que unos datos se esten leyendo como
# codigo. El binario sale identico igual, porque los bytes no cambian; lo unico
# que cambia es lo que decimos de ellos.
sanity: $(WORK)/athletic.trace.json
	@echo "=================================================================="
	@echo " ningun byte declarado como datos puede salir como codigo"
	@echo "=================================================================="
	@python3 tools/check_trace.py $(WORK)/athletic.trace.json $(SRC)/athletic.nocode
	@python3 tools/check_datos_como_codigo.py $(WORK) $(SRC)
	@echo "=================================================================="
	@echo " ningun punto de entrada puede caer dentro de una zona de datos"
	@echo "=================================================================="
	@python3 tools/check_entradas.py $(SRC)/athletic.entries $(SRC)/athletic.notes \
	        $(SRC)/athletic.nocode
	@echo "=================================================================="
	@echo " ni un byte del cartucho sin asignar"
	@echo "=================================================================="
	@python3 tools/presupuesto.py $(WORK) $(SRC)

test:
	@echo "=================================================================="
	@echo " Tests"
	@echo "=================================================================="
	@python3 -m unittest discover -s tests -v

clean:
	rm -rf $(WORK)/athletic.trace.json $(WORK)/athletic.map $(WORK)/png


PYMUS ?= python3     # el que tenga numpy y lameenc
# La musica: el motor del cartucho ejecutado (tools/musica.py) a MP3
musica: $(ROM)
	$(PYMUS) tools/musica.py todas docs/audio
	$(PYMUS) tools/pagina_musica.py

.PHONY: musica all comprueba trace listado verify sanity test clean imagenes web

# ---------------------------------------------------------------------------
# La web
# ---------------------------------------------------------------------------
# Aqui no hacen falta capturas de emulador: todas las imagenes se dibujan
# repitiendo lo que hace el cartucho. tools/graficos.py reconstruye la VRAM con
# las mismas copias que hace la ROM y tools/imagenes_web.py repite encima las
# llamadas concretas que pintan el rotulo, los decorados, la liana, el surtidor,
# los tiles y los sprites.
imagenes: $(ROM)
	@mkdir -p docs/imagenes
	python3 tools/imagenes_web.py $(ROM) docs/imagenes

# La web: en el repositorio solo van las paginas en markdown; GitHub Pages las
# convierte con Jekyll (tools/jekyll.py escribe su configuracion y plantillas).
# La portada la monta make_web.py con lo de tools/contenido_web.py. Para
# comprobar los enlaces se construye en local con el mismo Jekyll (3.10).
JEKYLL ?= C:/msys64/mingw64/bin/ruby C:/msys64/mingw64/bin/jekyll
web: imagenes
	python3 tools/jekyll.py docs
	python3 tools/make_web.py docs/imagenes docs/index.html en
	python3 tools/make_web.py docs/imagenes docs/es/index.html es
	rm -rf work/_site
	$(JEKYLL) build -s docs -d work/_site
	python3 tools/check_enlaces.py work/_site
	@touch docs/.nojekyll
