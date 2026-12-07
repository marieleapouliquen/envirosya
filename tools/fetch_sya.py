"""Récupère sur la Wayback Machine les images listées dans tools/images-manquantes.tsv."""
import sys, os, re, time, subprocess
site, cdxdir = sys.argv[1], sys.argv[2]
avail = {}
for f in os.listdir(cdxdir):
    if f.startswith('cdx_'):
        for line in open(os.path.join(cdxdir, f)):
            u = line.split()[0]
            avail.setdefault(re.sub(r'^https?://(www\.)?', '', u), u)
def norm(stem):
    stem = re.sub(r'-\d+x\d+', '', stem)
    stem = re.sub(r'(-scaled|-1)+$', '', stem)
    return stem
def variants(url):
    stem, ext = os.path.splitext(os.path.basename(url))
    stem = norm(stem)
    out = []
    for k, u in avail.items():
        ks, ke = os.path.splitext(os.path.basename(k))
        if ke.lower() != ext.lower(): continue
        m = re.fullmatch(r'(.*?)(?:-(\d+)x(\d+))?', ks)
        if norm(m.group(1)) != stem: continue
        if m:
            w = int(m.group(2)) if m.group(2) else 99999
            out.append((w, u))
    return out
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(site, 'tools/images-manquantes.tsv'))][1:]
still = []
for rel, url, page in rows:
    dest = os.path.join(site, rel.lstrip('/'))
    if os.path.exists(dest): continue
    v = variants(url)
    if not v:
        still.append((rel, url, page)); continue
    # la plus grande variante raisonnable : originale si dispo, sinon la plus large <= 1600
    full = [u for w, u in v if w == 99999]
    sized = sorted([(w, u) for w, u in v if w != 99999 and w <= 1600])
    cands = full + [u for w, u in reversed(sized)] + [u for w, u in sorted(v) if w > 1600 and w != 99999]
    ok = False
    for u in cands[:3]:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        for attempt in range(3):
            r = subprocess.run(['curl', '-sL', '--max-time', '60', '-o', dest, '-w', '%{http_code}', f'https://web.archive.org/web/2023id_/{u}'], capture_output=True, text=True)
            if r.stdout == '200' and os.path.getsize(dest) > 500:
                ok = True; break
            time.sleep(4 * (attempt + 1))
        if ok: break
    if ok:
        print('OK', rel, '<-', u)
        # réduire les très grandes images
        subprocess.run(['sips', '-Z', '1400', dest], capture_output=True)
    else:
        if os.path.exists(dest): os.remove(dest)
        still.append((rel, url, page))
    time.sleep(1.5)
with open(os.path.join(site, 'tools/images-manquantes.tsv'), 'w') as f:
    f.write('chemin_dans_le_site\turl_d_origine\tpage\n')
    for r in still: f.write('\t'.join(r) + '\n')
print('reste', len(still))
