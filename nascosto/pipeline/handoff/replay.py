"""Try a block layout on recorded soft values, in seconds, without running C3 to C5 again.

    python -m nascosto.pipeline.handoff.replay record DIR 100      6 minutes on 4 cores; 100 is the noise seed
    python -m nascosto.pipeline.handoff.replay try DIR now 0 3.2 5

`record` sends random bits in every slot and keeps each soft value times the sign it should have had. `try` lays any
code's bits over them. `now` is the link as it is; a number is interleave.py with that min_block_info (0 sends everything).
It comes within a few packets of linkbench, not exactly: every slot is marked here. A bench tool, not part of the pipeline.
SPDX-License-Identifier: MIT
"""
import glob
import multiprocessing as mp
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np  # noqa: E402


def record(job):
    from nascosto.c4_channel import HfSsbChannel
    from nascosto.c7_eval import runner as C7
    from nascosto.contracts import ChannelConfig, HissSlotTx, WmSlotTx, HISS_LLR_PER_NAT
    from nascosto.c3_wm_tx import PitchPhaseEmbedder, TrebleLift
    from nascosto.c2_fec import slot_weights
    from nascosto.pipeline.link import Receiver
    folder,clip,snr,fad,seed=job
    p=os.path.join(folder,f"{clip}_{snr:g}_{fad}_{seed}.npz")
    if os.path.exists(p): return p
    pcm=np.asarray(dict(C7.load_corpus())[clip],float); lifted=TrebleLift().push(pcm); c3=PitchPhaseEmbedder(); n=len(pcm)//512
    mask=c3.voiced_mask(lifted)[:n]; w=slot_weights(lifted,mask)
    b=np.random.default_rng(seed).integers(0,2,(n,168))
    z=c3.embed(lifted,[WmSlotTx(j,True,48,tuple(b[j,120:].tolist())) if v else WmSlotTx(j,False,0) for j,v in enumerate(mask)],
        hiss=[HissSlotTx(j,tuple(b[j,:120].tolist())) for j in range(n)])
    cond=C7.condition_key("ssb_crystal8",fad,50.0)
    cfg=ChannelConfig(snr_db=snr,cfo_hz=50.0,filter_preset="ssb_crystal8",fading_profile=fad,seed=C7.point_seed(clip,cond,snr,seed))
    h=Receiver().listen(np.asarray(HfSsbChannel().apply(z,cfg),np.float32))
    L=np.zeros((n+2,168),np.float32); sg=2.0*b-1; row=-1
    if h.locked:
        # slot offset (C5 may call the sender's slot 0 slot -1 or 1): the one that agrees best
        best=None
        for d in (-1,0,1):
            M=np.zeros((n,168),np.float32)
            for s in h.hiss:
                j=s.slot_idx+d
                if 0<=j<n and len(s.llr)==120: M[j,:120]=np.array(s.llr)/HISS_LLR_PER_NAT*sg[j,:120]
            for s in h.modeh:
                j=s.slot_idx+d
                if 0<=j<n and len(s.llr)==48: M[j,120:]=np.array(s.llr)/16*sg[j,120:]
            t=M[:,:120].sum()
            if best is None or t>best[0]: best=(t,M)
        L=best[1]
    np.savez_compressed(p,llr=L[:n],w=w,mask=np.array(mask),locked=h.locked)
    return p


def try_out(a):
    f,mode=a
    from nascosto.pipeline.handoff import interleave as I
    from nascosto.c2_fec import hiss_fec as H
    from nascosto.pipeline import linkbench as B
    from nascosto.pipeline.link import PipelineConfig, fit_budget
    from nascosto.c2_fec import plan_spans
    d=np.load(f); A=d['llr']; w=d['w']; mask=d['mask']; n=len(A)
    clip,snr,fad,seed=re_(f)
    cfg=PipelineConfig(); pk=[p.ljust(16,b"\0") for p in cfg.codec().packets(B.events(clip))]
    t=time.time(); sg=lambda bits: A*(2.0*bits-1)
    if mode=="now":
        b=fit_budget(w,cfg.spans,len(pk)); fec=cfg.fec(b); m=min(len(pk),len(plan_spans(w,cfg.spans,b)))
        g,_=fec._grid_adaptive(b"".join(pk[:m]),w); bits=np.zeros((n,168),np.uint8); bits[:len(g)]=g
        L=sg(bits); L[len(g):]=0
        dec=H.HissDecoder(cfg.fec().cfg,0); dec.start=0; dec.llr=L.astype(np.float32)*1.0
        dec.llr[:,120:]=np.tanh(dec.llr[:,120:]*.6)
        out=[x.payload for x in dec.flush()]
    else:
        c=I.InterleaveConfig(min_block_info=float(mode))
        gr=I.plan(w,len(pk),c); m=sum(x.n_blocks for x in gr); 
        L=sg(I.encode(pk[:m],gr,n,c)) if m else A*0; 
        L=L.copy(); L[:,120:]=np.tanh(L[:,120:]*.6)
        out=[x.payload for x in I.decode(L,0,c)]
    ok=sum(1 for x in out if x in pk[:m]); 
    return mode,fad,snr,len(pk),m,ok,len(out)-ok,time.time()-t,bool(d['locked'])
def re_(f):
    b=os.path.basename(f)[:-4]; clip=next(c for c in ("female_libri198","libri_2428_m","libri_251_m","libri_3081_f","libri_3536_f","libri_6313_f","libri_652_m","libri_777_m") if b.startswith(c+"_"))
    r=b[len(clip)+1:]; s,rest=r.split("_",1); fad,seed=rest.rsplit("_",1); return clip,float(s),fad,int(seed)


def main():
    what, folder, *rest = sys.argv[1:]
    with ProcessPoolExecutor(min(8, os.cpu_count() or 1), mp.get_context("spawn")) as ex:
        if what == "record":
            from nascosto.c7_eval import runner as C7
            os.makedirs(folder, exist_ok=True)
            jobs = [(folder, c, s, f, int(x)) for x in rest for s in (3.0, 0.0, 6.0, 9.0, -3.0)
                    for f in ("none", "watterson_good") for c, _ in C7.load_corpus()]
            print("recorded", len(list(ex.map(record, jobs))))
            return
        files = sorted(glob.glob(os.path.join(folder, "*.npz")))
        rows = list(ex.map(try_out, [(f, m) for f in files for m in rest]))
    for m in rest:
        for fad in ("none", "watterson_good"):
            r = [x for x in rows if x[0] == m and x[1] == fad]
            cells = []
            for s in sorted({x[2] for x in r}):
                g = [x for x in r if x[2] == s]
                cells.append(f"{s:g} dB: {sum(x[5] for x in g)} of {sum(x[3] for x in g)} (sent {sum(x[4] for x in g)})")
            print(f"{m:5s} {fad:15s}", "  ".join(cells), " wrong", sum(x[6] for x in r))


if __name__ == "__main__":
    main()
