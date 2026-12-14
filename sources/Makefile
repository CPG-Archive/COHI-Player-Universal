####################################################
# COHI-Player-Universal
# V1.0.0, 24.10.2026
# Author: Claus Peter Gallenmiller, cpg-radio@gmx.de
####################################################

# Always run 'make' directly on the target device - never copy compiled
# binaries between different Raspberry Pi models (-march=native).
#
# V1.2.10, 14.12.2026 (CPG): 'make caps' gives cohi_stemlab_live_upconverter the file
# capability cap_sys_nice, so that it can raise its own priority (nice -10)
# without running COHI-Player as root. Needed again after every rebuild.

CXX      := g++
CXXFLAGS := -O3 -march=native -ffast-math
LDLIBS   := -lm -lpthread

TARGETS := cohi_native_upconverter cohi_stemlab_live_upconverter

CAPS_TARGETS := cohi_stemlab_live_upconverter

.PHONY: all clean help caps

all: $(TARGETS)
	@echo ""
	@echo "Fertig: $(TARGETS)"
	@echo "Hinweis: diese Binaerdateien sind NUR auf diesem Geraet lauffaehig"
	@echo "(siehe -march=native oben) - auf einem anderen Raspberry Pi bitte"
	@echo "dort 'make clean && make' erneut ausfuehren, statt die Dateien"
	@echo "zu kopieren."
	@echo "Ohne root: danach 'make caps' ausfuehren (Prioritaet des Live-Upconverters)."

cohi_native_upconverter: cohi_native_upconverter.cpp
	$(CXX) $(CXXFLAGS) -o $@ $< $(LDLIBS)

cohi_stemlab_live_upconverter: cohi_stemlab_live_upconverter.cpp
	$(CXX) $(CXXFLAGS) -o $@ $< $(LDLIBS)

caps: $(CAPS_TARGETS)
	sudo setcap cap_sys_nice+ep $(CAPS_TARGETS)
	@/usr/sbin/getcap $(CAPS_TARGETS)

clean:
	rm -f $(TARGETS)

help:
	@echo "Verfuegbare Ziele:"
	@echo "  make                              - beide C++-Tools kompilieren (Standard)"
	@echo "  make cohi_native_upconverter       - nur das FL2K-Tool kompilieren"
	@echo "  make cohi_stemlab_live_upconverter - nur das STEMlab-Tool kompilieren"
	@echo "  make caps                          - Live-Upconverter darf ohne root seine"
	@echo "                                       Prioritaet erhoehen (nach jedem make)"
	@echo "  make clean                         - kompilierte Binaerdateien entfernen"
	@echo "  make help                          - diese Uebersicht anzeigen"
