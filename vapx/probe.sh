cp veriler/enflasyon.json /tmp/onceki.json
python3 scripts/enflasyon_json.py
python3 - <<'P'
import json
a=json.load(open('/tmp/onceki.json')); b=json.load(open('veriler/enflasyon.json'))
print('ay ayni:',a['ay']==b['ay'],'ytd',a['ytd'],b['ytd'],'tcmb ayni:',a['tcmb']==b['tcmb'])
if a['ay']!=b['ay']:
    for x,y in zip(a['ay'],b['ay']):
        if x!=y: print(x,y)
P
