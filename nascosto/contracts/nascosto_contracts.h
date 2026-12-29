/* nascosto_contracts.h: Frozen C99 binary/ABI contracts matching nascosto/contracts/schemas.py
 * for the Wave 3 desktop C99 port and ESP32-S3 embedded endpoint.
 *
 * Phoneme IDs (0..63) match tts/stts_ref.py SYMBOLS and c/tts/stts_net.h directly.
 * Envelope bands rk_q8[20] match c/tts/stts_net.h dframe_t.rk[20] (dB Q8, zero mean).
 * SPDX-License-Identifier: MIT */
#ifndef NASCOSTO_CONTRACTS_H
#define NASCOSTO_CONTRACTS_H
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define NASCOSTO_CONTRACT_VER 3u
#define NASCOSTO_SR_HZ 16000u
#define NASCOSTO_HOP_MS 10u
#define NASCOSTO_HOP_SAMPLES 160u
#define NASCOSTO_SLOT_MS 32u
#define NASCOSTO_SLOT_SAMPLES 512u
#define NASCOSTO_MAX_BITS 48u
#define NASCOSTO_HISS_BITS 120u
#define NASCOSTO_HISS_LLR_PER_NAT 64u
#define NASCOSTO_VOCAB 64u
#define NASCOSTO_RK_BANDS 20u

typedef struct {
  uint8_t ph_id;      /* 0..63 SottoTTS symbol ID */
  uint8_t conf_q8;    /* 0..255 */
  uint16_t start_ms;  /* utterance-relative ms */
  uint16_t dur_ms;    /* >= 1 ms */
} nasc_phoneme_t;

typedef struct {
  uint32_t slot_idx;
  uint8_t voiced;
  uint8_t n_bits;     /* 0, 2, 4, or 48 */
  uint8_t bits[NASCOSTO_MAX_BITS];
} nasc_wm_tx_t;

typedef struct {
  uint32_t slot_idx;
  uint8_t voiced_prob_q8;
  uint8_t n_bits;     /* 0, 2, 4, or 48 */
  int8_t llr[NASCOSTO_MAX_BITS]; /* [-127, 127], 0 = erasure */
  uint16_t f0_q4;     /* Hz * 16 */
  int16_t df_q4;      /* SSB CFO Hz * 16 */
  int16_t snr_q8;     /* dB * 256 */
} nasc_wm_rx_t;

/* The hiss (c3_wm_tx/HISS.md): beside a slot's nasc_wm_tx_t, in voiced slots and others alike. */
typedef struct {
  uint32_t slot_idx;
  uint8_t bits[NASCOSTO_HISS_BITS];
} nasc_hiss_tx_t;

typedef struct {
  uint32_t slot_idx;
  int8_t llr[NASCOSTO_HISS_BITS]; /* [-127, 127], 1/64 nat, >0 favors 1, 0 = erasure */
  int16_t df_q4;      /* SSB CFO Hz * 16 */
  int16_t snr_q8;     /* dB * 256 */
} nasc_hiss_rx_t;

typedef struct {
  uint32_t frame_idx;
  uint16_t f0_q4;     /* Hz * 16 (0 = unvoiced) */
  int16_t df_q4;      /* Hz * 16 */
  uint8_t voiced_q8;  /* 0..255 */
  int16_t energy_q8;  /* dB * 256 */
  int16_t snr_q8;     /* dB * 256 */
  int16_t rk_q8[NASCOSTO_RK_BANDS];      /* Sotto 20-band log envelope, dB Q8 */
  int16_t rk_snr_q8[NASCOSTO_RK_BANDS];  /* per-band SNR reliability, dB Q8 */
} nasc_cue_t;

#ifdef __cplusplus
}
#endif
#endif
