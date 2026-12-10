#!/usr/bin/env python3
"""Deterministischer Spec-Check (Pass 1 des Spec-Reviews). Aufruf: python3 tools/spec_check.py docs"""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'docs')
errors, warnings, infos = [], [], []
ign = root / 'spec-check-ignore.txt'
ignore = [l.strip() for l in ign.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')] if ign.exists() else []


def report(level, msg):
    if any(i in msg for i in ignore):
        infos.append(msg)
    else:
        (errors if level == 'E' else warnings).append(msg)


def rd(p):
    return p.read_text(encoding='utf-8')


STATUS = {'Draft', 'Reviewed', 'Approved', 'Implemented', 'Tested', 'Done', 'Obsolete'}
END = re.compile(r'(Use case ends\.|Use case continues at step \d+\.|Der Use Case endet\.|Der Use Case wird bei Schritt \d+ fortgesetzt\.)')
BLOCK = ['SMTP', 'JWT', 'bcrypt', 'SHA', 'SELECT', 'INSERT', 'regex', 'Exception', 'dropdown', 'Dropdown', 'Toast', 'Dialogfeld', 'onClick']
VAGUE = ['angemessen', 'usw.', 'etc.', 'und so weiter', 'appropriately']

req_path = root / 'requirements.md'
defined, obsolete = set(), set()
if req_path.exists():
    for line in rd(req_path).splitlines():
        m = re.match(r'^[\s>\-\*\|#]*\**\s*((?:FR|NFR|C)-\d+)', line)
        if m:
            defined.add(m.group(1))
            if 'Obsolete' in line:
                obsolete.add(m.group(1))
else:
    report('E', 'docs/requirements.md fehlt')

puml = root / 'use_cases.puml'
diagram = {}
if puml.exists():
    for uid, name in re.findall(r'usecase\s+"(UC-\d+)\\n([^"]+)"', rd(puml)):
        diagram[uid] = name.strip()
else:
    report('E', 'docs/use_cases.puml fehlt')

files, texts, brs = {}, {}, {}
for p in sorted((root / 'use_cases').glob('UC-*.md')):
    files[re.match(r'(UC-\d+)', p.name).group(1)] = p
for uid in diagram:
    if uid not in files:
        report('E', uid + ': im Diagramm, aber keine Datei')
for uid in files:
    if uid not in diagram:
        report('E', uid + ': Datei vorhanden, aber nicht im Diagramm')
cited_fr = set()
for uid, p in files.items():
    texts[uid] = rd(p)
    brs[uid] = set(re.findall(r'^### (BR-\d+)', texts[uid], re.M))

for uid in files:
    t = texts[uid]
    name = re.search(r'\*\*Use Case Name:\*\*\s*(.+)', t)
    if name and uid in diagram and name.group(1).strip() != diagram[uid]:
        report('E', uid + ': Name weicht vom Diagramm ab (' + name.group(1).strip() + ' / ' + diagram[uid] + ')')
    idm = re.search(r'\*\*Use Case ID:\*\*\s*(UC-\d+)', t)
    if not idm or idm.group(1) != uid:
        report('E', uid + ': Use Case ID im Dokument passt nicht zum Dateinamen')
    st = re.search(r'\*\*Status:\*\*\s*(\w+)', t)
    if not st or st.group(1) not in STATUS:
        report('E', uid + ': ungültiger Status')
    rq = re.search(r'\*\*Requirements:\*\*(.+)', t)
    ids = re.findall(r'\b((?:FR|NFR|C)-\d+)\b', rq.group(1)) if rq else []
    if not any(i.startswith('FR-') for i in ids):
        report('E', uid + ': Requirements-Zeile ohne FR')
    for i in ids:
        cited_fr.add(i)
        if i not in defined:
            report('E', uid + ': ' + i + ' existiert nicht in requirements.md')
    main = re.search(r'^## Main Success Scenario\s*$(.*?)^## ', t, re.M | re.S)
    steps = re.findall(r'^(\d+)\.\s+(.+)$', main.group(1), re.M) if main else []
    if not 3 <= len(steps) <= 9:
        report('W', uid + ': ' + str(len(steps)) + ' Hauptschritte (Vorgabe 3 bis 9)')
    alt = re.search(r'^## Alternative Flows\s*$(.*?)^## ', t, re.M | re.S)
    flows = re.split(r'^### (?=A\d+)', alt.group(1), flags=re.M)[1:] if alt else []
    anchored = set()
    for f in flows:
        title = f.splitlines()[0][:2]
        trig = re.search(r'\*\*Trigger:\*\*.*?\((?:step|Schritt|steps|Schritte) ([\d\-–, ]+)\)', f)
        if not trig:
            report('E', uid + ' ' + title + ': Trigger ohne Schrittanker')
        else:
            anchored.update(int(x) for x in re.findall(r'\d+', trig.group(1)))
        lines = [l for l in f.splitlines() if re.match(r'^\d+\.', l)]
        if not lines or not END.search(lines[-1]):
            report('E', uid + ' ' + title + ': kein ausdrückliches Ende')
    for n, s in steps:
        if re.search(r'validiert|validates', s) and int(n) not in anchored:
            report('W', uid + ': Validierung in Schritt ' + n + ' ohne Alternativfluss')
    fp = re.search(r'### Failure Postconditions\s*$(.*?)(?=^## |\Z)', t, re.M | re.S)
    if not fp or not re.search(r'^\s*-\s+\S', fp.group(1), re.M):
        report('E', uid + ': Failure Postconditions leer')
    sp = re.search(r'### Success Postconditions\s*$(.*?)^###', t, re.M | re.S)
    if not sp or not re.search(r'^\s*-\s+\S', sp.group(1), re.M):
        report('E', uid + ': Success Postconditions leer')
    body = re.sub(r'^## Business Rules.*', '', t, flags=re.M | re.S)
    local = set(re.findall(r'(?<![\w-] )(?<!UC-\d\d\d )\bBR-\d+', body))
    for b in local:
        if b not in brs[uid]:
            report('E', uid + ': ' + b + ' zitiert, aber nicht definiert')
    for b in brs[uid]:
        if b not in local:
            report('W', uid + ': ' + b + ' definiert, aber nirgends zitiert')
    for u2, b2 in re.findall(r'(UC-\d+) (BR-\d+)', t):
        if u2 not in brs or b2 not in brs[u2]:
            report('E', uid + ': Verweis ' + u2 + ' ' + b2 + ' löst nicht auf')
    for w in set(re.findall(r'\bvalidates\b|checks whether', t)):
        report('W', uid + ': englische Verbform ' + w + ' (deutsch: validiert, dass)')
    for w in BLOCK:
        if re.search(r'\b' + w + r'\b', t):
            report('W', uid + ': Zone-3-Begriff ' + w)
    for w in VAGUE:
        if w in t:
            report('W', uid + ': vager Ausdruck ' + w)

for i in sorted(defined):
    if i.startswith('FR-') and i not in obsolete and i not in cited_fr:
        report('E', i + ': von keinem Use Case realisiert')

amounts = {}
for uid, t in texts.items():
    for a in set(re.findall(r'CHF\s?\d[\d.,]*', t)):
        amounts.setdefault(a, set()).add(uid)
for a, u in amounts.items():
    if len(u) > 1:
        report('W', 'Betrag ' + a + ' steht in ' + ', '.join(sorted(u)) + ' (nur in Requirements/Constraints festhalten und verweisen)')

print('Spec-Check: ' + str(len(files)) + ' Use Cases, ' + str(len(defined)) + ' Requirements')
for tag, lst in (('FEHLER', errors), ('WARNUNG', warnings), ('AKZEPTIERT', infos)):
    for m in lst:
        print('[' + tag + '] ' + m)
print('Fehler: %d, Warnungen: %d, akzeptiert: %d' % (len(errors), len(warnings), len(infos)))
sys.exit(1 if errors else 0)
