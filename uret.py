# Bölüm seslendirme: Chatterbox Multilingual V3, CPU. Kullanım: python uret.py <kurs> <bolum>
import sys, json, re, time, subprocess, os
import numpy as np, torch, librosa, soundfile as sf
from norm import norm
K, BL = sys.argv[1], sys.argv[2]
AYAR = dict(exaggeration=0.65, cfg_weight=0.35)
torch.set_num_threads(4); torch.manual_seed(7)
try:
    import perth
    if getattr(perth, 'PerthImplicitWatermarker', None) is None:
        perth.PerthImplicitWatermarker = perth.DummyWatermarker
except Exception as e:
    print('perth:', e)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
t0 = time.time()
for i in range(4):
    try:
        model = ChatterboxMultilingualTTS.from_pretrained(device='cpu', t3_model='v3'); break
    except Exception as e:
        print('yukleme hatasi', i, repr(e)[:300]); time.sleep(30)
        if i == 3: raise
print('model yuklendi', round(time.time() - t0), 'sn', flush=True)
SR = model.sr
model.prepare_conditionals('ref.flac', exaggeration=AYAR['exaggeration'])
M = json.load(open('metin/%s.json' % K, encoding='utf-8'))
TIP, PS = M['tip'], M['b'][BL]
def bol(s, n):
    if len(s) <= n: return [s]
    out, cur = [], ''
    for x in re.split(r'(?<=[,;:])\s+', s):
        if cur and len(cur) + len(x) + 1 > n: out.append(cur); cur = x
        else: cur = (cur + ' ' + x).strip()
    if cur: out.append(cur)
    son = []
    for x in out:
        while len(x) > n + 40:
            i = x.rfind(' ', 0, n); i = i if i > 0 else n
            son.append(x[:i]); x = x[i:].strip()
        son.append(x)
    return son
def parcala(p, n=210):
    out, cur = [], ''
    for s0 in re.split(r'(?<=[.!?])\s+', p.strip()):
        for s in bol(s0, n):
            if cur and len(cur) + len(s) + 1 > n: out.append(cur); cur = s
            else: cur = (cur + ' ' + s).strip()
    if cur: out.append(cur)
    return out
LOG = []
def uret(txt):
    en_iyi = None
    for dene in range(4):
        torch.manual_seed(7 + dene * 101)
        w = model.generate(txt, language_id='tr', **AYAR).squeeze().numpy().astype(np.float32)
        w, _ = librosa.effects.trim(w, top_db=40)
        hiz = len(txt) / max(0.1, len(w) / SR)
        print('  deneme', dene, round(len(w) / SR, 1), 'sn', round(hiz, 1), 'kar/sn', flush=True)
        if en_iyi is None or abs(hiz - 14.5) < abs(en_iyi[1] - 14.5): en_iyi = (w, hiz, dene)
        if 10.5 <= hiz <= 20.5: break
    return en_iyi
def duzey(y):
    e = librosa.feature.rms(y=y, frame_length=1024, hop_length=512)[0]
    r = np.sqrt(np.mean(e[e > e.max() * 0.1] ** 2)) if len(e) else 0.05
    g = 0.075 / max(r, 1e-4)
    g = min(g, 0.97 / max(1e-6, np.abs(y).max()))
    return y * g
def paragraf(p, pi):
    ses = []
    for ci, c in enumerate(parcala(norm(p))):
        print(pi, ci + 1, len(c), 'karakter', flush=True)
        w, hiz, dene = uret(c)
        LOG.append(dict(p=pi, c=ci + 1, n=len(c), sn=round(len(w) / SR, 2), hiz=round(hiz, 1), dene=dene))
        ses.append(duzey(w)); ses.append(np.zeros(int(SR * 0.32), np.float32))
    ses[-1] = np.zeros(int(SR * 0.5), np.float32)
    return np.concatenate(ses)
def yaz(y, ad):
    sf.write('t.wav', y, SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 't.wav', '-ac', '1', '-ar', '24000', '-b:a', '48k', ad], check=True)
D = 'out/' + K; os.makedirs(D, exist_ok=True); t1 = time.time(); top = 0
if TIP == 'spl':
    for pi, p in enumerate(PS, 1):
        y = paragraf(p, pi); top += len(y) / SR
        yaz(y, '%s/b%s-%d.mp3' % (D, BL, pi))
else:
    y = np.concatenate([paragraf(p, pi) for pi, p in enumerate(PS, 1)]); top = len(y) / SR
    yaz(y, '%s/%s.mp3' % (D, BL))
g = time.time() - t1
json.dump(dict(k=K, b=BL, sn=round(top, 1), uretim=round(g), parca=LOG), open('%s/_log-%s.json' % (D, BL), 'w'), ensure_ascii=False)
print('OZET ses %.1f sn, uretim %.0f sn, oran %.2f' % (top, g, g / max(top, 1)))
