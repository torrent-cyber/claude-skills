#!/usr/bin/env python3
"""Rebuilds gallery/skills.json from the skills installed on this machine.

Run after installing or updating a skill:  python3 gallery/build.py
Descriptions shown come from gallery/descricoes.json (Portuguese); add one per new skill.
Sources: this repo (.claude/skills), ~/.claude/skills (other installs),
Anthropic's synced skills and synced plugins under ~/.claude.
"""
import collections, datetime, glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
HOME = os.environ.get('CLAUDE_CONFIG_DIR') or os.path.expanduser('~/.claude')

CATS = [
    ('Remotion', r'remotion'),
    ('HyperFrames', r'hyperframes'),
    ('fal & genmedia', r'fal-|genmedia|model-routing|h3-|commercial|ecommerce|product-ad|storyboard|fan-cam|ugc|marketing|localize|game-asset|character-|storytelling|cinematography|reels-creator'),
    ('Áudio & voz', r'noiz|audio|fish-audio|reelcue|voice|tts|music'),
    ('Imagem', r'image|imagen|photo|branded'),
    ('Motion design', r'motion|animation|lower-thirds|logo-anim|chart-anim|infographic|color-motion|shot-comp|after-effects|explainer|vox|beat-sync'),
    ('Social & publicação', r'instagram|tiktok|youtube-upload|publish|taisly|insta-audit|outliers|clips|steal'),
    ('Edição de vídeo', r'edit|broll|b-roll|talking|short-|capcut|ffmpeg|compositing|slideshow|reverse|style-sampling|studio|repo-launch|media-use|wrap-it-up|pourquoi|video'),
    ('Design & frontend', r'design|impeccable|frontend|taste'),
    ('Claude Code', r'hook|claude|skill|mcp'),
]

def category(name):
    for c, p in CATS:
        if re.search(p, name):
            return c
    return 'Outros'

def frontmatter(path):
    text = open(path, encoding='utf-8', errors='replace').read()
    out = {'lines': text.count('\n'), 'name': None, 'desc': ''}
    m = re.match(r'---\s*\n(.*?)\n---', text, re.S)
    if m:
        y = m.group(1)
        n = re.search(r'^name:\s*(.+)$', y, re.M)
        d = re.search(r'^description:\s*(.*?)(?=^\w[\w-]*:|\Z)', y, re.M | re.S)
        if n:
            out['name'] = n.group(1).strip().strip('"\'')
        if d:
            v = re.sub(r'^[>|]-?\s*', '', d.group(1).strip())
            out['desc'] = re.sub(r'\s+', ' ', v).strip().strip('"\'')
    return out

def files(path):
    return sum(len(f) for _, _, f in os.walk(os.path.dirname(path)))

def entry(path, src, grp):
    d = frontmatter(path)
    return dict(n=d['name'] or os.path.basename(os.path.dirname(path)), d=d['desc'],
                src=src, grp=grp, l=d['lines'], f=files(path))

skills, plugins = [], {}
mine = set()
for p in sorted(glob.glob(os.path.join(REPO, '.claude/skills/*/SKILL.md'))):
    folder = os.path.basename(os.path.dirname(p))
    mine.add(folder)
    skills.append(entry(p, 'repo', category(folder)))
for p in sorted(glob.glob(os.path.join(HOME, 'skills/*/SKILL.md'))):
    folder = os.path.basename(os.path.dirname(p))
    if folder not in mine:
        skills.append(entry(p, 'env', category(folder)))
for p in sorted(glob.glob(os.path.join(HOME, 'skills/synced/*/*/SKILL.md'))):
    skills.append(entry(p, 'anthropic', 'Anthropic'))
for pj in sorted(glob.glob(os.path.join(HOME, 'plugins/synced/*/*/.claude-plugin/plugin.json'))):
    base = os.path.dirname(os.path.dirname(pj))
    meta = json.load(open(pj, encoding='utf-8'))
    a = meta.get('author') or {}
    plugins[meta['name']] = dict(d=meta.get('description', ''), v=meta.get('version', ''),
                                 a=a.get('name', '') if isinstance(a, dict) else '')
    for p in sorted(glob.glob(os.path.join(base, 'skills/*/SKILL.md'))):
        skills.append(entry(p, 'plugin', meta['name']))

pt = json.load(open(os.path.join(HERE, 'descricoes.json'), encoding='utf-8'))
missing = []
for s in skills:
    k = s['src'][0] + ':' + s['n']
    if k in pt:
        s['d'] = pt[k]
    else:
        missing.append(k)
        s['d'] = ''
for name, meta in plugins.items():
    if 'plugin:' + name in pt:
        meta['d'] = pt['plugin:' + name]
    else:
        missing.append('plugin:' + name)

data = dict(built=datetime.date.today().isoformat(), skills=skills, plugins=plugins)
with open(os.path.join(HERE, 'skills.json'), 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
if missing:
    print('Sem descrição em português (adicione em gallery/descricoes.json):', ', '.join(missing))
print(len(skills), 'skills:', dict(collections.Counter(s['src'] for s in skills)))
