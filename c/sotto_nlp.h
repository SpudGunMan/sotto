/*
 * Non-linear pitch estimator declarations.
 * Written from docs/sinusoidal-core.md.
 * SPDX-License-Identifier: MIT
 */

#ifndef SOTTO_NLP_H
#define SOTTO_NLP_H

#include "sotto_fft.h"
#include "sotto_model.h"

struct sm_nlp;

struct sm_nlp *sm_nlp_create(void);
void sm_nlp_destroy(struct sm_nlp *s);
float sm_nlp(struct sm_nlp *s, const float Sn[SM_M], float *pitch, float *prev_f0);

#endif
