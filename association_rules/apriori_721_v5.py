MIN_COVERAGE = 10   
MIN_CONF   = 0.0  
MIN_LIFT   = 1.0    
SHOW_LIFT  = 1.5   
ONLY_SINGLE = False 
USE_PAIRS  = True   
TOP_N      = 15    

import glob, os
try:
    from google.colab import drive
    drive.mount('/content/drive')
except Exception as e:
    print("드라이브 연결 건너뜀:", e)
found = [p for p in glob.glob('/content/**/sephora_arff_v9_apriori.zip', recursive=True)]
if found:
    ZIP_PATH = found[0]
else:
    from google.colab import files
    print("v9 zip을 못 찾았습니다. 아래 창에서 sephora_arff_v9_apriori.zip을 선택해 올려주세요.")
    up = files.upload()
    ZIP_PATH = [k for k in up if k.endswith('.zip')][0]
print("사용하는 파일:", ZIP_PATH)

import zipfile, io, re, math
import numpy as np, pandas as pd
from scipy.stats import fisher_exact

def read_arff(text):
    names, rows, data = [], [], False
    for line in text.splitlines():
        if not data:
            if line.lower().startswith("@attribute"):
                m = re.match(r"@attribute\s+('((?:[^'\\]|\\.)*)'|\S+)\s+\{0,1\}", line, re.I)
                names.append(m.group(2).replace("\\'", "'") if m.group(2) is not None else m.group(1))
            elif line.lower().startswith("@data"):
                data = True
        elif line.strip():
            rows.append(line.strip().split(","))
    a = np.array(rows, dtype=np.int8)
    return names[:-1], a[:, :-1].astype(bool), a[:, -1].astype(bool)

def H(p):
    return 0.0 if p <= 0 or p >= 1 else -(p*math.log2(p)+(1-p)*math.log2(1-p))

def infogain(x, y):
    N = len(y); py = y.mean(); n = x.sum()
    p1 = (x & y).sum()/n; p0 = ((~x) & y).sum()/(N-n); px = n/N
    return H(py) - (px*H(p1) + (1-px)*H(p0))

def bh(p):   
    p = np.asarray(p); n = len(p); o = np.argsort(p)
    q = p[o]*n/np.arange(1, n+1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    out = np.empty(n); out[o] = np.minimum(q, 1); return out

def rules_for(names, X, y):
    N = len(y); py = y.mean(); Xi = X.astype(np.int32); yi = y.astype(np.int32)
    rows = []
  
    cnt = Xi.sum(0); hit = Xi.T @ yi
    for j in range(len(names)):
        rows.append(((names[j],), cnt[j], hit[j]))
  
    if USE_PAIRS:
        keep = np.where(hit >= MIN_COVERAGE)[0]
        Xk = Xi[:, keep]
        C = Xk.T @ Xk                      
        Hh = (Xk*yi[:, None]).T @ Xk     
        for a in range(len(keep)):
            for b in range(a+1, len(keep)):
                if Hh[a, b] >= MIN_COVERAGE:
                    rows.append(((names[keep[a]], names[keep[b]]), C[a, b], Hh[a, b]))
    out = []
    for items, n, h in rows:
        if h < MIN_COVERAGE: continue
        conf = h/n; lift = conf/py
        if conf >= MIN_CONF and lift > MIN_LIFT:
            out.append((" + ".join(items), len(items), int(h), int(n), conf, lift))
    df = pd.DataFrame(out, columns=["성분", "개수", "coverage(맞은수)", "성분있는제품수", "accuracy(confidence)", "lift"])
    if len(df):
        p = []
        for h, n in zip(df["coverage(맞은수)"], df["성분있는제품수"]):
            tot_y = int(y.sum())
            p.append(fisher_exact([[h, n-h], [tot_y-h, (N-n)-(tot_y-h)]], alternative="greater")[1])
        df["p값"] = p
        df["BH보정p"] = bh(p)    
    return df

tags = {}
with zipfile.ZipFile(ZIP_PATH) as z:
    for fn in sorted(z.namelist()):
        if fn.endswith(".arff"):
            tags[re.search(r"apriori_(.+)\.arff", fn).group(1)] = read_arff(z.read(fn).decode("utf-8"))

summary = []
all_rules = {}
for tag, (names, X, y) in tags.items():
    df = rules_for(names, X, y)
    n_all = len(df)                                 
    n_bh = n_show = n_single = 0
    if len(df):
        sig = df[df["BH보정p"] < 0.05]             
        shown = sig[sig["lift"] >= SHOW_LIFT]         
        n_bh, n_show, n_single = len(sig), len(shown), int((shown["개수"] == 1).sum())
        df = shown[shown["개수"] == 1] if ONLY_SINGLE else shown
        df = df.reset_index(drop=True)
    ig = pd.Series({names[j]: infogain(X[:, j], y) for j in range(len(names))}).sort_values(ascending=False)
    if len(df):
        df = df.sort_values(["lift", "coverage(맞은수)"], ascending=[False, False]).reset_index(drop=True)
    all_rules[tag] = (df, ig)
    print(f"\n===== {tag} | 제품 {len(y)}개 | yes {int(y.sum())}개 ({y.mean():.1%}) | 속성 {len(names)}개 =====")
    print("-- 성분 → 태그 규칙 (lift 높은 순) --")
    print(df.head(TOP_N).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
    print("-- InfoGain 상위 10 --")
    print(ig.head(10).round(4).to_string())
    summary.append((tag, int(y.sum()), n_all, n_bh, n_show, n_single))

print("\n===== 요약 =====")
print(pd.DataFrame(summary, columns=["태그", "yes수", "후보 규칙 수", "보정 p<0.05", "그중 lift≥1.5", "그중 성분 1개"]).to_string(index=False))

with pd.ExcelWriter("apriori_721_result_v5.xlsx") as w:
    for tag, (df, ig) in all_rules.items():
        df.to_excel(w, sheet_name=tag[:28]+"_rules", index=False)
        ig.rename("InfoGain").to_frame().to_excel(w, sheet_name=tag[:24]+"_infogain")
print("저장됨: apriori_721_result_v5.xlsx")
