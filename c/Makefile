# sotto C port, MIT: its sinusoidal core is sotto_model.c and sotto_nlp.c (docs/sinusoidal-core.md),
# its FFT kiss_fft (kissfft/, BSD-3). It needs nothing but libm.
#   make                 libsotto.so, libsotto.a, sotto_enc and sotto_dec
#   make check           API test against the shared library
#   make install PREFIX=/usr/local   library, header and pkg-config file
#   make clean all VARIANT=v3.7   for the 8 kHz v3.7 library (VARIANT=v3.6, v3.5: older variants)
#   make clean all RULE_LAG=5     v3.8 encoder look-ahead in frames (default 10)
#   make clean all CODEBOOK=sim/data/shape_msvq_9988.npz   for another codebook
#   make tables          regenerate the committed tables from sim/data/*.npz (needs numpy, scipy)
#   make check-tables    fail if the committed tables differ from what the generators write
#                        (floating-point tables may differ in the last digits, as they do on ARM)
# The generated tables (sotto_codebook.c, sotto_hiss_tables.c, fixed/fx_tables.c) are committed,
# so the default build needs no Python. VARIANT=v3.5 or another CODEBOOK generates its own
# codebook source (sotto_codebook_gen.c) with Python and numpy.
PYTHON ?= python3
# On some ARM machines (virtual ones above all) numpy's OpenBLAS picks code for a CPU feature that
# is not there and dies with "Illegal instruction"; its plain ARMv8 code runs on all of them.
ifeq ($(shell uname -m),aarch64)
export OPENBLAS_CORETYPE ?= ARMV8
endif
# VARIANT=v3.6: 9+9+8+8 codebook in 8-bit values, energy from the rate-K envelope
# VARIANT=v3.7: v3.6 plus a pitch candidate at a third of Codec 2's estimate (encoder only,
#               same frames as v3.6)
# VARIANT=v3.8: v3.7 plus the 16 kHz hiss band (sotto_hiss.c, sim/hiss_band.py)
#   (its encoder picks the shape index by a peak-weighted error, docs/envelope-vq.md; -DSOTTO_WPICK=0 for the pick before 2026-11-19)
VARIANT ?= v3.8
ifeq ($(VARIANT),v3.8)
CODEBOOK ?= sim/data/shape_msvq_9988.npz
CBROUND = --round 8
CFLAGS_VARIANT = -DSOTTO_V36 -DSOTTO_PITCH_THIRD -DSOTTO_V38
ifdef RULE_LAG
CFLAGS_VARIANT += -DSOTTO_RULE_LAG=$(RULE_LAG)
endif
HISS_OBJS = \
	sotto_hiss.o \
	sotto_hiss_tables.o \
	sotto_prog.o
else ifeq ($(VARIANT),v3.7)
CODEBOOK ?= sim/data/shape_msvq_9988.npz
CBROUND = --round 8
CFLAGS_VARIANT = -DSOTTO_V36 -DSOTTO_PITCH_THIRD
else ifeq ($(VARIANT),v3.6)
CODEBOOK ?= sim/data/shape_msvq_9988.npz
CBROUND = --round 8
CFLAGS_VARIANT = -DSOTTO_V36
else
CODEBOOK ?= sim/data/shape_msvq_34.npz
endif
# the committed sotto_codebook.c is the v3.6-v3.8 codebook; any other is generated
DEFAULT_CODEBOOK = sim/data/shape_msvq_9988.npz
ifeq ($(CODEBOOK) $(CBROUND),$(DEFAULT_CODEBOOK) --round 8)
CB = sotto_codebook
else
CB = sotto_codebook_gen
endif
# sotto 600 / 400 (very low rate): the float encoder and its tables
VLR_OBJS = sotto_vlr.o sotto_vlr_dec.o sotto_vlr_tables.o
PREFIX ?= /usr/local
LIBDIR ?= $(PREFIX)/lib
INCDIR ?= $(PREFIX)/include

MAJOR = 0
VERSION = 0.1.0
SONAME = libsotto.so.$(MAJOR)

CFLAGS ?= -O2 -g -Wall -Wextra -Wno-unused-parameter
CFLAGS += $(CFLAGS_VARIANT) -std=c99 -ffp-contract=off -fPIC -fvisibility=hidden -I.
LIBS = -lm
# the sinusoidal core and its FFT
CORE_OBJS = sotto_model.o sotto_nlp.o kissfft/kiss_fft.o kissfft/kiss_fftr.o

all: libsotto.so libsotto.a sotto_enc sotto_dec

# fixed-point build (fixed/), integer only, v3.6 codebook, the same VARIANT flags (v3.8 adds
# fixed/sotto_fx_hiss.c and the -16 mode of the tools); FX_CHECK aborts if a sum would
# overflow the C55x's 40-bit accumulator
FXFLAGS ?= -DFX_CHECK
FX_OBJS = fixed/fx_math.o fixed/fx_tables.o
ifeq ($(VARIANT),v3.8)
FX_OBJS += fixed/sotto_fx_hiss.o fixed/sotto_fx_dec.o fixed/sotto_fx_enc.o fixed/sotto_fx_lr.o fixed/sotto_fx_lr_enc.o
else
FX_ENC_OBJS = fixed/sotto_fx_enc.o fixed/sotto_fx_lr_enc.o
FX_DEC_OBJS = fixed/sotto_fx_dec.o fixed/sotto_fx_lr.o
endif
fixed: fixed/sotto_dec_fx fixed/sotto_enc_fx fixed/sotto_dec_fx_arm fixed/sotto_enc_fx_arm \
	fixed/sotto_dec_fx_m0 fixed/sotto_enc_fx_m0 fixed/sotto_vlr_dec_fx fixed/sotto_dec_fx_k6 \
	fixed/sotto_slim_enc
fixed/%.o: fixed/%.c fixed/fx.h fixed/fx_tables.h fixed/fx_internal.h sotto.h sotto_lr_tables.h sotto_lr_dec.inc \
	sotto_vlr.h sotto_vlr_tables.h sotto_vlr_dec.inc
	$(CC) $(CFLAGS) $(FXFLAGS) -c -o $@ $<
# very-low-rate sotto (sotto 600 / 400): the fixed-point decoder, on the v3.7 decoder core
# (the encoder is float, sotto_vlr.c in libsotto)
fixed/sotto_vlr_tables.o: sotto_vlr_tables.c sotto_vlr_tables.h
	$(CC) $(CFLAGS) -c -o $@ $<
fixed/sotto_vlr_dec_fx: fixed/vlr_dec.o fixed/sotto_fx_vlr.o fixed/sotto_vlr_tables.o fixed/sotto_fx_dec.o $(FX_OBJS)
	$(CC) -o $@ $^
# the K6 hiss build's decoder (docs/k6-hiss-port.md), whatever VARIANT: sotto 2400, 1200, 600 and
# 400 at 16 kHz through the K6 hiss layer, as the radio plays them (sotto_dec_fx_k6 -16
# [-1200 | -600 | -400] IN.bit OUT.raw [GOOD.u8]); the same bits as the v3.8 float tools make
K6HISS = -DSOTTO_V36 -DSOTTO_PITCH_THIRD -DSOTTO_V38 -DFX_NARROW_MUL -DFX_HISS_LIGHT -DFX_HISS_FB
K6HISS_SRC = sotto_dec.c fixed/sotto_fx_hiss.c fixed/sotto_fx_dec.c fixed/sotto_fx_enc.c fixed/sotto_fx_lr.c \
	fixed/sotto_fx_lr_enc.c fixed/sotto_fx_vlr.c sotto_vlr_tables.c fixed/fx_math.c fixed/fx_tables.c
fixed/sotto_dec_fx_k6: $(K6HISS_SRC) fixed/fx.h fixed/fx_tables.h fixed/fx_internal.h sotto.h sotto_vlr.h sotto_vlr_tables.h \
	sotto_lr_dec.inc sotto_vlr_dec.inc
	$(CC) -O2 -std=c99 -ffp-contract=off -I. $(FXFLAGS) $(K6HISS) -o $@ $(K6HISS_SRC)
# the same decoder with -DFX_MP_ROWGEN (min_phase's cos / sin rows built from fx_cos512 instead
# of the two 4 KB tables, as the K6 builds it): check-rowgen decodes every sample bitstream in
# docs/samples/rates with both, at 8 and 16 kHz, and fails on any byte that differs
fixed/sotto_dec_fx_k6_rowgen: $(K6HISS_SRC) fixed/fx.h fixed/fx_tables.h fixed/fx_internal.h sotto.h sotto_vlr.h \
	sotto_vlr_tables.h sotto_lr_dec.inc sotto_vlr_dec.inc
	$(CC) -O2 -std=c99 -ffp-contract=off -I. $(FXFLAGS) $(K6HISS) -DFX_MP_ROWGEN -o $@ $(K6HISS_SRC)
ROWGEN_CHK = rowgen.chk
check-rowgen: fixed/sotto_dec_fx_k6 fixed/sotto_dec_fx_k6_rowgen
	@mkdir -p $(ROWGEN_CHK); n=0; for f in ../docs/samples/rates/*.bit; do \
	  r=$$(echo $$f | sed 's/.*__\([0-9]*\)\.bit$$/\1/'); \
	  case $$r in 2400) modes="x -16";; 1200) modes="-1200 -16_-1200";; *) modes="-16_-$$r";; esac; \
	  for m in $$modes; do a=$$(echo $$m | sed 's/^x$$//; s/_/ /'); \
	    fixed/sotto_dec_fx_k6 $$a $$f $(ROWGEN_CHK)/a.raw && fixed/sotto_dec_fx_k6_rowgen $$a $$f $(ROWGEN_CHK)/b.raw || exit 1; \
	    cmp $(ROWGEN_CHK)/a.raw $(ROWGEN_CHK)/b.raw || { echo "FX_MP_ROWGEN differs: $$f $$a"; exit 1; }; n=$$((n + 1)); \
	  done; \
	done; echo "FX_MP_ROWGEN: $$n decodes, the same bytes"
# -DFX_SYNTH_STATE (synth's arrays in the decoder's state, not on the stack, as the K6's voice
# images build it): check-synthstate, the same decodes against the plain build
fixed/sotto_dec_fx_k6_synthstate: $(K6HISS_SRC) fixed/fx.h fixed/fx_tables.h fixed/fx_internal.h sotto.h sotto_vlr.h \
	sotto_vlr_tables.h sotto_lr_dec.inc sotto_vlr_dec.inc
	$(CC) -O2 -std=c99 -ffp-contract=off -I. $(FXFLAGS) $(K6HISS) -DFX_SYNTH_STATE -o $@ $(K6HISS_SRC)
SYNTH_CHK = synthstate.chk
check-synthstate: fixed/sotto_dec_fx_k6 fixed/sotto_dec_fx_k6_synthstate
	@mkdir -p $(SYNTH_CHK); n=0; for f in ../docs/samples/rates/*.bit; do \
	  r=$$(echo $$f | sed 's/.*__\([0-9]*\)\.bit$$/\1/'); \
	  case $$r in 2400) modes="x -16";; 1200) modes="-1200 -16_-1200";; *) modes="-16_-$$r";; esac; \
	  for m in $$modes; do a=$$(echo $$m | sed 's/^x$$//; s/_/ /'); \
	    fixed/sotto_dec_fx_k6 $$a $$f $(SYNTH_CHK)/a.raw && fixed/sotto_dec_fx_k6_synthstate $$a $$f $(SYNTH_CHK)/b.raw || exit 1; \
	    cmp $(SYNTH_CHK)/a.raw $(SYNTH_CHK)/b.raw || { echo "FX_SYNTH_STATE differs: $$f $$a"; exit 1; }; n=$$((n + 1)); \
	  done; \
	done; echo "FX_SYNTH_STATE: $$n decodes, the same bytes"
# the low-delay sotto 1200 builds (docs/sotto-1200.md, "Lower delay"): an encoder with
# -DFX_LAG=4 -DLR_AHEAD=0 (80 ms sooner) and a decoder with -DLR_INTERP=0
# -DSOTTO_LR_DEC_DELAY=1 (40 ms sooner). check-lowdelay builds both and checks that they give
# as many superframes and samples as the default builds
LOWDELAY_SRC = \
	fixed/sotto_fx_hiss.c \
	fixed/sotto_fx_dec.c \
	fixed/sotto_fx_enc.c \
	fixed/sotto_fx_lr.c \
	fixed/sotto_fx_lr_enc.c \
	fixed/sotto_fx_vlr.c \
	sotto_vlr_tables.c \
	fixed/fx_math.c \
	fixed/fx_tables.c
LOWDELAY_DEPS = \
	fixed/fx.h \
	fixed/fx_tables.h \
	fixed/fx_internal.h \
	sotto.h \
	sotto_vlr.h \
	sotto_lr_dec.inc
fixed/sotto_enc_fx_lowdelay: sotto_enc.c $(LOWDELAY_SRC) $(LOWDELAY_DEPS)
	$(CC) -O2 -std=c99 -ffp-contract=off -I. $(CFLAGS_VARIANT) $(FXFLAGS) -DFX_LAG=4 -DLR_AHEAD=0 -o $@ \
	  sotto_enc.c $(LOWDELAY_SRC)
fixed/sotto_dec_fx_lowdelay: sotto_dec.c $(LOWDELAY_SRC) $(LOWDELAY_DEPS)
	$(CC) -O2 -std=c99 -ffp-contract=off -I. $(CFLAGS_VARIANT) $(FXFLAGS) -DLR_INTERP=0 -DSOTTO_LR_DEC_DELAY=1 -o $@ \
	  sotto_dec.c $(LOWDELAY_SRC)
LD_CHK = lowdelay.chk
LD_RAW = ../codec/codec2/raw/ve9qrp_10s.raw
check-lowdelay: fixed/sotto_enc_fx fixed/sotto_dec_fx fixed/sotto_enc_fx_lowdelay fixed/sotto_dec_fx_lowdelay
	@mkdir -p $(LD_CHK)
	fixed/sotto_enc_fx -1200 $(LD_RAW) $(LD_CHK)/a.bit
	fixed/sotto_enc_fx_lowdelay -1200 $(LD_RAW) $(LD_CHK)/b.bit
	test $$(wc -c < $(LD_CHK)/a.bit) -eq $$(wc -c < $(LD_CHK)/b.bit)
	fixed/sotto_dec_fx -1200 $(LD_CHK)/a.bit $(LD_CHK)/a.raw
	fixed/sotto_dec_fx_lowdelay -1200 $(LD_CHK)/a.bit $(LD_CHK)/b.raw
	test $$(wc -c < $(LD_CHK)/a.raw) -eq $$(wc -c < $(LD_CHK)/b.raw)
	@echo "low-delay builds: as many superframes and samples as the default builds"
fixed/sotto_dec_fx: sotto_dec.o $(FX_DEC_OBJS) $(FX_OBJS)
	$(CC) -o $@ $^
fixed/sotto_enc_fx: sotto_enc.o $(FX_ENC_OBJS) $(FX_OBJS)
	$(CC) -o $@ $^
# the Cortex-M4 code path (FX_ARM_DSP: direct 32 x 32 products, SMLAD codebook search) built
# for this machine, so make check can show it gives the same bits and samples
fixed/arm/%.o: fixed/%.c fixed/fx.h fixed/fx_tables.h fixed/fx_internal.h sotto.h
	@mkdir -p fixed/arm
	$(CC) $(CFLAGS) $(FXFLAGS) -DFX_ARM_DSP -c -o $@ $<
fixed/sotto_dec_fx_arm: sotto_dec.o $(subst fixed/,fixed/arm/,$(FX_DEC_OBJS) $(FX_OBJS))
	$(CC) -o $@ $^
fixed/sotto_enc_fx_arm: sotto_enc.o $(subst fixed/,fixed/arm/,$(FX_ENC_OBJS) $(FX_OBJS))
	$(CC) -o $@ $^
# the Cortex-M0 code path (FX_NARROW_MUL: 16 x 16 products in 32 bits, the decoder's
# overlap-add harmonic by harmonic), likewise
fixed/m0/%.o: fixed/%.c fixed/fx.h fixed/fx_tables.h fixed/fx_internal.h sotto.h
	@mkdir -p fixed/m0
	$(CC) $(CFLAGS) $(FXFLAGS) -DFX_NARROW_MUL -c -o $@ $<
fixed/sotto_dec_fx_m0: sotto_dec.o $(subst fixed/,fixed/m0/,$(FX_DEC_OBJS) $(FX_OBJS))
	$(CC) -o $@ $^
fixed/sotto_enc_fx_m0: sotto_enc.o $(subst fixed/,fixed/m0/,$(FX_ENC_OBJS) $(FX_OBJS))
	$(CC) -o $@ $^

# The slim sotto 1200 encoder for a Cortex-M0 with a few KB of RAM (fixed/sotto_fx_slim.c,
# docs/sotto-slim.md) with its bench driver, which can put the full encoder's analysis or
# coder in its place: the 8 kHz v3.7 core whatever VARIANT is. SLIMFLAGS=-DSLIM_FULL_SEARCH
# compares every codebook vector; -DSLIM_TUNE reads tuning knobs from the environment.
SLIM_SRC = \
	fixed/slim_enc.c \
	fixed/sotto_fx_slim.c \
	fixed/sotto_fx_enc.c \
	fixed/sotto_fx_lr_enc.c \
	fixed/fx_math.c \
	fixed/fx_tables.c
SLIM_DEPS = \
	fixed/sotto_slim.h \
	fixed/slim_cells.h \
	fixed/fx.h \
	fixed/fx_tables.h \
	fixed/fx_internal.h \
	sotto.h \
	sotto_lr_tables.h
fixed/sotto_slim_enc: $(SLIM_SRC) $(SLIM_DEPS)
	$(CC) -O2 -std=c99 -Wall -Wextra -Wno-unused-parameter -ffp-contract=off -I. -DSOTTO_V36 -DSOTTO_PITCH_THIRD \
	  $(SLIMFLAGS) -o $@ $(SLIM_SRC)

sotto_codebook_gen.c: ../$(CODEBOOK) ../tools/export_codebook_c.py
	cd .. && $(PYTHON) tools/export_codebook_c.py $(CBROUND) $(CODEBOOK) c/$@

# The committed tables, written by the generators into directory $(1) (relative to the repo
# root). After changing a generator or its .npz data, run make tables and commit the result.
TABLES = sotto_codebook.c sotto_hiss_tables.c fixed/fx_tables.c sotto_vlr_tables.c fixed/slim_cells.h
gen_tables = cd .. && $(PYTHON) tools/export_codebook_c.py --round 8 $(DEFAULT_CODEBOOK) $(1)/sotto_codebook.c \
	&& $(PYTHON) tools/export_hiss_c.py $(1)/sotto_hiss_tables.c \
	&& $(PYTHON) tools/export_vlr_c.py --out $(1)/sotto_vlr_tables.c \
	&& $(PYTHON) tools/gen_fx_tables.py --codebook $(DEFAULT_CODEBOOK) $(1)/fixed/fx_tables.c \
	&& $(PYTHON) tools/gen_slim_ivf.py --codebook $(DEFAULT_CODEBOOK) $(1)/fixed/slim_cells.h
tables:
	$(call gen_tables,c)
check-tables:
	rm -rf tables.chk && mkdir -p tables.chk/fixed
	$(call gen_tables,c/tables.chk)
	cd .. && $(PYTHON) tools/check_tables.py c c/tables.chk $(TABLES)
	rm -rf tables.chk

sotto.o: sotto.c sotto.h sotto_codebook.h sotto_internal.h sotto_fft.h sotto_model.h sotto_nlp.h
sotto_model.o: sotto_model.c sotto_model.h sotto_fft.h
sotto_nlp.o: sotto_nlp.c sotto_nlp.h sotto_model.h sotto_fft.h
kissfft/kiss_fft.o: kissfft/kiss_fft.c kissfft/kiss_fft.h kissfft/_kiss_fft_guts.h
kissfft/kiss_fftr.o: kissfft/kiss_fftr.c kissfft/kiss_fftr.h kissfft/kiss_fft.h kissfft/_kiss_fft_guts.h
sotto_lr.o: sotto_lr.c sotto.h sotto_codebook.h sotto_internal.h sotto_lr_tables.h sotto_lr_dec.inc sotto_hiss_tables.h
sotto_hiss.o: sotto_hiss.c sotto.h sotto_internal.h sotto_hiss_tables.h sotto_prog.h sotto_fft.h
sotto_prog.o: sotto_prog.c sotto_prog.h sotto.h sotto_internal.h sotto_codebook.h
sotto_hiss_tables.o: sotto_hiss_tables.c sotto_hiss_tables.h
sotto_vlr.o: sotto_vlr.c sotto.h sotto_internal.h sotto_vlr.h sotto_vlr_tables.h
sotto_vlr_tables.o: sotto_vlr_tables.c sotto_vlr_tables.h
sotto_vlr_dec.o: sotto_vlr_dec.c sotto_vlr_dec.inc sotto.h sotto_internal.h sotto_vlr.h sotto_vlr_tables.h
$(CB).o: $(CB).c sotto_codebook.h

libsotto.a: sotto.o sotto_lr.o $(VLR_OBJS) $(CB).o $(HISS_OBJS) $(CORE_OBJS)
	$(AR) rcs $@ $^

libsotto.so.$(VERSION): sotto.o sotto_lr.o $(VLR_OBJS) $(CB).o $(HISS_OBJS) $(CORE_OBJS)
	$(CC) -shared -Wl,-soname,$(SONAME) -o $@ $^ $(LIBS)
libsotto.so: libsotto.so.$(VERSION)
	ln -sf $< $(SONAME)
	ln -sf $< $@

sotto_enc: sotto_enc.o libsotto.a
	$(CC) -o $@ $^ $(LIBS)
sotto_dec: sotto_dec.o libsotto.a
	$(CC) -o $@ $^ $(LIBS)

test_api: test_api.o libsotto.so
	$(CC) -o $@ test_api.o -L. -Wl,-rpath,$(abspath .) -lsotto -lm

check: test_api
	./test_api
	@exported=$$(nm -D --defined-only libsotto.so | awk '$$2 == "T" || $$2 == "D" || $$2 == "R" {print $$3}' | grep -v '^sotto_' || true); \
	if [ -n "$$exported" ]; then echo "unexpected exports: $$exported"; exit 1; fi; \
	echo "exports: only sotto_*"

sotto.pc: sotto.pc.in
	sed -e 's|@PREFIX@|$(PREFIX)|' -e 's|@LIBDIR@|$(LIBDIR)|' -e 's|@INCDIR@|$(INCDIR)|' \
	    -e 's|@VERSION@|$(VERSION)|' $< > $@

install: libsotto.so libsotto.a sotto.pc
	install -d $(DESTDIR)$(LIBDIR)/pkgconfig $(DESTDIR)$(INCDIR)
	install -m 755 libsotto.so.$(VERSION) $(DESTDIR)$(LIBDIR)/
	ln -sf libsotto.so.$(VERSION) $(DESTDIR)$(LIBDIR)/$(SONAME)
	ln -sf libsotto.so.$(VERSION) $(DESTDIR)$(LIBDIR)/libsotto.so
	install -m 644 libsotto.a $(DESTDIR)$(LIBDIR)/
	install -m 644 sotto.h sotto_vlr.h $(DESTDIR)$(INCDIR)/
	install -m 644 sotto.pc $(DESTDIR)$(LIBDIR)/pkgconfig/

clean:
	rm -f *.o kissfft/*.o libsotto.a libsotto.so* sotto_enc sotto_dec test_api sotto_codebook_gen.c sotto.pc
	rm -rf tables.chk
	rm -f fixed/*.o fixed/sotto_dec_fx fixed/sotto_enc_fx fixed/sotto_dec_fx_arm fixed/sotto_enc_fx_arm
	rm -f fixed/sotto_dec_fx_m0 fixed/sotto_enc_fx_m0 fixed/sotto_vlr_dec_fx fixed/sotto_dec_fx_k6
	rm -f fixed/sotto_dec_fx_k6_rowgen
	rm -f fixed/sotto_slim_enc
	rm -rf rowgen.chk
	rm -f fixed/sotto_dec_fx_k6_synthstate
	rm -rf synthstate.chk
	rm -rf fixed/arm fixed/m0

.PHONY: all fixed check install clean tables check-tables
