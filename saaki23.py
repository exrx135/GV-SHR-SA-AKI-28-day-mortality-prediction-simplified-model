"""Frozen Extra Trees inference. No training, network access or pickle loading."""
import base64
from io import BytesIO
from pathlib import Path
import math
import statistics
import lzma

import numpy as np
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

FIELDS = tuple("insulin hr sbp dbp map rr lactate ph hgb rdw hco3 mchc pt ptt anion_gap bun sodium potassium chloride creat platelets shr gv".split())
CONTEXT = b"SA-AKI-23-ET-5x180-20261212-v1"
UNITS = dict(zip(FIELDS, ("","bpm","mmHg","mmHg","mmHg","/min","mmol/L","","g/dL","%","mmol/L","g/dL","s","s","mmol/L","mg/dL","mmol/L","mmol/L","mmol/L","mg/dL","10³/µL","","%")))
VITALS = ("hr","rr","sbp","dbp","map")
BLOOD = ("hgb","mchc","rdw","platelets","pt","ptt")
CHEM = ("lactate","ph","hco3","anion_gap","bun","creat","sodium","potassium","chloride")
EXAMPLE = dict(zip(FIELDS, (1,89,116,61,79,21,2.1,7.36,10.2,15.4,22,33,14.8,32,13,31,139,4.1,104,1.8,184,1.24,24.5)))
assert sorted(FIELDS) == sorted(VITALS+BLOOD+CHEM+("insulin","shr","gv"))

def glycemic(admission, hba, glucose):
    if admission is None or hba is None or not 0 < admission < 10000 or not 46.7/28.7 < hba <= 100:
        raise ValueError("Invalid SHR components")
    if len(glucose) < 3 or not all(0 < v < 10000 for v in glucose):
        raise ValueError("Invalid glucose series")
    return admission/(28.7*hba-46.7),100.0*statistics.stdev(glucose)/statistics.mean(glucose)

def _unpack_arrays(raw):
    """Decode either the original archive or an equivalent packed tree stream."""
    packed = raw.startswith(b"SAET2")
    if packed:
        raw = lzma.decompress(raw[5:], memlimit=64*1024*1024)
    with np.load(BytesIO(raw), allow_pickle=False) as data:
        a = {k: data[k] for k in data.files}
    if not packed:
        return a
    features = a["feature"]
    interior = features >= 0
    values = np.empty(len(features), dtype=np.float64)
    values[interior] = a.pop("threshold")
    values[~interior] = a.pop("leaf")[a.pop("code")]
    # Trees are stored in pre-order, with the left child next in the stream.
    # Decode the subtree offsets from node types without storing duplicate indices.
    jumps = np.zeros(len(features), dtype=np.int32)
    stack = []
    for i in range(len(features)-1, -1, -1):
        if interior[i]:
            left, right = stack.pop(), stack.pop()
            if left != i+1 or right <= left or features[i] >= len(FIELDS):
                raise ValueError("Invalid tree")
            jumps[i] = right-i
        stack.append(i)
    a["roots"] = np.asarray(stack[::-1], dtype=np.int32).reshape(5,180)
    a["jump"] = jumps
    a["value"] = values
    return a


class ResearchModel:
    def __init__(self, path: Path | bytes, key: str):
        sealed=path if isinstance(path,bytes) else path.read_bytes()
        keybytes=base64.b64decode(key.strip(),validate=True)
        if len(keybytes)!=32:
            raise ValueError("Configuration error")
        raw=AESGCM(keybytes).decrypt(sealed[:12],sealed[12:],CONTEXT)
        self.arrays=_unpack_arrays(raw)
        a=self.arrays
        if tuple(a["names"])!=FIELDS or a["roots"].shape!=(5,180) or a['scale'].shape!=(5,23):
            raise ValueError("Wrong model version")
        self.low,self.high=a["limits"]
        self.median=a["center"]
        self.stage=[]
        for i in range(5):
            order=a[f"order{i}"]
            self.stage.append([(int(o[0]),o[1:].astype(int),coef[:-1],coef[-1])
                                for o,coef in zip(order,a[f"coef{i}"])])

    def check(self, values):
        missing=[]; extrapolation=[]; invalid=[]
        for j,name in enumerate(FIELDS):
            v=values.get(name)
            if v is None:
                (invalid if name in ("insulin","shr","gv") else missing).append(name)
                continue
            if (not math.isfinite(v) or abs(v)>1e6 or (name=='insulin' and v not in (0,1))
                or (name=='ph' and not 0<v<=14) or (name=='rdw' and v>100)
                or (name not in ('anion_gap','insulin','gv','platelets','lactate','bun','hco3','rr') and v<=0)
                or (name!='anion_gap' and v<0)):
                invalid.append(name)
            elif v<self.low[j] or v>self.high[j]:
                extrapolation.append(name)
        if values.get('sbp') is not None and values.get('dbp') is not None and values['sbp']<values['dbp']:
            invalid.extend(['sbp','dbp'])
        return missing,extrapolation,list(dict.fromkeys(invalid))

    def batch(self, raw):
        a=self.arrays
        raw=np.asarray(raw,dtype=np.float64)
        if raw.ndim!=2 or raw.shape[1]!=len(FIELDS) or np.isinf(raw).any():
            raise ValueError("Invalid shape or infinity")
        missing=np.isnan(raw)
        calculations=[]
        for i in range(5):
            x=np.where(missing,a['initial'][i],raw)
            for target,near,coeff,constant in self.stage[i]:
                fill=missing[:,target]
                if fill.any():
                    x[fill,target]=x[fill][:,near]@coeff+constant
            x=np.where(missing,np.clip(x,self.low,self.high),x)
            x[missing[:,0],0]=(x[missing[:,0],0]>.5).astype(float)
            x=((x-a['mean'][i])/a['scale'][i]).astype(np.float32)
            leaf=np.broadcast_to(a['roots'][i],(len(x),180)).copy()
            while True:
                split=a['feature'][leaf]
                r,t=np.nonzero(split>=0)
                if not len(r):
                    break
                node=leaf[r,t]
                left=x[r,split[r,t]]<=a['value'][node]
                leaf[r,t]=np.where(left,node+1,node+a['jump'][node])
            calculations.append(a['value'][leaf].mean(axis=1))
        return np.array(calculations).T

    def score(self,values):
        missing,warn,errors=self.check(values)
        if errors or len(missing)==20:
            raise ValueError("Incomplete request")
        row=[values.get(f) for f in FIELDS]
        result=self.batch([row])[0]
        if not np.isfinite(result).all() or np.min(result)<0 or np.max(result)>1:
            raise ArithmeticError("Invalid probability")
        return float(result.mean()),missing,warn
