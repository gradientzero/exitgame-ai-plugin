#!/usr/bin/env python3
"""Konverter für Nachbauten: Exit-Game-Editor-Export (.exitgame) -> Spielordner spiele/<id>/
(Skill escape-game-gesamt, Schritt 0; Eingang des Nachbau-Storyboards im Skill escape-game-storyboard).

Aufruf:
  python3 convert_exitgame.py EXPORT.exitgame spiele/<id>/ [--scene-map MAP.json] [--assets-cache DIR] [--no-download]

Erzeugt im Spielordner:
  paket/layout.json            Geometrie aller Elemente je Szene (Koordinaten 1280x720), Schlüssel = Layout-Schlüssel
  paket/assets/img/*.webp      Bilder, verkleinert auf höchstens 1,5x Anzeigegröße und 2048 px
  paket/assets/audio/*, video/* Ton- und Videodateien unverändert
  paket/assets/manifest.json   Pixelmaße und Dateigröße je Bild
  original/uebersicht.md       Szenenliste mit IDs, Erreichbarkeit, Szenengraph, Variablen
  original/funktionen.md       jede genutzte Editor-Funktion mit Anzahl und Szenen
  original/szenen/NN_<id>.md   je Szene: alle Elemente (Ebenenfolge) und alle Regeln in lesbarer Form
  original/vorschau/NN_<id>_start.jpg / _alle.jpg   Szene im Startzustand / mit allen Elementen und Schlüsseln
  original/loesungen.json      Lösungen aller Eingaben des Originals (Codes, erwartete Werte, richtige Antworten)
  original/texte.json          alle Originaltexte je Szene und Layout-Schlüssel (Quelle für die Sprachdateien)
  original/ki-figuren.md       Rollen, Begrüßungen und Einstellungen aller KI-Chats, wörtlich
  original/sondercode/         Code aus IFrame- und JSXGraph-Elementen (eigene Mini-Rätsel des Originals)
  original/daten.json          maschinenlesbare Zusammenfassung (Szenen-IDs, Element-ID -> Layout-Schlüssel, Funktionen)

Szenen-IDs: aus --scene-map (Originalname -> ID), sonst automatisch (camelCase aus dem Namen).
Layout-Schlüssel: Elementname klein, Sonderzeichen -> _, bei Gleichheit _2, _3 … (Reihenfolge = Ebenenfolge).
Beendet sich mit Code 0, wenn die Ausgabe geschrieben ist (fehlende Downloads nur als Warnung).
"""
import argparse, collections, urllib.parse, html, json, math, os, re, shutil, subprocess, sys, unicodedata

HOST = 'https://exitgames-editor.com'
HERE = os.path.dirname(os.path.abspath(__file__))

ap = argparse.ArgumentParser()
ap.add_argument('export'); ap.add_argument('out')
ap.add_argument('--scene-map'); ap.add_argument('--assets-cache'); ap.add_argument('--no-download', action='store_true')
ap.add_argument('--no-images', action='store_true', help='Bilder nicht verarbeiten (nur Texte/Regeln)')
A = ap.parse_args()

d = json.load(open(A.export, encoding='utf-8'))
cfg = d['config']
SCENES = cfg['scenes']
EL = {e['id']: e for e in cfg['elements']}
SC = {s['id']: s for s in SCENES}
VARS = {}  # variableId -> (name, owner element id or None, type, init)
for grp, vs in (cfg.get('variables') or {}).items():
    owner = grp[len('element_'):] if grp.startswith('element_') else None
    for vid, v in vs.items(): VARS[vid] = (v['name'], owner, v['type'], v.get('initialValue'))

def slug(name):
    n = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode()
    n = re.sub(r'[^A-Za-z0-9]+', '_', n).strip('_').lower()
    return n or 'el'

def camel(name):
    parts = [p for p in re.split(r'[^A-Za-z0-9]+', unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode()) if p]
    if not parts: return 'scene'
    s = parts[0].lower() + ''.join(p[:1].upper() + p[1:].lower() for p in parts[1:])
    return ('s' + s) if s[0].isdigit() else s

# ---------- Szenen-IDs ----------
smap = json.load(open(A.scene_map, encoding='utf-8')) if A.scene_map else {}
SID, used = {}, set()
for s in SCENES:
    k = smap.get(s['name']) or camel(s['name']); base, i = k, 2
    while k in used: k = f'{base}{i}'; i += 1
    used.add(k); SID[s['id']] = k
NR = {s['id']: i for i, s in enumerate(SCENES)}

# ---------- Layout-Schlüssel ----------
KEY = {}
for s in SCENES:
    seen = set()
    for e in sorted([e for e in cfg['elements'] if e['sceneId'] == s['id']], key=lambda e: e['order']):
        k = slug(e['name']); base, i = k, 2
        while k in seen: k = f'{base}_{i}'; i += 1
        seen.add(k); KEY[e['id']] = k
# Elemente ohne Szene (z. B. Zeitgeber „All Scenes“) gelten global
seen = set()
for e in sorted([e for e in cfg['elements'] if e['sceneId'] not in SC], key=lambda e: e['order']):
    k = slug(e['name']); base, i = k, 2
    while k in seen: k = f'{base}_{i}'; i += 1
    seen.add(k); KEY[e['id']] = k
SID[None] = 'global'; NR[None] = 99

def tf(t):
    m = re.search(r'translate\(([-\d.]+)px(?:,\s*([-\d.]+)px)?\)', t or '')
    x, y = (float(m.group(1)), float(m.group(2) or 0)) if m else (0.0, 0.0)
    r = re.search(r'rotate\(([-\d.]+)deg\)', t or '')
    rot = float(r.group(1)) if r else 0.0
    if rot > 180: rot -= 360
    return x, y, rot

def text_of(x):
    t = re.sub(r'<br\s*/?>|</p>|</div>|</li>', '\n', x.get('text', '') or '')
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\xa0', ' ')
    return re.sub(r'\n{2,}', '\n', t).strip()

def ref(eid, here=None):
    e = EL.get(eid)
    if not e: return f'⟨unbekanntes Element {eid}⟩'
    k = KEY[eid]
    return k if e['sceneId'] == here else f"{SID.get(e['sceneId'], '?')}/{k}"

def varname(vid):
    if vid not in VARS: return f'⟨Variable {vid}⟩'
    n, owner, _, _ = VARS[vid]
    if owner and owner not in EL: return f'{n}@⟨gelöschtes Element⟩'
    return f'{n}@{KEY.get(owner, "?")}' if owner else f'{n} (global)'

# ---------- Funktionsschlüssel ----------
def etype(eid):
    e = EL.get(eid) or {}
    t = e.get('type', '?')
    return f"{t}:{e.get('subType')}" if t == 'svg-shape' else t

def key_trigger(t):
    if t['type'] == 'element': return f"tr:{EL.get(t.get('elementId'), {}).get('type', '?')}:{t['eventId']}"
    return f"tr:{t['type']}:{t['eventId']}"

def key_action(a): return f"ac:{a['actionId']}"

def cond_keys(n, out):
    ty = n.get('type')
    if ty in ('AND', 'OR', 'PARTIAL_AND', 'NOT'):
        if ty != 'AND' or n.get('id') != 'root': out.append(f'co:{ty}') if ty != 'AND' else None
        for ch in n.get('children', []): cond_keys(ch, out)
    elif ty == 'module-condition' and n.get('moduleId') == 'variable': out.append(f"co:variable:{n.get('comparatorFunctionId')}")
    elif ty not in (None, 'element-condition'): out.append(f"co:{ty}" + (f":{n['moduleId']}" if n.get('moduleId') else ''))  # andere Bedingungsarten, z. B. pattern-match
    elif n.get('variableId') and not n.get('property'): out.append(f"co:variable:{n.get('comparatorFunctionId')}")
    else: out.append(f"co:{n.get('property')}:{n.get('comparatorFunctionId')}")
    return out

# ---------- lesbare Darstellung ----------
CMP = {'equal': '=', 'notEqual': '≠', 'greaterOrEqual': '≥', 'lessOrEqual': '≤', 'greater': '>', 'less': '<',
       'overlaps': 'überlappt', 'doesNotOverlap': 'überlappt nicht'}
EVT = {'click': 'Klick auf', 'drag-end': 'Loslassen nach Ziehen von', 'mouse-enter': 'Maus fährt über',
       'timer:current-time-change-to': 'Zeit erreicht bei', 'timer:current-time-change': 'jede Sekunde (Zeitgeber)',
       'number-code-input:validated-correctly': 'Code richtig eingegeben in', 'number-code-input:value-changed': 'Eingabe geändert in',
       'jsxgraph:message-sent': 'Nachricht aus Geometrie-Element', 'property:changed-to': 'Eigenschaft geändert bei'}

def fmt_val(v):
    if v is True: return 'ja'
    if v is False: return 'nein'
    return json.dumps(v, ensure_ascii=False)

def fmt_trigger(t, here):
    ev, p = t['eventId'], t.get('payload') or {}
    if t['type'] == 'module':
        return {'scene:change-to': 'Szene betreten', 'scene:change-from': 'Szene verlassen'}.get(ev, ev) + (f" ({SID.get(p.get('sceneId'), '?')})" if p.get('sceneId') else '')
    if t['type'] == 'variable':
        return f"Variable {varname(t['variableId'])} wird {CMP.get(p.get('comparatorFunctionId'), p.get('comparatorFunctionId'))} {fmt_val(p.get('comparatorValue'))}"
    s = f"{EVT.get(ev, ev)} [{etype(t.get('elementId'))}] {ref(t.get('elementId'), here)}"
    if 'comparatorValue' in p:
        s += f" {p.get('propertyKey', '')} {CMP.get(p.get('comparatorFunctionId'), p.get('comparatorFunctionId'))} {fmt_val(p['comparatorValue'])}"
    if t.get('sceneId') is None and t['type'] == 'element': s += ' (gilt in allen Szenen)'
    return s

def fmt_cond(n, here, ind=''):
    ty = n.get('type')
    if ty in ('AND', 'OR', 'PARTIAL_AND', 'NOT'):
        ch = n.get('children', [])
        if not ch: return []
        head = {'AND': 'alle', 'OR': 'mindestens eine', 'NOT': 'keine', 'PARTIAL_AND': f"mindestens {n.get('requiredMatches')}"}[ty]
        lines = [f'{ind}{head} von:'] if (len(ch) > 1 or ty != 'AND') else []
        for c in ch: lines += fmt_cond(c, here, ind + ('  ' if lines else ''))
        return lines
    v = n.get('value')
    if ty == 'module-condition' and n.get('moduleId') == 'variable':
        return [f"{ind}Variable {varname(n.get('variableId'))} {CMP.get(n.get('comparatorFunctionId'), n.get('comparatorFunctionId'))} {fmt_val(v)}"]
    if ty not in (None, 'element-condition'):
        extra = {k: x for k, x in n.items() if k not in ('id', 'type', 'sceneId')}
        return [f"{ind}[{ty}] {json.dumps(extra, ensure_ascii=False)}"]
    if n.get('variableId') and not n.get('property'):
        return [f"{ind}Variable {varname(n['variableId'])} {CMP.get(n.get('comparatorFunctionId'))} {fmt_val(v)}"]
    prop = n.get('property'); tgt = ref(n.get('elementId'), here)
    if prop == '_collision': return [f"{ind}{tgt} {CMP.get(n.get('comparatorFunctionId'))} {ref(v, here) if isinstance(v, str) else fmt_val(v)}"]
    if prop == 'isVisibleAndInteractable': return [f"{ind}{tgt} sichtbar {CMP.get(n.get('comparatorFunctionId'))} {fmt_val(v)}"]
    tol = f" (±{n['tolerance']})" if n.get('tolerance') is not None else ''
    return [f"{ind}{tgt}.{prop} {CMP.get(n.get('comparatorFunctionId'), n.get('comparatorFunctionId'))} {fmt_val(v)}{tol}"]

def fmt_action(a, here):
    aid, p, eid = a['actionId'], a.get('payload') or {}, a.get('elementId')
    tgt = ref(eid, here) if eid else ''
    par = ' ⟂' if a.get('shouldAwait') is False else ''  # ⟂ = läuft parallel weiter (nicht abgewartet)
    if aid == 'element:show': return f'zeige {tgt}'
    if aid == 'element:hide': return f'verstecke {tgt}'
    if aid == 'scene:goto':
        tr = f" (Übergang {p.get('transitionType')} {p.get('transitionDuration')} ms)" if p.get('withTransition') and p.get('transitionType') else ''
        return f"gehe zu Szene {SID.get(p.get('sceneId'), '?')}{tr}"
    if aid == 'helper:wait-for-seconds': return f"warte {p.get('durationSeconds')} s"
    if aid in ('variable:set', 'variable:increment'):
        return f"{'setze' if aid == 'variable:set' else 'erhöhe'} {varname(p.get('variableId'))} {'auf' if aid == 'variable:set' else 'um'} {fmt_val(p.get('variableValue'))}"
    if aid == 'element:changeProperty': return f"ändere {tgt}.{p.get('propertyKey')} auf {fmt_val(p.get('propertyValue'))}"
    if aid.startswith('animation:'):
        args = ', '.join(f'{k}={v}' for k, v in p.items())
        return f"Animation {aid[10:]} {tgt} ({args}){par}"
    return f"{aid} {tgt} {json.dumps(p, ensure_ascii=False) if p else ''}".strip()

def rule_scene(r):
    for t in r['triggers']:
        if t.get('sceneId'): return t['sceneId']
        if t['type'] == 'module' and (t.get('payload') or {}).get('sceneId'): return t['payload']['sceneId']
        if t['type'] == 'element' and t.get('elementId') in EL: return EL[t['elementId']]['sceneId']
        if t['type'] == 'variable':
            owner = VARS.get(t.get('variableId'), (None, None))[1]
            if owner in EL: return EL[owner]['sceneId']
    return None  # global

# ---------- Ausgabe vorbereiten ----------
OUT = A.out
ORIG = os.path.join(OUT, 'original'); PAK = os.path.join(OUT, 'paket')
# Alte Ergebnisse entfernen (z. B. nach einem Lauf mit anderen Szenen-IDs); der Datei-Zwischenspeicher bleibt
for p in ('szenen', 'vorschau', 'sondercode'): shutil.rmtree(os.path.join(ORIG, p), ignore_errors=True)
shutil.rmtree(PAK, ignore_errors=True)
for p in ('szenen', 'vorschau', 'sondercode'): os.makedirs(os.path.join(ORIG, p), exist_ok=True)
os.makedirs(os.path.join(PAK, 'assets', 'img'), exist_ok=True)

# ---------- Regeln je Szene, Szenengraph ----------
by_scene = collections.defaultdict(list)
for r in cfg['rules']: by_scene[rule_scene(r)].append(r)
edges = collections.defaultdict(set)
for r in cfg['rules']:
    if r.get('disabled'): continue
    src = rule_scene(r)
    for a in r['actions']:
        if a['actionId'] == 'scene:goto' and (a.get('payload') or {}).get('sceneId') in SC: edges[src].add(a['payload']['sceneId'])
start = SCENES[0]['id']
reach, q = {start}, [start]
glob_targets = edges.get(None, set())
while q:
    x = q.pop()
    for y in list(edges[x]) + list(glob_targets):
        if y not in reach: reach.add(y); q.append(y)

# ---------- Funktionen zählen ----------
feat = collections.defaultdict(collections.Counter)  # key -> scene -> n
for e in cfg['elements']: feat['el:' + etype(e['id'])][e['sceneId']] += 1
for r in cfg['rules']:
    if r.get('disabled'): continue
    s = rule_scene(r)
    for t in r['triggers']: feat[key_trigger(t)][s] += 1
    for a in r['actions']: feat[key_action(a)][s] += 1
    for k in cond_keys(r['conditions'], []): feat[k][s] += 1

# ---------- Texte, KI-Figuren, Sondercode ----------
texts = {}
ai = []
for s in SCENES:
    T = {}
    for e in sorted([e for e in cfg['elements'] if e['sceneId'] == s['id']], key=lambda e: e['order']):
        k = KEY[e['id']]
        if e['type'] == 'text' and text_of(e): T[k] = text_of(e)
        if e['type'] == 'input' and e.get('placeholder'): T[k + '.placeholder'] = e['placeholder']
        if e['type'] == 'multiple-choice':
            if e.get('headline'): T[k + '.headline'] = e['headline']
            for ch in e.get('choices', []): T[f"{k}.choice{ch.get('id')}"] = ch.get('content', '')
            for x in ('checkButtonText', 'correctText', 'incorrectText', 'attemptsRemainingText'):
                if e.get(x): T[f'{k}.{x}'] = e[x]
        if e['type'] == 'ai-chat':
            ai.append((s, e)); T[k + '.welcome'] = e.get('welcomeMessage', '')
        if e['type'] in ('iframe', 'jsxgraph') and e.get('code'):
            ext = 'html' if e['type'] == 'iframe' else 'js'
            with open(os.path.join(ORIG, 'sondercode', f"{NR[s['id']]:02d}_{SID[s['id']]}_{k}.{ext}"), 'w', encoding='utf-8') as f: f.write(e['code'])
    if T: texts[SID[s['id']]] = T
json.dump(texts, open(os.path.join(ORIG, 'texte.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- Lösungen des Originals (für check.ts --original) ----------
loes = {}
def lkey(eid): e = EL.get(eid); return f"{SID.get(e['sceneId'], 'global')}/{KEY[eid]}" if e else None
for e in cfg['elements']:
    if e['type'] == 'number-code-input': loes.setdefault(lkey(e['id']), {'art': 'code', 'werte': []})['werte'].append(str(e.get('code', '')))
    if e['type'] == 'multiple-choice': loes[lkey(e['id'])] = {'art': 'auswahl', 'werte': [c.get('content', '') for c in e.get('choices', []) if c.get('isCorrect')]}
for r in cfg['rules']:
    if r.get('disabled'): continue
    for t in r['triggers']:
        p = t.get('payload') or {}
        if EL.get(t.get('elementId'), {}).get('type') == 'input' and t.get('eventId') == 'input:value-change-to' and 'comparatorValue' in p:
            loes.setdefault(lkey(t['elementId']), {'art': 'eingabe', 'werte': []})['werte'].append(str(p['comparatorValue']))
    def walk_c(n):
        for ch in n.get('children', []): walk_c(ch)
        if n.get('property') in ('value', 'currentValue') and n.get('comparatorFunctionId') == 'equal' and EL.get(n.get('elementId'), {}).get('type') == 'input':
            loes.setdefault(lkey(n['elementId']), {'art': 'eingabe', 'werte': []})['werte'].append(str(n.get('value')))
    walk_c(r['conditions'])
for v in loes.values(): v['werte'] = sorted(set(v['werte']))
json.dump(loes, open(os.path.join(ORIG, 'loesungen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

with open(os.path.join(ORIG, 'ki-figuren.md'), 'w', encoding='utf-8') as f:
    f.write('# KI-Figuren im Original (wörtlich)\n\n')
    for s, e in ai:
        f.write(f"## {SID[s['id']]}/{KEY[e['id']]} – {e.get('assistantName')}\n\n")
        f.write(f"- Szene: {s['name']}{'' if s['id'] in reach else ' (im Original nicht erreichbar)'}\n- Anfangs sichtbar: {fmt_val(e['isVisibleAndInteractable'])}\n- Spielkontext übergeben: {fmt_val(e.get('passGameContext'))}\n\n")
        f.write('Begrüßung:\n\n```\n' + (e.get('welcomeMessage') or '') + '\n```\n\nRolle (instructions):\n\n```\n' + (e.get('instructions') or '') + '\n```\n\n')

# ---------- Szenen-Dateien ----------
def elem_line(e):
    x, y, rot = tf(e['transform'])
    bits = [f"`{KEY[e['id']]}`", etype(e['id']), f"x{x:.0f} y{y:.0f} {e['width']:.0f}×{e['height']:.0f}"]
    if rot: bits.append(f'Drehung {rot:.0f}°')
    if not e['isVisibleAndInteractable']: bits.append('**anfangs unsichtbar**')
    if e['opacity'] != 1: bits.append(f"Deckkraft {e['opacity']}")
    if e.get('isDraggable'): bits.append('ziehbar')
    if e.get('isRotatable'): bits.append('drehbar')
    if e.get('flippedHorizontally'): bits.append('gespiegelt')
    if e['type'] == 'image': bits.append('Bild ' + os.path.splitext(e['src'].split('/')[-1])[0])
    if e['type'] == 'svg-shape':
        bits.append(f"Füllung {json.dumps(e.get('fill'))[:60]}, Umriss {json.dumps(e.get('stroke'))[:40]} Stärke {e.get('strokeWidth')}" + (f", Form {e['variant']}" if e.get('variant') else ''))
    if e['type'] == 'number-code-input': bits.append(f"Code „{e.get('code')}“")
    if e['type'] == 'timer': bits.append(f"Zeitgeber Start {e.get('startTimeInSeconds')} s, {e.get('countDirection')}, Autostart {fmt_val(e.get('autoStart'))}")
    if e['type'] == 'audio': bits.append(f"Ton {e['src'].split('/')[-1]} loop={fmt_val(e.get('loop'))} autoplay={fmt_val(e.get('autoplay'))} Lautstärke {e.get('volume')}")
    if e['type'] == 'video': bits.append(f"Video {e['src'].split('/')[-1]} autoplay={fmt_val(e.get('autoplay'))}")
    if e['type'] == 'ai-chat': bits.append(f"KI-Chat „{e.get('assistantName')}“ (siehe ki-figuren.md)")
    if e['type'] in ('iframe', 'jsxgraph'): bits.append('eigener Code (siehe sondercode/)')
    if e['type'] == 'input': bits.append(f"Texteingabe „{e.get('placeholder', '')}“")
    if e['type'] == 'multiple-choice':
        bits.append(f"Auswahlaufgabe „{e.get('headline', '')}“: " + ' | '.join(f"{'✔' if ch.get('isCorrect') else '✘'} {ch.get('content', '')}" for ch in e.get('choices', [])) + ' — weitere Einstellungen: ' + json.dumps({x: e[x] for x in e if x in ('checkButtonText', 'showCheckButton', 'maxAttempts', 'correctText', 'incorrectText', 'revealCorrectAnswers', 'attemptsRemainingText', 'layout')}, ensure_ascii=False))
    line = '- ' + ' · '.join(bits) + f"  — Name im Editor: „{e['name']}“"
    if e['type'] == 'text' and text_of(e): line += '\n  > ' + text_of(e).replace('\n', '\n  > ')
    return line

for s in SCENES:
    sid = s['id']; nr = NR[sid]
    els = sorted([e for e in cfg['elements'] if e['sceneId'] == sid], key=lambda e: e['order'])
    rules = by_scene.get(sid, [])
    with open(os.path.join(ORIG, 'szenen', f'{nr:02d}_{SID[sid]}.md'), 'w', encoding='utf-8') as f:
        f.write(f"# Szene {nr}: {SID[sid]} – „{s['name']}“\n\n")
        f.write(f"Im Original erreichbar: {'ja' if sid in reach else '**nein**'} · Führt zu: {', '.join(sorted(SID[t] for t in edges[sid])) or '–'}\n\n")
        f.write(f"Vorschau: ../vorschau/{nr:02d}_{SID[sid]}_start.jpg und _alle.jpg\n\n## Elemente (unten → oben)\n\n")
        f.write('\n'.join(elem_line(e) for e in els) + '\n\n## Regeln\n\n')
        f.write('⟂ = Animation läuft parallel weiter, die nächste Aktion wartet nicht.\n\n')
        for r in sorted(rules, key=lambda r: r['ruleNumber']):
            keys = sorted(set([key_trigger(t) for t in r['triggers']] + cond_keys(r['conditions'], []) + [key_action(a) for a in r['actions']]))
            f.write(f"### R{r['ruleNumber']}{' (im Editor ausgeschaltet – nicht übernehmen)' if r.get('disabled') else ''}\n")
            trig = [fmt_trigger(t, sid) for t in r['triggers']]
            f.write('WENN ' + '\n  ODER '.join(trig) + '\n')
            for ln in fmt_cond(r['conditions'], sid): f.write(f'UND  {ln}\n')
            f.write('DANN\n' + ''.join(f'  {i + 1}. {fmt_action(a, sid)}\n' for i, a in enumerate(r['actions'])))
            f.write('Funktionen: ' + ', '.join(f'`{k}`' for k in keys) + '\n\n')
    # Regeln, die in allen Szenen gelten, einmal gesammelt
glob = by_scene.get(None, [])
gels = [e for e in cfg['elements'] if e['sceneId'] not in SC]
if glob or gels:
    with open(os.path.join(ORIG, 'szenen', '99_global.md'), 'w', encoding='utf-8') as f:
        f.write('# Global: Elemente und Regeln ohne feste Szene (gelten überall)\n\n## Elemente\n\n')
        f.write('\n'.join(elem_line(e) for e in gels) + '\n\n## Regeln\n\n')
        for r in glob:
            f.write(f"### R{r['ruleNumber']}\nWENN " + '\n  ODER '.join(fmt_trigger(t, None) for t in r['triggers']) + '\n')
            for ln in fmt_cond(r['conditions'], None): f.write(f'UND  {ln}\n')
            f.write('DANN\n' + ''.join(f'  {i + 1}. {fmt_action(a, None)}\n' for i, a in enumerate(r['actions'])) + '\n')

# ---------- Übersicht ----------
with open(os.path.join(ORIG, 'uebersicht.md'), 'w', encoding='utf-8') as f:
    f.write(f"# Übersicht: {d.get('game', {}).get('title', '?')}\n\nExport vom {d.get('exportedAt')} · {len(SCENES)} Szenen · {len(cfg['elements'])} Elemente · {len(cfg['rules'])} Regeln ({sum(1 for r in cfg['rules'] if r.get('disabled'))} ausgeschaltet)\n\n")
    f.write('| Nr | Szenen-ID | Name im Editor | erreichbar | Elemente | Regeln | führt zu |\n|---|---|---|---|---|---|---|\n')
    for s in SCENES:
        sid = s['id']
        f.write(f"| {NR[sid]} | `{SID[sid]}` | {s['name']} | {'ja' if sid in reach else '**nein**'} | {sum(1 for e in cfg['elements'] if e['sceneId'] == sid)} | {len(by_scene.get(sid, []))} | {', '.join(sorted(SID[t] for t in edges[sid])) or '–'} |\n")
    if glob_targets: f.write(f"\nSzenenwechsel aus Regeln ohne feste Szene: {', '.join(SID[t] for t in glob_targets)}\n")
    f.write('\nNicht erreichbare Szenen können Reste, Kopien oder Entwürfe sein. Nicht nachbauen, sondern im Nachbau-Storyboard als Frage an den Hauptagenten führen.\n\n## Variablen\n\n')
    for vid, (n, owner, ty, init) in VARS.items():
        if owner and owner not in EL: continue  # Variable eines gelöschten Elements
        f.write(f"- {varname(vid)}: {ty}, Start {fmt_val(init)}" + (f" (gehört zu {SID[EL[owner]['sceneId']]}/{KEY[owner]})" if owner in EL else '') + '\n')

# ---------- Funktionen ----------
with open(os.path.join(ORIG, 'funktionen.md'), 'w', encoding='utf-8') as f:
    f.write('# Genutzte Editor-Funktionen\n\nListe der Editor-Funktionen des Originals. Jede kommt im Nachbau-Storyboard als Inhalt oder als Editor-Trick vor (Skill escape-game-storyboard, N2).\n\n| Funktion | Anzahl | Szenen |\n|---|---|---|\n')
    for k in sorted(feat):
        sc = ', '.join(f"{SID.get(s, 'global')}×{n}" for s, n in sorted(feat[k].items(), key=lambda x: NR.get(x[0], 999)))
        f.write(f'| `{k}` | {sum(feat[k].values())} | {sc} |\n')

# ---------- Layout ----------
layout, usage, SRCFILE = {}, {}, {}
for s in SCENES:
    out = {}
    for e in sorted([e for e in cfg['elements'] if e['sceneId'] == s['id']], key=lambda e: e['order']):
        x, y, rot = tf(e['transform'])
        item = dict(type=e['type'], x=round(x, 1), y=round(y, 1), w=round(e['width'], 1), h=round(e['height'], 1),
                    rot=round(rot, 2), visible=e['isVisibleAndInteractable'], order=e['order'], name=e['name'])
        if e.get('flippedHorizontally'): item['flipX'] = True
        if e['opacity'] != 1: item['alpha'] = e['opacity']
        if e['type'] in ('image', 'audio', 'video'):
            item['src'] = os.path.splitext(e['src'].split('/')[-1])[0]
            if e['type'] == 'image':
                usage[item['src']] = max(usage.get(item['src'], 0), max(e['width'], e['height']))
                SRCFILE[item['src']] = e['src'].split('/')[-1]  # Originaldatei (webp, jpg, png …)
        if e['type'] == 'text': item['text'] = text_of(e)
        if e['type'] == 'svg-shape':
            item['shape'] = e['subType']
            for k in ('fill', 'stroke', 'strokeWidth', 'variant', 'rx'):
                if e.get(k) not in (None, ''): item[k] = e[k]
        if e['type'] == 'number-code-input': item['code'] = e['code']
        out[KEY[e['id']]] = item
    layout[SID[s['id']]] = dict(name=s['name'], elements=out)
json.dump(dict(stage=dict(w=1280, h=720), scenes=layout), open(os.path.join(PAK, 'layout.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

json.dump(dict(scenes={SID[s['id']]: dict(nr=NR[s['id']], name=s['name'], reachable=s['id'] in reach) for s in SCENES},
               elements={eid: f"{SID[e['sceneId']]}/{KEY[eid]}" for eid, e in EL.items()},
               features={k: sum(v.values()) for k, v in feat.items()}),
          open(os.path.join(ORIG, 'daten.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- Dateien holen ----------
cache = A.assets_cache or os.path.join(OUT, 'quelle')
os.makedirs(cache, exist_ok=True)
missing = []
for p in d.get('assetUrls', []):
    name = p.split('/')[-1]
    # Die Exportdatei ist fremde Eingabe: nur Pfade auf HOST, keine Ausbrüche aus dem Cache-Ordner.
    if not p.startswith('/') or p.startswith('//') or '..' in p.split('/') or re.search(r'[\\\x00-\x1f]', p) or name in ('', '.', '..'):
        missing.append(p); continue
    fn = os.path.join(cache, name)
    if os.path.exists(fn) and os.path.getsize(fn) > 0: continue
    if A.no_download: missing.append(p); continue
    r = subprocess.run(['curl', '-sSfL', '--proto', '=https', '--proto-redir', '=https', '--max-time', '60', '-o', fn, HOST + urllib.parse.quote(p)], capture_output=True)  # Leerzeichen, Umlaute
    if r.returncode != 0:
        missing.append(p)
        if os.path.exists(fn): os.remove(fn)

if not A.no_images:
    from PIL import Image, ImageDraw, ImageFont
    manifest = {}
    for src, disp in sorted(usage.items()):
        fn = os.path.join(cache, SRCFILE.get(src, src + '.webp'))
        if not os.path.exists(fn): continue
        im = Image.open(fn); im.load()
        target = min(max(im.size), int(math.ceil(disp * 1.5)), 2048)
        if max(im.size) > target:
            fct = target / max(im.size)
            im = im.resize((max(1, round(im.width * fct)), max(1, round(im.height * fct))), Image.LANCZOS)
        has_alpha = im.mode in ('RGBA', 'LA') or 'transparency' in im.info
        im = im.convert('RGBA' if has_alpha else 'RGB')
        p = os.path.join(PAK, 'assets', 'img', src + '.webp')
        im.save(p, 'WEBP', quality=82, method=4)
        manifest[src] = dict(w=im.width, h=im.height, bytes=os.path.getsize(p))
    json.dump(manifest, open(os.path.join(PAK, 'assets', 'manifest.json'), 'w'), indent=1)
    for p in d.get('assetUrls', []):
        fn = os.path.join(cache, p.split('/')[-1])
        sub = 'audio' if '/audios/' in p else 'video' if '/videos/' in p else None
        if sub and os.path.exists(fn):
            os.makedirs(os.path.join(PAK, 'assets', sub), exist_ok=True); shutil.copy(fn, os.path.join(PAK, 'assets', sub))

    # ---------- Vorschaubilder ----------
    try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
    except Exception: font = ImageFont.load_default()
    def render(s, mode):
        c = Image.new('RGBA', (1280, 720), (70, 70, 70, 255)); dr = ImageDraw.Draw(c); labels = []
        for e in sorted([e for e in cfg['elements'] if e['sceneId'] == s['id']], key=lambda e: e['order']):
            vis = e['isVisibleAndInteractable']
            if mode == 'start' and not vis: continue
            X, Y, R = tf(e['transform']); w, h = max(1, int(e['width'])), max(1, int(e['height']))
            X0, Y0 = X, Y
            if e['type'] == 'image':
                fn = os.path.join(cache, e['src'].split('/')[-1])
                if os.path.exists(fn):
                    im = Image.open(fn).convert('RGBA').resize((w, h))
                    if e.get('flippedHorizontally'): im = im.transpose(Image.FLIP_LEFT_RIGHT)
                    op = e['opacity'] * (1 if vis or mode == 'start' else 0.55)
                    if op < 1: im.putalpha(im.getchannel('A').point(lambda a, op=op: int(a * op)))
                    if R:
                        im2 = im.rotate(-R, expand=True, resample=Image.BICUBIC); X += (w - im2.width) / 2; Y += (h - im2.height) / 2; im = im2
                    c.alpha_composite(im, (int(X), int(Y))) if X >= 0 and Y >= 0 else c.paste(im, (int(X), int(Y)), im)
            elif e['type'] == 'text' and mode == 'start':
                dr.text((X + 2, Y + 2), text_of(e)[:200], fill=(255, 255, 255), font=font)
            if mode == 'alle':
                col = (255, 60, 60) if not vis else (60, 200, 255)
                if R:  # gedrehtes Element: gedrehtes Rechteck zeichnen
                    cx, cy, rad = X0 + w / 2, Y0 + h / 2, math.radians(R)
                    pts = [(cx + dx * math.cos(rad) - dy * math.sin(rad), cy + dx * math.sin(rad) + dy * math.cos(rad)) for dx, dy in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2))]
                    dr.polygon(pts, outline=col, width=2 if e['type'] != 'image' else 1)
                else: dr.rectangle([X0, Y0, X0 + w, Y0 + h], outline=col, width=2 if e['type'] != 'image' else 1)
                labels.append((X0 + 3, Y0 + 2, KEY[e['id']][:30], col))
        for x, y, t, col in labels:
            bb = dr.textbbox((x, y), t, font=font); dr.rectangle(bb, fill=(0, 0, 0, 200)); dr.text((x, y), t, fill=col, font=font)
        return c.convert('RGB')
    for s in SCENES:
        for mode in ('start', 'alle'):
            render(s, mode).save(os.path.join(ORIG, 'vorschau', f"{NR[s['id']]:02d}_{SID[s['id']]}_{mode}.jpg"), quality=80)

# ---------- Abschluss ----------
print(f"Szenen {len(SCENES)} (erreichbar {len(reach)}), Elemente {len(cfg['elements'])}, Regeln {len(cfg['rules'])}, Funktionen {len(feat)}")
if missing: print(f'WARNUNG: {len(missing)} Dateien nicht geladen (z. B. {missing[0]}). Netz prüfen oder Dateien in {cache} ablegen.')
