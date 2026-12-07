"""Генерирует *_bua.ts и *_bua.desktop.yaml во всех репозиториях lxqt/ из lxqt_bua.json."""
import sys,glob,re,os,json
from xml.sax.saxutils import escape
tr=json.load(open(sys.argv[1],encoding='utf-8'))
root='lxqt'; made=[]; missing=set()
def esc(s): return escape(s,{'"':'&quot;',"'":'&apos;'})
MSG=re.compile(r'(<message(?P<attr>[^>]*)>)(?P<body>.*?)(</message>)',re.S)
SRC=re.compile(r'<source>(.*?)</source>',re.S)
TRN=re.compile(r'<translation[^>]*?(/>|>.*?</translation>)',re.S)
import html
for ts in sorted(glob.glob(f'{root}/**/*_ru.ts',recursive=True)):
    tmpl=ts.replace('_ru.ts','.ts'); out=ts.replace('_ru.ts','_bua.ts')
    s=open(tmpl,encoding='utf-8').read()
    s=re.sub(r'<TS version="([^"]+)"[^>]*>',r'<TS version="\1" language="bua">',s,1)
    def repl(m):
        body=m.group('body'); sm=SRC.search(body)
        src=html.unescape(sm.group(1))
        t=TRN.search(body)
        if t and re.search(r'type="(vanished|obsolete)"',t.group(0)): return m.group(0)
        if src not in tr: missing.add(src); return m.group(0)
        v=esc(tr[src])
        if 'numerus="yes"' in m.group('attr'):
            new=f'<translation><numerusform>{v}</numerusform></translation>'
        else:
            new=f'<translation>{v}</translation>'
        return m.group(1)+body[:t.start()]+new+body[t.end():]+m.group(4)
    s=MSG.sub(repl,s)
    open(out,'w',encoding='utf-8').write(s); made.append(out)
for y in sorted(glob.glob(f'{root}/**/*_ru.desktop.yaml',recursive=True)):
    tmpl=y.replace('_ru.desktop.yaml','.desktop.yaml'); out=y.replace('_ru.desktop.yaml','_bua.desktop.yaml')
    lines=[]
    for l in open(tmpl,encoding='utf-8'):
        m=re.match(r'(Desktop Entry/\w+): "(.*)"\s*$',l)
        if not m: continue
        if m.group(2) not in tr: missing.add(m.group(2)); continue
        lines.append(f'{m.group(1)}: "{tr[m.group(2)]}"\n')
    open(out,'w',encoding='utf-8').write(''.join(lines)); made.append(out)
print(len(made),'файлов; не найдено переводов:',len(missing))
for x in sorted(missing)[:10]: print('  ',repr(x))
