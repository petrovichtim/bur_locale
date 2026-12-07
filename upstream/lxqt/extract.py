import sys,glob,re,os,json
import xml.etree.ElementTree as ET
root='lxqt'
items={}  # source -> {ru, numerus, where}
def add(src,ru,num,where):
    it=items.setdefault(src,{'en':src,'ru':ru,'numerus':num,'where':[]})
    if where not in it['where']: it['where'].append(where)
    if not it['ru'] and ru: it['ru']=ru
for repo in sorted(os.listdir(root)):
    for ts in glob.glob(f'{root}/{repo}/**/*_ru.ts',recursive=True):
        tmpl=ts.replace('_ru.ts','.ts')
        assert os.path.exists(tmpl),tmpl
        ru={}
        for m in ET.parse(ts).getroot().iter('message'):
            t=m.find('translation')
            if t is None: continue
            ru[m.findtext('source')]=(t.text or '') if not len(t) else ' | '.join(x.text or '' for x in t)
        for c in ET.parse(tmpl).getroot().iter('context'):
            for m in c.iter('message'):
                t=m.find('translation')
                if t is not None and t.get('type') in('vanished','obsolete'): continue
                s=m.findtext('source')
                add(s,ru.get(s,''),m.get('numerus')=='yes',repo)
    for y in glob.glob(f'{root}/{repo}/**/*_ru.desktop.yaml',recursive=True):
        tmpl=y.replace('_ru.desktop.yaml','.desktop.yaml')
        rd=lambda p:dict(re.match(r'Desktop Entry/(\w+): "(.*)"',l.strip()).groups() for l in open(p,encoding='utf-8') if l.strip())
        en=rd(tmpl); ru=rd(y)
        for k,v in en.items(): add(v,ru.get(k,''),False,repo+':desktop')
json.dump(list(items.values()),open('lxqt_strings.json','w'),ensure_ascii=False,indent=1)
print(len(items), sum(1 for i in items.values() if i['numerus']))
