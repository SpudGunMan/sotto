# sotto top-level build: libsotto and its tools in c/, which need only libm. Our Codec 2 fork
# (codec/codec2, LGPL-2.1) is built only for the research tools and comparisons (make codec2).
#   make                          libsotto.so, libsotto.a, c/sotto_enc, c/sotto_dec
#   make codec2                   Codec 2's library and c2enc, c2dec, c2sim in build/codec2 (sim/, tools/)
#   make fixed                    the fixed-point (integer-only) encoder and decoder in c/fixed/
#   make check                    C API test, the generated-table check, the v3.7 build, then the Python tests (pytest);
#                                 it builds Codec 2 too, for the c2sim the Python model analyses with
#   make c37                      a VARIANT=v3.7 copy of c/ in build/c37 (all + fixed): the 8 kHz core the K6
#                                 plays, which tests/test_lr.py, test_vlr.py and test_vocoder.py check against
#   make tables                   regenerate the committed C tables from sim/data/*.npz (numpy, scipy)
#   make check-tables             fail if the committed C tables differ from what the generators write
#   make install PREFIX=/usr/local   libsotto + header + pkg-config
#   make clean                    remove the C build;  make distclean also removes build/codec2
# Variables go through to c/Makefile: VARIANT=v3.5, CODEBOOK=..., PREFIX, LIBDIR, INCDIR, DESTDIR.
# The default build needs no Python: the generated C tables are committed. PYTHON=.venv/bin/python
# picks the Python for make tables, make check-tables, make check and the VARIANT=v3.5 codebook.
PREFIX ?= /usr/local
PYTHON ?= python3
# The plain ARMv8 code of numpy's OpenBLAS, for the tests too: c/Makefile says why.
ifeq ($(shell uname -m),aarch64)
export OPENBLAS_CORETYPE ?= ARMV8
endif
CODEC2_LIB = build/codec2/src/libcodec2.so

all: lib

codec2: $(CODEC2_LIB)
$(CODEC2_LIB):
	sh tools/build_codec2.sh

lib:
	$(MAKE) -C c

fixed: lib
	$(MAKE) -C c fixed

# c/ is v3.8; the plain (K6) codecs run on the v3.7 core, so they are checked in a v3.7 copy.
# Only sources are copied: c/'s objects are v3.8 ones. cp -p keeps the times, so it rebuilds
# only what changed.
C37 = build/c37
c37:
	mkdir -p $(C37)/fixed $(C37)/kissfft
	cp -p c/*.c c/*.h c/*.inc c/Makefile $(C37)/
	cp -p c/kissfft/*.c c/kissfft/*.h $(C37)/kissfft/
	cp -p c/fixed/*.c c/fixed/*.h c/fixed/*.inc $(C37)/fixed/
	$(MAKE) -C $(C37) VARIANT=v3.7 all fixed

check: lib fixed c37 codec2
	$(MAKE) -C c check
	$(MAKE) -C c check-tables PYTHON=$(PYTHON)
	$(PYTHON) -m pytest -q tests

tables check-tables:
	$(MAKE) -C c $@ PYTHON=$(PYTHON)

install: lib
	$(MAKE) -C c install

clean:
	$(MAKE) -C c clean

distclean: clean
	rm -rf build/codec2

.PHONY: all codec2 lib fixed c37 check tables check-tables install clean distclean
