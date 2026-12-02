#!/usr/bin/env python3
"""Exploratory civil Raman classification: nested leave-one-device-out.
All selection uses source devices only. Fixed grid, no target calibration.
NeAr is a calibration lamp, not a material class. No extrapolation.
"""
import csv, json, sys, collections
from pathlib import Path
import numpy as np
from sklearn.linear_model import RidgeClassifier
from sklearn.svm import LinearSVC

root=Path(sys.argv[1])
materials=["agar","cyclohexane","gelatin","paracetamol","polystyrene"]
grid=np.arange(600.,1700.1,5.)
records=[]; rejected=collections.Counter(); counts=collections.Counter()
def unit(x):
    x=x-x.mean()
    d=np.linalg.norm(x)
    return x/d if d>1e-12 else None
for mat in materials:
    with (root/f"meta_{mat}.csv").open(newline="") as a,(root/f"wn_{mat}.csv").open(newline="") as b,(root/f"spec_{mat}.csv").open(newline="") as c:
        meta=csv.DictReader(a); wx=csv.reader(b); sy=csv.reader(c)
        assert next(wx)==next(sy)
        from itertools import zip_longest
        for md,xx,yy in zip_longest(meta,wx,sy):
            assert md is not None and xx is not None and yy is not None and len(xx)==len(yy)==3151
            d=str(md["devID"]); typ=md["type"]; key=(d,typ,mat)
            counts[key]+=1
            x=np.fromstring(",".join(xx).replace("NA","nan"),sep=",")
            y=np.fromstring(",".join(yy).replace("NA","nan"),sep=",")
            if len(x)!=3151 or len(y)!=3151: rejected[key,"parse"]+=1; continue
            good=np.isfinite(x)&np.isfinite(y); x=x[good]; y=y[good]
            if len(x)<2 or np.any(np.diff(x)<=0): rejected[key,"axis"]+=1; continue
            if x[0]>grid[0] or x[-1]<grid[-1]: rejected[key,"coverage"]+=1; continue
            lo=np.searchsorted(x,grid[0],side="right")-1; hi=np.searchsorted(x,grid[-1],side="left")
            if np.max(np.diff(x[lo:hi+1]))>20: rejected[key,"gap"]+=1; continue
            z=np.interp(grid,x,y); f=unit(z); g=unit(np.diff(z))
            if f is None or g is None: rejected[key,"flat"]+=1; continue
            records.append((d,typ,mat,f,g))
methods=["cosine","derivative_cosine","ridge","derivative_ridge","linear_svm","derivative_svm"]
def build(groups, method):
    fi=int(method.startswith("derivative"))
    X=np.stack([g[fi] for g in groups.values()])
    Y=np.array([k[1] for k in groups])
    if len(set(Y))<2: raise ValueError("insufficient classes")
    if method.endswith("cosine"):
        labels=np.array(sorted(set(Y)))
        C=np.stack([X[Y==l].mean(axis=0) for l in labels])
        C/=np.maximum(np.linalg.norm(C,axis=1,keepdims=True),1e-12)
        return lambda z: labels[np.argmax(z@C.T,axis=1)]
    weights=np.array([1/(Y==l).sum() for l in Y]); weights*=len(Y)/weights.sum()
    model=RidgeClassifier(alpha=0.1) if method.endswith("ridge") else LinearSVC(C=10,dual="auto",random_state=0,max_iter=10000)
    model.fit(X,Y,sample_weight=weights)
    return model.predict
report=[]; selected=collections.Counter()
for typ in sorted(set(k[1] for k in counts)):
    rr=[r for r in records if r[1]==typ]
    grouped=collections.defaultdict(list)
    for d,t,m,f,g in rr: grouped[d,m].append((f,g))
    groups={k:(np.stack([v[0] for v in rows]).mean(axis=0),np.stack([v[1] for v in rows]).mean(axis=0)) for k,rows in grouped.items()}
    for target in sorted(set(d for d,t,m in counts if t==typ),key=int):
        tr={k:v for k,v in groups.items() if k[0]!=target}
        te={k:v for k,v in grouped.items() if k[0]==target}
        if len(set(k[0] for k in tr))<2 or len(set(k[1] for k in tr))<2 or not te:
            report.append({"type":typ,"target":target,"status":"UNTESTABLE","accepted":sum(map(len,te.values()))}); continue
        scores={}
        for method in methods:
            fi=int(method.startswith("derivative")); devscores=[]
            for inner in sorted(set(k[0] for k in tr)):
                itr={k:v for k,v in tr.items() if k[0]!=inner}; ite={k:v for k,v in tr.items() if k[0]==inner}
                if len(set(k[1] for k in itr))<2: continue
                predict=build(itr,method)
                pred=predict(np.stack([v[fi] for v in ite.values()]))
                devscores.append(float(np.mean(pred==np.array([k[1] for k in ite]))))
            scores[method]=float(np.mean(devscores)) if devscores else -1.
        chosen=max(methods,key=lambda m:scores[m]); selected[typ,chosen]+=1
        output={}
        for method in methods:
            fi=int(method.startswith("derivative")); predict=build(tr,method); per={}
            for (d,m),rows in te.items():
                pred=predict(np.stack([v[fi] for v in rows]))
                per[m]={"n":len(rows),"correct":int(np.sum(pred==m))}
            output[method]={"macro_accuracy":float(np.mean([v["correct"]/v["n"] for v in per.values()])),"per_material":per}
        report.append({"type":typ,"target":target,"status":"TESTED","source_devices":len(set(k[0] for k in tr)),"accepted":sum(map(len,te.values())),"adaptive_method":chosen,"inner_scores":scores,"methods":output,"adaptive":output[chosen]})
result={"source":"https://doi.org/10.5281/zenodo.4152953","scope":"Exploratory civil Raman material recognition; no TES or calibration-accuracy claim. Fixed 600-1700 cm^-1, raw and other measurement types separate. Training group means weighted equally by class; inner selection on held source-device group means, outer on individual held-device spectra. Correlated repeats not independent. No target fitting. NeAr excluded from classifier, retained in archive.","total_material_spectra":sum(counts.values()),"accepted":len(records),"rejections":[{"device":k[0][0],"type":k[0][1],"material":k[0][2],"reason":k[1],"count":v} for k,v in rejected.items()],"counts":[{"device":k[0],"type":k[1],"material":k[2],"count":v} for k,v in counts.items()],"report":report}
summary={}
for typ in sorted(set(r["type"] for r in report)):
    rows=[r for r in report if r["type"]==typ and r["status"]=="TESTED"]
    if not rows: continue
    base={m:float(np.mean([r["methods"][m]["macro_accuracy"] for r in rows])) for m in methods}
    delta=[r["adaptive"]["macro_accuracy"]-r["methods"]["cosine"]["macro_accuracy"] for r in rows]
    summary[typ]={"tested_devices":len(rows),"accepted":sum(r["accepted"] for r in rows),"fixed_methods":base,"adaptive":float(np.mean([r["adaptive"]["macro_accuracy"] for r in rows])),"wins_vs_cosine":sum(d>1e-12 for d in delta),"ties_vs_cosine":sum(abs(d)<=1e-12 for d in delta),"losses_vs_cosine":sum(d< -1e-12 for d in delta),"worst_delta_vs_cosine":min(delta)}
result["summary"]=summary
(root/"benchmark.json").write_text(json.dumps(result,indent=2))
print("BENCHMARK_SUMMARY "+json.dumps({"accepted":len(records),"total":sum(counts.values()),"summary":summary,"tested_unique_devices":len(set(r["target"] for r in report if r["status"]=="TESTED"))}),flush=True)
