# Lee las listas de prospectos y arma prospectos.json con teléfonos listos para wa.me.
import csv, glob, json, re, unicodedata, os
BASE = os.path.join(os.path.dirname(__file__), '..', '..', 'research_notes', 'Listas de prospectos')
PHONE = re.compile(r'(\+?\d[\d\s\-().]{6,}\d)')
MAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+')

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def ar(raw):
    d = re.sub(r'\D', '', raw)
    if d.startswith('54'): d = d[2:]
    if d.startswith('9') and len(d) == 11: d = d[1:]
    d = d.lstrip('0')
    if len(d) == 12:  # trae el "15" del celular después del código de área
        for a in (2, 3, 4):
            if d[a:a+2] == '15': d = d[:a] + d[a+2:]; break
    if len(d) == 8: d = '11' + d  # número de CABA/AMBA sin código de área
    return '549' + d if len(d) == 10 else None

def es(raw):
    d = re.sub(r'\D', '', raw)
    if d.startswith('34') and len(d) == 11: d = d[2:]
    return '34' + d if len(d) == 9 else None

items = []
for f in sorted(glob.glob(os.path.join(BASE, '*.csv'))):
    if 'global' in f: continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        c = r['Contacto']
        spain = 'España' in r['Ciudad / país']
        phones = []
        for m in PHONE.finditer(c):
            before = c[max(0, m.start()-25):m.start()].lower()
            n = (es if spain else ar)(m.group(1))
            if n and n not in [p['n'] for p in phones]:
                wa = 'whatsapp' in before or re.search(r'\bcel', before) is not None or (spain and n[2] in '67') or (not spain and m.group(1).strip().startswith('+54 9'))
                phones.append({'n': n, 'ver': m.group(1).strip(), 'wa': wa})
        items.append({'id': slug(r['Nombre']), 'nombre': r['Nombre'], 'cat': r['Tipo'], 'ciudad': r['Ciudad / país'],
                      'contacto': c, 'fuente': r['De dónde salió'], 'nota': r['Notas'], 'tel': phones,
                      'mail': (MAIL.findall(c) or [None])[0]})
# Suma los teléfonos que se buscaron después para los que no tenían contacto
extra = os.path.join(os.path.dirname(__file__), 'telefonos_encontrados.csv')
if os.path.exists(extra):
    por_id = {i['id']: i for i in items}
    for r in csv.DictReader(open(extra, encoding='utf-8')):
        it, t = por_id.get(r['id']), r['telefono'].strip()
        if not it or not t or it['tel']: continue
        n = (es if 'España' in it['ciudad'] else ar)(t)
        if n:
            it['tel'].append({'n': n, 'ver': t, 'wa': r['es_whatsapp'].strip().lower() == 'si'})
            if r['fuente'].strip(): it['fuente'] = r['fuente'].strip()
json.dump(items, open(os.path.join(os.path.dirname(__file__), 'prospectos.json'), 'w'), ensure_ascii=False)
con = [i for i in items if i['tel']]
print(len(items), 'prospectos;', len(con), 'con teléfono;', sum(1 for i in con if any(p['wa'] for p in i['tel'])), 'con WhatsApp marcado;', sum(1 for i in items if not i['tel'] and i['mail']), 'solo mail')
html = open(os.path.join(os.path.dirname(__file__), 'plantilla.html'), encoding='utf-8').read()
datos = json.dumps(items, ensure_ascii=False).replace('</', '<\\/')
open(os.path.join(os.path.dirname(__file__), 'index.html'), 'w', encoding='utf-8').write(html.replace('/*DATOS*/[]', datos))
