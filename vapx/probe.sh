python3 scripts/vap_yatirimci.py
python3 -c "
import json;J=json.load(open('veriler/vap-yatirimci.json'));F=J['fon'];print(F['ay']);print('toplam',[round(sum(t['t'][i] for t in F['tur'])) for i in range(len(F['ay']))]);[print(t['ad'],t['t'][-1],t['n'][-1]) for t in F['tur']];print(J['gun'])"
