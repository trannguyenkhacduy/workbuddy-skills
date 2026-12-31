# -*- coding: utf-8 -*-
"""Dung lai 3 tep pptx mau trong kho tu cac tep .slide (can slidep trong PATH).
Chay: python build_templates.py
"""
import os, re, subprocess, sys, tempfile

BASE = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.abspath(os.path.join(BASE, '..'))
SK = os.path.abspath(os.path.join(KHO, '..'))
MAU = os.path.join(SK, 'canva-presentation', 'references', 'mau-slide')
BO_CUC = os.path.join(SK, 'canva-presentation', 'references', 'bo-cuc-slide.md')
OUT = os.path.join(KHO, 'templates')
CHECK = os.path.join(SK, 'canva-presentation', 'scripts', 'check_pptx.py')


def slidep_cmd():
    import glob, shutil
    exe = shutil.which('slidep')
    if exe:
        return [exe]
    home = os.path.expanduser('~')
    hits = sorted(glob.glob(os.path.join(home, '.workbuddy-ai', 'binaries', 'node', 'versions', '*', 'slidep')))
    if hits:
        return ['bash', hits[-1].replace(os.sep, '/')]
    raise SystemExit('Khong tim thay slidep trong PATH')


def run(*args):
    r = subprocess.run(slidep_cmd() + list(args), capture_output=True, text=True, encoding='utf-8', errors='replace')
    ok = '"ok":true' in (r.stdout or '')
    if not ok:
        print('  LOI:', (r.stdout or r.stderr or '')[:300])
    return ok


def build(name, slides):
    path = os.path.join(OUT, name)
    if os.path.exists(path):
        os.remove(path)
    os.makedirs(OUT, exist_ok=True)
    run('create', path)
    for s in slides:
        run('page', 'append', path, '--dsl-file', s)
    print(f'{name}: {len(slides)} trang')
    if os.path.exists(CHECK):
        subprocess.run([sys.executable, CHECK, path])


if __name__ == '__main__':
    build('dem-dong-a.pptx', [os.path.join(MAU, 'dem-dong-a-art.slide'), os.path.join(MAU, 'dem-dong-a-cover.slide')])
    build('tech-hud.pptx', [os.path.join(MAU, f'tech-hud-{x}.slide') for x in ('cover', 'content', 'split', 'section')])

    md = open(BO_CUC, encoding='utf-8').read()
    blocks = re.findall(r"```jsx\n(.*?)```", md, re.S)
    tmp = tempfile.mkdtemp(prefix='bo-cuc-')
    files = []
    for i, b in enumerate(blocks, 1):
        p = os.path.join(tmp, f'{i:02d}.slide')
        open(p, 'w', encoding='utf-8').write(b.strip() + '\n')
        files.append(p)
    build('bo-cuc-12.pptx', files)
