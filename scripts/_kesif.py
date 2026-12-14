import re, urllib.request
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
def al(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA,'Referer':'https://www.vap.org.tr/'}),timeout=60).read().decode('utf-8','ignore')
for f in ['KapNominalEndeks.html','KapCiroEndeks.html']:
    u='https://mobil.vap.org.tr/workspace/'+f
    try: s=al(u)
    except Exception as e: print('HATA',u,e); continue
    print('=====',f,len(s))
    for i in range(0,min(len(s),60000),4000): print(s[i:i+4000])
    for m in sorted(set(re.findall(r'(?:src|href)=["\']([^"\']+)["\']',s))): print('BAG',m)
