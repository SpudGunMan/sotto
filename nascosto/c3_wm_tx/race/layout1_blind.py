"""Layout version 1 (C3 as merged) read in noise with the receiver's own pitch, for comparison with
blind.py. Marked slots and junk are counted the same way. SPDX-License-Identifier: MIT"""
from nascosto.c3_wm_tx.race.race import *
from nascosto.c3_wm_tx import loopback, PitchPhaseEmbedder; from nascosto.c3_wm_tx.measure import bits_for
import nascosto.c3_wm_tx.pitch as P
def one(a):
    J=np.random.default_rng(5)
    p,U,nb=a; x=load(p); n=len(x)//512; e=PitchPhaseEmbedder(); sl=bits_for(n,nb,1); y=ssb(e.embed(x,sl).astype(float)); m=e.marked(); o={}
    for snr in (6,3,0):
        g=np.sqrt(np.mean(y**2)/10**(snr/10)*8000/2400); r=y+ssb(g*np.random.default_rng(99).standard_normal(len(y)))
        P.PitchTracker.unvoiced=U; rx=loopback.read(r,nb,raw=True); P.PitchTracker.unvoiced=.42
        o[snr]=[(v/g,b) for q,s,mm in zip(rx,sl,m) if mm and len(q) for v,b in zip(q,s.bits)]+[(v/g,J.integers(0,2)) for q,mm in zip(rx,m) if not mm for v in q]
    return o,len(x)/16000
if __name__=='__main__':
    paths=[os.path.join(DATA,c['path']) for c in json.load(open(os.path.join(DATA,'corpus_manifest.json')))['clips']]
    with ProcessPoolExecutor(2) as pool:
        for U in (.42,.25):
            r=list(pool.map(one,[(p,U,4) for p in paths])); sec=sum(q[1] for q in r)
            for snr in (6,3,0):
                a=np.array([v for q in r for v in q[0][snr]]); print('layout1 own pitch U',U,snr,'dB %.1f bit/s, err %.2f of %.0f read'%(information(a[:,0],a[:,1])/sec,np.mean((a[:,0]>0)!=(a[:,1]>0)),len(a)/sec),flush=True)
