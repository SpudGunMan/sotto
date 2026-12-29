"""How few bits could the symbols take if the receiver helps? An experiment, not part of the codec.

    python nascosto/c1_phoneme/tools/measure_classes.py TIMIT_DIR GUTENBERG_DIR [--zipa DIR] [--words DIR]

The receiver hears the noisy voice itself. So the sender could name only a class of phones, chosen
so that the phones sharing a class sound unlike each other, and let the receiver pick within it
from what it hears (20 band levels and voicing, as C5's AnalogCue) and from which phones usually
follow each other. For several class counts this gives the bits for the class names and the phones
the receiver then gets wrong, on the eight human clips through a 300-2700 Hz channel with noise.

What flatters the result: the receiver is told where each phone starts and ends. What hurts it:
the classifier is small and learned from 120 sentences of NLTK's TIMIT sample. The classes come
from the other 40. Also given: what the recognizers make of the same noisy speech with no help.
SPDX-License-Identifier: MIT
"""
import argparse
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")      # four processes, one thread each
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.abspath(os.path.join(HERE, "..", "..", "..")), HERE]
import measure as E  # noqa: E402
import train_tables as T  # noqa: E402
from nascosto.c1_phoneme import corpus, oracle, recognizer, symbols as S  # noqa: E402

NAMES = "AA AE AH AW AY B CH D DH EH ER EY F G HH IH IY JH K L M N NG OW OY P R S SH T TH UH UW V W Y Z".split()
INDEX = {p: k for k, p in enumerate(NAMES)}
N = len(NAMES)
SNRS = (6, 3, 0, -3)


def band_pass(x):
    f = np.fft.rfft(x)
    hz = np.fft.rfftfreq(len(x), 1 / 16000)
    return np.fft.irfft(f / np.sqrt(1 + (300 / np.maximum(hz, 1)) ** 12) / np.sqrt(1 + (hz / 2700) ** 12), len(x))


def channel(x, snr, rng):
    y, n = band_pass(x), band_pass(rng.normal(0, 1, len(x)))
    return y + n * np.sqrt(np.mean(y ** 2) / np.mean(n ** 2)) * 10 ** (-snr / 20)


def cues(y):
    edges = 700 * (np.exp(np.linspace(np.log1p(280 / 700), np.log1p(2750 / 700), 22)) - 1)
    hz = np.arange(257) * 16000 / 512
    bank = np.maximum(0, np.minimum((hz - edges[:-2, None]) / np.diff(edges)[:-1, None], (edges[2:, None] - hz) / np.diff(edges)[1:, None]))
    x = np.concatenate([np.zeros(176), y, np.zeros(512)])
    f = np.lib.stride_tricks.sliding_window_view(x, 512)[::160][:len(y) // 160] * np.hanning(512)
    level = np.log10(np.abs(np.fft.rfft(f)) ** 2 @ bank.T + 1e-6)
    ac = np.fft.irfft(np.abs(np.fft.rfft(f, 1024)) ** 2)
    return np.c_[level - level.mean(), 3 * ac[:, 40:267].max(1) / (ac[:, 0] + 1e-9)]


def shape(c, a, b):
    a, b, n = a / 10, b / 10, len(c)

    def mean(s, e):
        s = int(np.clip(round(s), 0, n - 1))
        return c[s:int(np.clip(round(e), s + 1, n))].mean(0)
    w = (b - a) / 3
    return np.concatenate([mean(a - 6, a - 2), mean(a - 2, a), mean(a, a + w), mean(a + w, a + 2 * w), mean(a + 2 * w, b),
                           mean(b, b + 2), mean(b + 2, b + 6), [math.log(max(b - a, 1))]])


def hear(job):
    """Train on noisy TIMIT at one SNR; class odds for the held-out sentences and the clips."""
    snr, train, held, clips = job
    from sklearn.neural_network import MLPClassifier
    from sklearn.preprocessing import StandardScaler
    rng = np.random.default_rng(0)
    xs, ys = [], []
    for _ in range(3):
        for x, ph in train:
            c = cues(channel(x, snr + rng.uniform(-2, 2), rng))
            xs += [shape(c, a, b) for _, a, b in ph]
            ys += [INDEX[p] for p, _, _ in ph]
    sc = StandardScaler().fit(xs)
    net = MLPClassifier((256,), alpha=1.0, early_stopping=True, max_iter=60, random_state=0).fit(sc.transform(xs), ys)
    prior = np.bincount(ys, minlength=N) + 1.0

    def odds(items):
        out = []
        for x, ph in items:
            c = cues(channel(x, snr, rng))
            p = np.full((len(ph), N), 1e-6)
            p[:, net.classes_] = net.predict_proba(sc.transform([shape(c, a, b) for _, a, b in ph]))
            out.append((p, [INDEX[q] for q, _, _ in ph]))
        return out
    return odds(held), odds(clips), prior / prior.sum()


class NGram:
    """Kneser-Ney over phones or classes; floats will do here."""

    def __init__(self, seqs, order):
        self.order = order
        self.t = [{} for _ in range(order)]
        for q in seqs:
            for n in range(1, order + 1):
                for k in range(n - 1, len(q)):
                    d = self.t[n - 1].setdefault(tuple(q[k - n + 1:k]), {})
                    d[q[k]] = d.get(q[k], 0) + 1
        for n in range(order - 1):              # counts of contexts, below the top order
            new = {}
            for h, d in self.t[n + 1].items():
                e = new.setdefault(h[1:], {})
                for s in d:
                    e[s] = e.get(s, 0) + 1
            self.t[n].update(new)
        self.memo = {}

    def odds(self, h, size):
        h = tuple(h[-(self.order - 1):])
        if h not in self.memo:
            p = np.full(size, 1 / size)
            for n in range(len(h) + 1):
                d = self.t[n].get(h[len(h) - n:])
                if not d:
                    break
                total = sum(d.values())
                p = p * (0.75 * len(d) / total)
                for s, c in d.items():
                    p[s] += (c - 0.75) / total
            self.memo[h] = p
        return self.memo[h]


def split(confused, k):
    """Classes with the least confusion inside them: best of 200 local searches."""
    rng, w = np.random.default_rng(0), confused + confused.T
    np.fill_diagonal(w, 0)
    best = None
    for _ in range(200):
        c = rng.integers(0, k, N)
        moved = True
        while moved:
            moved = False
            for i in rng.permutation(N):
                cost = np.array([w[i][c == j].sum() for j in range(k)])
                if cost.min() < cost[c[i]] - 1e-9:
                    c[i], moved = cost.argmin(), True
        inside = sum(w[i][c == c[i]].sum() for i in range(N))
        if best is None or inside < best[0]:
            best = inside, c.copy()
    return best[1]


def pick(p, prior, lm, classes, sent, beam=60):
    paths = [(0.0, ())]
    for t in range(len(p)):
        ac, new = 0.6 * (np.log(p[t]) - np.log(prior)), {}
        ok = np.flatnonzero(classes == sent[t])
        for v, h in paths:
            q = np.log(lm.odds(h, N) + 1e-9)
            for y in ok:
                key, u = h[-(lm.order - 2):] + (int(y),), v + q[y] + ac[y]
                if key not in new or new[key][0] < u:
                    new[key] = u, h + (int(y),)
        paths = sorted(new.values(), reverse=True)[:beam]
    return paths[0][1]


def classes_row(job):
    k, text, heard, secs = job
    held = [o for o, _ in heard[0][0]]
    if k == N:
        classes = np.arange(N)
    elif k == 1:
        classes = np.zeros(N, int)
    else:
        classes = split(sum(p.T @ p for p in held), k)
    names = [[int(classes[i]) for i in q] for q in text]
    lm_c, lm = NGram(names, 7 if k < 10 else 5), NGram(text, 4)
    bits = sum(-math.log2(lm_c.odds([int(classes[i]) for i in y[:j]], k)[classes[y[j]]])
               for _, y in heard[0][1] for j in range(len(y))) if k > 1 else 0.0
    row = [k, round(bits / secs, 1)]
    for _, clips, prior in heard:
        got = [(pick(p, prior, lm, classes, classes[y]), y) for p, y in clips]
        row.append(round(100 * sum(a != b for h, y in got for a, b in zip(h, y)) / sum(len(y) for _, y in got), 1))
    return row, [" ".join(NAMES[i] for i in np.flatnonzero(classes == j)) for j in range(k)] if 1 < k < 9 else None


# vowels merged into 7 sorts, 3 sorts, one: what a receiver hearing the formants might restore
SEVEN = dict(zip("iɪᵻeɛæaɑɒʌɔoʊuəɚɜɐᵊ", "iiiɛɛæɑɑɑɑɔɔuuəəəəə"))
VOWELS = {"all": {}, "7": SEVEN, "3": {k: dict(zip("iɛæɑɔuə", "iiɑɑuuɑ"))[v] for k, v in SEVEN.items()},
          "1": dict.fromkeys(SEVEN, "ə")}


def vowel_row(job):
    """Bits per second of the whole symbol stream (marks included) and of bare phones."""
    name, text, secs = job
    to, row = {S.ID[a]: S.ID[b] for a, b in VOWELS[name].items()}, [name]
    for bare in (False, True):
        def cut(q):
            return [to.get(i, i) for i in q if not (bare and (i in S.STRESS or i in (S.LONG, S.SPACE)))]
        lm, bits = NGram([cut(q) for q in text], 5), 0.0
        for ev in oracle.reference_events().values():
            q = cut([e.ph_id for e in ev])
            bits -= sum(math.log2(lm.odds(q[:k], 64)[q[k]]) for k in range(1, len(q)))
        row.append(round(bits / secs, 1))
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("timit")
    ap.add_argument("gutenberg")
    ap.add_argument("--zipa")
    ap.add_argument("--words")
    a = ap.parse_args()
    known = [(x, [(p, s, e) for p, s, e in ((E.folded([p])[0], s, e) for p, s, e in ph)]) for x, _, ph in E.timit(a.timit)]
    train = [u for k, u in enumerate(known) if k % 4]
    held = known[::4]
    ref = oracle.reference_events()
    clips = [(x, [(E.folded([p])[0], s, e) for p, s, e in E.phones(ref[c])]) for c, x in corpus.clips()]
    secs = sum(len(x) for x, _ in clips) / 16000
    tokens = T.corpus(a.gutenberg)
    with mp.Pool(4) as pool:
        E.table(["vowels kept apart", "bps with marks", "bps, phones only"],
                pool.map(vowel_row, [(v, tokens, secs) for v in VOWELS], 1))
    text = [[INDEX[p] for p in E.folded(S.to_phones(u))] for u in tokens]
    with mp.Pool(4) as pool:
        heard = pool.map(hear, [(s, train, held, clips) for s in SNRS])
        rows = pool.map(classes_row, [(k, text, heard, secs) for k in (N, 12, 8, 6, 4, 3, 2, 1)], 1)
    E.table(["classes", "bps for the class names", *(f"phones wrong at {s} dB, %" for s in SNRS)], [r for r, _ in rows])
    for (k, *_), names in rows:
        if names:
            print(k, "classes:", " | ".join(names))
    for cls, folder in ((recognizer.CtcPhones, a.zipa), (recognizer.CtcWords, a.words)):
        if folder:
            rec, out = cls(folder), []
            for s in SNRS:
                rng = np.random.default_rng(0)
                out.append(E.compare([([(p, b, e) for p, b, e in ph], E.phones(recognizer.recognize(rec, 0.5 * channel(x, s, rng).astype(np.float32))))
                                      for x, ph in clips])["per"])
            print(cls.__name__, "on the noisy speech alone, phone errors in %:", dict(zip(SNRS, out)))


if __name__ == "__main__":
    main()
