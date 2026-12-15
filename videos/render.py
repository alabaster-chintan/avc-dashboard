import sys, json, math, os, subprocess, wave
import numpy as np, cairocffi as cairo
sys.path.insert(0, '/home/claude/videos'); from story import STORIES

W, H, FPS = 1920, 1080, 30
HEAD_PAD, GAP, TAIL = 0.7, 0.45, 0.9
C = dict(bg=(1, 1, 1), ink=(0.067, 0.067, 0.063), mute=(0.36, 0.36, 0.35), faint=(0.84, 0.84, 0.83),
         rule=(0.92, 0.92, 0.91), c1=(0.608, 0.110, 0.110), c2=(0.80, 0.42, 0.42), c3=(0.93, 0.70, 0.70),
         grey=(0.62, 0.62, 0.60), amber=(0.79, 0.54, 0.17), pale=(0.99, 0.95, 0.95))
SERIF, SANS, MONO = 'Playfair Display', 'DM Sans 9pt', 'DM Mono Medium'
LOGO = cairo.ImageSurface.create_from_png('/home/claude/videos/logo.png')
X0, X1 = 140, W-140

def ease(x): x = min(max(x, 0), 1); return 1-(1-x)**3
def font(ctx, fam, size, bold=False):
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
def col(ctx, c, a=1.0):
    r, g, b = C[c] if isinstance(c, str) else c; ctx.set_source_rgba(r, g, b, a)
def text(ctx, s, x, y, fam=SANS, size=36, c='ink', a=1.0, bold=False, align='l'):
    s = s.replace('\u20b9', 'Rs ').replace(' \u2192 ', ' to ')
    font(ctx, fam, size, bold); e = ctx.text_extents(s)
    if align == 'r': x -= e[4]
    elif align == 'c': x -= e[4]/2
    col(ctx, c, a); ctx.move_to(x, y); ctx.show_text(s); return e[4]
def wrap(ctx, s, width, fam, size, bold=False):
    font(ctx, fam, size, bold); out, line = [], ''
    for w in s.split():
        t = (line+' '+w).strip()
        if ctx.text_extents(t)[4] > width and line: out.append(line); line = w
        else: line = t
    return out+[line]
def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi); ctx.close_path()

def chrome(ctx, head, a):
    ctx.save(); ctx.translate(X0, 34); s = 80/LOGO.get_height(); ctx.scale(s, s); ctx.set_source_surface(LOGO, 0, 0); ctx.paint(); ctx.restore()
    col(ctx, 'rule'); ctx.rectangle(X0, 128, X1-X0, 2); ctx.fill(); col(ctx, 'c1'); ctx.rectangle(X0, 128, 140, 2); ctx.fill()
    text(ctx, 'Simulation results, not a forecast  ·  AVC model v6', X1, H-50, SANS, 22, 'mute', align='r')
    if head: text(ctx, head, X0, 228, SERIF, 58, 'ink', a, bold=True)

def rev(t, bt, i, d=0.7): return ease((t-bt[i])/d) if i < len(bt) else 0.0

# ---------------------------------------------------------------- scene painters (t = seconds, bt = beat start times)
def p_title(ctx, sc, t, bt):
    a = rev(t, bt, 0, 1.0)
    col(ctx, 'c1', a); ctx.rectangle(X0, 380, 220*a, 6); ctx.fill()
    for i, ln in enumerate(wrap(ctx, sc['title'], 1500, SERIF, 104, True)):
        text(ctx, ln, X0, 520+i*124, SERIF, 104, 'ink', a, True)
    n = len(wrap(ctx, sc['title'], 1500, SERIF, 104, True))
    text(ctx, sc['sub'], X0, 520+n*124+30, SANS, 44, 'mute', rev(t, bt, 0, 1.6))

def p_dots(ctx, sc, t, bt):
    cols_, rows_, sp = 125, 80, 7.6; x0, y0 = X0, 300
    shares = [('Farms under 2 ha', 0.54*0.8608, 'c1'), ('Farms 2–10 ha', 0.54*0.1335, 'c2'), ('Farms over 10 ha', 0.54*0.0057, 'ink'),
              ('Traders', 0.015, 'amber'), ('Processors', 0.003, 'ink'), ('Wage-earning households', 1-0.54-0.018, 'faint')]
    counts = np.round(np.array([s[1] for s in shares])*10000).astype(int); counts[-1] = 10000-counts[:-1].sum()
    labels = np.repeat(np.arange(len(shares)), counts)
    a0 = rev(t, bt, 0, 1.2); a1 = rev(t, bt, 1, 1.0); a2 = rev(t, bt, 2, 1.0)
    for k in range(len(shares)):
        idx = np.where(labels == k)[0]
        grp_a = a1 if k < 3 else a2
        base = np.array(C['faint']); tgt = np.array(C[shares[k][2]]) if k < 5 else np.array(C['faint'])
        c = base+(tgt-base)*grp_a; ctx.set_source_rgba(c[0], c[1], c[2], a0)
        for i in idx:
            cx, ry = divmod(i, rows_); ctx.rectangle(x0+cx*sp, y0+ry*sp, 5.4, 5.4)
        ctx.fill()
    lx = x0+cols_*sp+80; ly = 330
    for k, (nm, sh, cc) in enumerate(shares):
        a = a1 if k < 3 else a2
        col(ctx, cc, a); ctx.rectangle(lx, ly+k*72-22, 26, 26); ctx.fill()
        text(ctx, nm, lx+46, ly+k*72, SANS, 34, 'ink', a)
        text(ctx, f'{sh*100:.1f}%', lx+600, ly+k*72, MONO, 30, 'mute', a, align='r')
    a3 = rev(t, bt, 3)
    if a3: text(ctx, 'Random droughts and floods  ·  incomes, debts and prices change every year', x0, y0+rows_*sp+80, SANS, 32, 'c1', a3)

def p_cards(ctx, sc, t, bt):
    n = len(sc['cards']); gap = 36; cw = (X1-X0-gap*(n-1))/n
    for i, (ttl, amt, desc, b) in enumerate(sc['cards']):
        a = rev(t, bt, b); x = X0+i*(cw+gap); y = 340+40*(1-a)
        if a <= 0: continue
        cmp_ = 'comparison' in ttl
        col(ctx, 'pale' if cmp_ else 'bg', a); rrect(ctx, x, y, cw, 470, 14); ctx.fill_preserve()
        col(ctx, 'c1' if cmp_ else 'faint', a); ctx.set_line_width(2); ctx.stroke()
        col(ctx, 'c1', a); ctx.rectangle(x, y, cw, 8); ctx.fill()
        for j, ln in enumerate(wrap(ctx, ttl, cw-60, SANS, 36, True)): text(ctx, ln, x+30, y+80+j*46, SANS, 36, 'ink', a, True)
        for j, ln in enumerate(wrap(ctx, amt, cw-60, SANS, 42, True)): text(ctx, ln, x+30, y+240+j*50, SANS, 42, 'c1', a, True)
        for j, ln in enumerate(wrap(ctx, desc, cw-60, SANS, 30)): text(ctx, ln, x+30, y+370+j*40, SANS, 30, 'mute', a)

def p_statement(ctx, sc, t, bt):
    y = 420
    for s, kind, b in sc['lines']:
        a = rev(t, bt, b); size = dict(big=86, mid=60, small=36)[kind]; fam = SERIF if kind != 'small' else SANS
        cc = 'ink' if kind == 'big' else ('c1' if kind == 'mid' else 'mute')
        for ln in wrap(ctx, s, X1-X0, fam, size, kind != 'small'):
            text(ctx, ln, X0, y, fam, size, cc, a, kind != 'small'); y += size*1.3
        y += 30 if kind != 'small' else 6

def p_hbars(ctx, sc, t, bt):
    bars = sc['bars']; xmax = sc.get('xmax') or max(b[1] for b in bars)*1.15
    lw = 720; bx = X0+lw; bw = X1-bx-140; y = 360; bh = 84; step = 140
    for i, (nm, v, b, hi) in enumerate(bars):
        a = rev(t, bt, b, 1.1); yy = y+i*step
        text(ctx, nm, X0, yy+bh/2+12, SANS, 36, 'ink' if a else 'faint', 1 if a else 0.6, hi and a > 0)
        col(ctx, 'rule'); ctx.rectangle(bx, yy, bw, bh); ctx.fill()
        if a:
            col(ctx, 'c1' if hi else 'grey'); ctx.rectangle(bx, yy, bw*v/xmax*a, bh); ctx.fill()
            text(ctx, sc['fmt'].format(v*a), bx+bw*v/xmax*a+20, yy+bh/2+14, MONO, 40, 'c1' if hi else 'ink', min(1, a*1.5))
    if 'note' in sc:
        b, s = sc['note']; text(ctx, s, X0, y+len(bars)*step+40, SANS, 32, 'mute', rev(t, bt, b))

def p_paired(ctx, sc, t, bt):
    rows = sc['rows']; lw = 420; gx = X0+lw; gw = (X1-gx-100)/2; y = 380; bh = 70; step = 130
    text(ctx, sc['left'], gx, 330, SANS, 30, 'mute', rev(t, bt, 0)); text(ctx, sc['right'], gx+gw+100, 330, SANS, 30, 'mute', rev(t, bt, 0))
    m1 = max(r[1] for r in rows); m2 = max(r[2] for r in rows)
    for i, (nm, cst, eff, b) in enumerate(rows):
        a = rev(t, bt, b, 1.0); yy = y+i*step; hi = nm == 'Cash transfer'
        text(ctx, nm, X0, yy+bh/2+12, SANS, 36, 'ink', max(a, 0.25), hi and a > 0)
        for k, (v, m, fmtv, x) in enumerate([(cst, m1, '₹{:,.0f}', gx), (eff, m2, '{:.2f}', gx+gw+100)]):
            col(ctx, 'rule'); ctx.rectangle(x, yy, gw-140, bh); ctx.fill()
            if a:
                col(ctx, 'c1' if hi else 'grey'); ctx.rectangle(x, yy, (gw-140)*0.6*v/m*a, bh); ctx.fill()
                text(ctx, fmtv.format(v), x+(gw-140)*0.6*v/m*a+16, yy+bh/2+12, MONO, 32, 'ink', a)

def p_bullets(ctx, sc, t, bt):
    y = 400
    for s, b in sc['items']:
        a = rev(t, bt, b)
        col(ctx, 'c1', a); ctx.rectangle(X0, y-26, 14, 14); ctx.fill()
        for ln in wrap(ctx, s, X1-X0-60, SANS, 48):
            text(ctx, ln, X0+50, y, SANS, 48, 'ink', a); y += 64
        y += 50

def p_close(ctx, sc, t, bt):
    a = rev(t, bt, 0, 1.0)
    text(ctx, 'Explore the model', X0, 430, SERIF, 90, 'ink', a, True)
    col(ctx, 'c1', a); ctx.rectangle(X0, 480, 220*a, 6); ctx.fill()
    text(ctx, 'dashboard.alabasterresearch.com', X0, 600, MONO, 64, 'c1', rev(t, bt, 0, 1.6))
    text(ctx, sc.get('tag', ''), X0, 700, SANS, 36, 'mute', rev(t, bt, len(bt)-1))

def p_timeline(ctx, sc, t, bt):
    y = 560; a0 = rev(t, bt, 0, 1.2)
    col(ctx, 'faint', a0); ctx.set_line_width(4); ctx.move_to(X0, y); ctx.line_to(X0+(X1-X0)*a0, y); ctx.stroke()
    for yr in range(1, 21):
        x = X0+(yr-0.5)/20*(X1-X0); aa = ease((t-bt[0]-yr*0.05)/0.4)
        col(ctx, 'grey', aa); ctx.arc(x, y, 7, 0, 2*math.pi); ctx.fill()
        if yr in (1, 5, 10, 15, 20): text(ctx, f'Year {yr}', x, y+60, SANS, 28, 'mute', aa, align='c')
    a1 = rev(t, bt, 1); x10 = X0+9.5/20*(X1-X0)
    if a1:
        col(ctx, 'c1', a1); ctx.arc(x10, y, 22*a1, 0, 2*math.pi); ctx.fill()
        text(ctx, 'Nationwide shock', x10, y-60, SANS, 36, 'c1', a1, True, 'c')
    a2 = rev(t, bt, 2)
    for i, ch in enumerate(sc['chips']):
        ai = ease((t-bt[2]-i*0.5)/0.6) if len(bt) > 2 else 0
        x = x10-330+i*230; yy = 720
        col(ctx, ['c3', 'c2', 'c1'][i], ai); rrect(ctx, x, yy, 200, 80, 40); ctx.fill()
        text(ctx, ch, x+100, yy+54, MONO, 40, 'bg' if i else 'ink', ai, align='c')
    if a2: text(ctx, 'harvest lost', x10+400, 772, SANS, 32, 'mute', a2)
    a3 = rev(t, bt, 3)
    if a3: text(ctx, 'PM-KISAN, fertiliser subsidy and crop insurance stay on throughout', X0, 900, SANS, 32, 'ink', a3)

def p_lines(ctx, sc, t, bt):
    gx0, gx1, gy0, gy1 = X0+90, X1-420, 300, 930; xs = sc['x']; n = len(xs); ym = sc['ymax']
    def px(i): return gx0+(i)/(n-1)*(gx1-gx0)
    def py(v): return gy1-v/ym*(gy1-gy0)
    a0 = rev(t, bt, 0)
    for k in range(5):
        v = ym*k/4; col(ctx, 'rule'); ctx.rectangle(gx0, py(v), gx1-gx0, 1.5); ctx.fill()
        text(ctx, sc['yfmt'].format(v), gx0-20, py(v)+10, MONO, 26, 'mute', align='r')
    for i, x in enumerate(xs):
        if x in (1, 10, 20, 30, 40, 50) or (n <= 20 and x % 5 == 0):
            text(ctx, f'Year {x}', px(i), gy1+50, SANS, 26, 'mute', align='c')
    if sc.get('mark'):
        i = sc['mark']-1; col(ctx, 'c1', 0.12); ctx.rectangle(px(i)-14, gy0, 28, gy1-gy0); ctx.fill()
        text(ctx, 'Shock', px(i), gy0-14, SANS, 26, 'c1', align='c')
    ly0 = gy0+30; LY = {}
    for nm, ys, b, cc in sc['series']: LY[nm] = ly0; ly0 += 40*len(wrap(ctx, nm, 320, SANS, 30))+30
    for nm, ys, b, cc in sorted(sc['series'], key=lambda q: q[3] == 'grey'):
        ly = LY[nm]
        a = rev(t, bt, b, 1.8)
        if a <= 0: continue
        m = a*(n-1); ctx.set_line_width(6 if cc != 'grey' else 4); col(ctx, cc)
        ctx.move_to(px(0), py(ys[0]))
        for i in range(1, int(m)+1): ctx.line_to(px(i), py(ys[i]))
        if m < n-1:
            f = m-int(m); i = int(m); ctx.line_to(px(i)+f*(px(i+1)-px(i)), py(ys[i]+f*(ys[i+1]-ys[i])))
        ctx.stroke()
        col(ctx, cc, min(1, a*2)); ctx.rectangle(gx1+50, ly-22, 30, 8); ctx.fill()
        for j, ln in enumerate(wrap(ctx, nm, 320, SANS, 30)): text(ctx, ln, gx1+96, ly-10+j*38, SANS, 30, 'ink', min(1, a*2))
    if 'note' in sc:
        b, s = sc['note']; aa = rev(t, bt, b)
        if aa:
            for j, ln in enumerate(wrap(ctx, s, 360, SANS, 32, True)): text(ctx, ln, gx1+50, gy1-120+j*44, SANS, 32, 'c1', aa, True)

def p_groupbars(ctx, sc, t, bt):
    gs = sc['groups']; base = 900; top = 340; ym = 70; gw = (X1-X0-300)/len(gs)
    for k in range(0, ym+1, 10):
        y = base-(base-top)*k/ym; col(ctx, 'rule'); ctx.rectangle(X0+60, y, X1-X0-360, 1.5); ctx.fill()
        text(ctx, f'{k}%', X0+40, y+10, MONO, 24, 'mute', align='r')
    for i, (nm, v0, v1) in enumerate(gs):
        cx = X0+80+i*gw+gw/2; a0 = rev(t, bt, 0, 1.2); a1 = rev(t, bt, 1, 1.2)
        for j, (v, c, a) in enumerate([(v0, 'grey', a0), (v1, 'c1', a1)]):
            if not a: continue
            x = cx-150+j*160; h = (base-top)*v/ym*a
            col(ctx, c); ctx.rectangle(x, base-h, 140, h); ctx.fill()
            text(ctx, sc['fmt'].format(v), x+70, base-h-18, MONO, 32, 'ink', a, align='c')
        text(ctx, nm, cx-10, base+56, SANS, 34, 'ink', a0, align='c')
    lx = X1-250
    for j, (lab, c) in enumerate(zip(sc['legend'], ['grey', 'c1'])):
        a = rev(t, bt, j)
        col(ctx, c, a); ctx.rectangle(lx, 420+j*60-24, 28, 28); ctx.fill(); text(ctx, lab, lx+44, 420+j*60, SANS, 30, 'ink', a)

def p_stacked(ctx, sc, t, bt):
    y = 440; h = 150; x = X0; tw = X1-X0; acc = 0
    for nm, v, b, c in sc['segs']:
        a = rev(t, bt, b, 1.0); w = tw*v/100
        if a:
            col(ctx, c); ctx.rectangle(x, y, w*a, h); ctx.fill()
            text(ctx, f'₹{round(v):.0f}', x+24, y+h/2+20, MONO, 56, 'bg' if c != 'grey' else 'ink', a)
            for j, ln in enumerate(wrap(ctx, nm, w-20, SANS, 34, True)): text(ctx, ln, x, y+h+60+j*44, SANS, 34, 'ink', a, True)
        x += w
    if 'note' in sc:
        b, s = sc['note']; text(ctx, s, X0, 880, SANS, 32, 'mute', rev(t, bt, b))

def p_facts(ctx, sc, t, bt):
    for i, (big, lab, b) in enumerate(sc['facts']):
        a = rev(t, bt, b); x = X0+i*(X1-X0)/2
        text(ctx, big, x, 620, SERIF, 200, 'c1', a, True)
        for j, ln in enumerate(wrap(ctx, lab, 700, SANS, 42)): text(ctx, ln, x, 720+j*56, SANS, 42, 'ink', a)

PAINT = dict(title=p_title, dots=p_dots, cards=p_cards, statement=p_statement, hbars=p_hbars, paired=p_paired,
             bullets=p_bullets, close=p_close, timeline=p_timeline, lines=p_lines, groupbars=p_groupbars,
             stacked=p_stacked, facts=p_facts)

def frame(sc, t, bt, dur):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    col(ctx, 'bg'); ctx.paint()
    fade = min(ease(t/0.5), ease((dur-t)/0.4))
    chrome(ctx, sc.get('head'), 1.0)
    ctx.push_group(); PAINT[sc['kind']](ctx, sc, t, bt); ctx.pop_group_to_source(); ctx.paint_with_alpha(fade)
    return surf

def build(slug_filter=None, stills=None):
    D = json.load(open('audio/durations.json'))
    for st in STORIES:
        if slug_filter and st['slug'] != slug_filter: continue
        slug = st['slug']; os.makedirs(f'out/{slug}', exist_ok=True); durs = D[slug]
        tracks, srt, t_global, parts = [], [], 0.0, []
        for si, sc in enumerate(st['scenes']):
            bt, t = [], HEAD_PAD
            for d in durs[si]: bt.append(t); t += d+GAP
            dur = t-GAP+TAIL; nfr = int(round(dur*FPS)); dur = nfr/FPS
            if stills is not None:
                for frac in stills:
                    tt = dur*frac; frame(sc, tt, bt, dur).write_to_png(f'out/{slug}/still_s{si:02d}_{int(frac*100)}.png')
                continue
            # audio for this scene
            sr = 22050; buf = np.zeros(int(round(dur*sr)), np.int16)
            for bi, b0 in enumerate(bt):
                with wave.open(f'audio/{slug}/s{si:02d}_b{bi:02d}.wav') as w: sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16)
                i0 = int(b0*sr); buf[i0:i0+len(a)] = a[:len(buf)-i0]
                srt.append((t_global+b0, t_global+b0+durs[si][bi], sc['beats'][bi]))
            tracks.append(buf); t_global += dur
            tmp = f'out/{slug}/scene{si:02d}.tmp.mp4'
            p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                  '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
            last = None
            for fi in range(nfr):
                tt = fi/FPS
                # skip redraw when nothing animates: reuse last frame if no transition is active
                active = tt < 1.0 or dur-tt < 0.5 or any(0 <= tt-b < 2.2 for b in bt) or sc['kind'] == 'timeline' and tt-bt[0] < 2.5
                if active or last is None: last = bytes(frame(sc, tt, bt, dur).get_data())
                p.stdin.write(last)
            p.stdin.close(); assert p.wait() == 0; os.replace(tmp, f'out/{slug}/scene{si:02d}.mp4'); parts.append(f'scene{si:02d}.mp4')
        if stills is not None: continue
        open(f'out/{slug}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
        with wave.open(f'out/{slug}/narration.wav', 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes(np.concatenate(tracks).tobytes())
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'out/{slug}/list.txt', '-i', f'out/{slug}/narration.wav',
                        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', f'out/{slug}.tmp.mp4'], check=True)
        os.replace(f'out/{slug}.tmp.mp4', f'out/{slug}.mp4')
        def ts(x): h, r = divmod(x, 3600); m, s_ = divmod(r, 60); return f'{int(h):02d}:{int(m):02d}:{int(s_):02d},{int((s_ % 1)*1000):03d}'
        open(f'out/{slug}.srt', 'w').write(''.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{x}\n\n' for i, (a, b, x) in enumerate(srt)))
        print(slug, round(t_global, 1), 's')

if __name__ == '__main__':
    if sys.argv[1] == 'stills': build(sys.argv[2] if len(sys.argv) > 2 else None, stills=[0.98])
    else: build(sys.argv[2] if len(sys.argv) > 2 else None)
