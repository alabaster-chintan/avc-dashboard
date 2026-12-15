import sys, json, wave, subprocess, os
sys.path.insert(0, '/home/claude/videos'); from story import STORIES
from piper import PiperVoice
from piper.config import SynthesisConfig
v = PiperVoice.load('/home/claude/videos/voice/en_US-lessac-medium.onnx')
cfg = SynthesisConfig(length_scale=1.07, noise_scale=0.6, noise_w_scale=0.8)
meta = {}
for st in STORIES:
    os.makedirs(f'audio/{st["slug"]}', exist_ok=True); meta[st['slug']] = []
    for si, sc in enumerate(st['scenes']):
        d = []
        for bi, txt in enumerate(sc['beats']):
            fn = f'audio/{st["slug"]}/s{si:02d}_b{bi:02d}.wav'
            with wave.open(fn, 'wb') as w: v.synthesize_wav(txt, w, syn_config=cfg)
            with wave.open(fn) as w: d.append(w.getnframes()/w.getframerate())
        meta[st['slug']].append(d)
    print(st['slug'], round(sum(map(sum, meta[st['slug']])), 1), 's speech')
json.dump(meta, open('audio/durations.json', 'w'))
