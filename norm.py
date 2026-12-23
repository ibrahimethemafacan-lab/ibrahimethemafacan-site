# Türkçe metni seslendirmeye hazırlar: sayılar, yüzdeler, kısaltmalar
import re
B=['','bir','iki','üç','dört','beş','altı','yedi','sekiz','dokuz']
O=['','on','yirmi','otuz','kırk','elli','altmış','yetmiş','seksen','doksan']
def uclu(n):
    s=[]
    y,o,b=n//100,n//10%10,n%10
    if y: s.append('yüz' if y==1 else B[y]+' yüz')
    if o: s.append(O[o])
    if b: s.append(B[b])
    return ' '.join(s)
def sayi(n):
    n=int(n)
    if n==0: return 'sıfır'
    ad=['','bin','milyon','milyar','trilyon','katrilyon']; out=[]; i=0
    while n:
        k=n%1000
        if k:
            if i==1 and k==1: out.append('bin')
            else: out.append((uclu(k)+' '+ad[i]).strip())
        n//=1000; i+=1
    return ' '.join(reversed(out))
SIRA={'bir':'birinci','iki':'ikinci','üç':'üçüncü','dört':'dördüncü','beş':'beşinci','altı':'altıncı','yedi':'yedinci','sekiz':'sekizinci','dokuz':'dokuzuncu','on':'onuncu','yirmi':'yirminci','otuz':'otuzuncu','kırk':'kırkıncı','elli':'ellinci','altmış':'altmışıncı','yetmiş':'yetmişinci','seksen':'sekseninci','doksan':'doksanıncı','yüz':'yüzüncü','bin':'bininci','milyon':'milyonuncu','milyar':'milyarıncı','sıfır':'sıfırıncı'}
def sira(n):
    w=sayi(n).split(); w[-1]=SIRA[w[-1]]; return ' '.join(w)
def ondalik(t,k):
    k2='sıfır '*(len(k)-len(k.lstrip('0')))+(sayi(k) if k.strip('0') else '')
    return sayi(t)+' virgül '+k2.strip()
KIS={'KAP':'kap','MKK':'me ka ka','BIST':'bist','TEFAS':'tefas','SPK':'se pe ka','KGK':'ka ge ka','MACD':'mak di','VİOP':'viyop','TPP':'te pe pe','BOBİ':'bobi','TLREF':'te le ref','BEFAS':'befas','ISIN':'isin','ÖPP':'ö pe pe','EFT':'e fe te','RSI':'ar es ay','VHF':'ve he fe','OUCH':'auç','ITCH':'iç','TL':'lira','KÜMİ':'kümi','CDS':'si di es','BISTECH':'bistek','TR':'te re','MM':'me me','TMS':'te me se','BBB':'be be be','TAP':'tap','FKB':'fe ka be','TSPB':'te se pe be','SPEK':'spek','QH':'kü ha','EMIR':'emir','IMF':'ay em ef','SWIFT':'svift','AT':'a te','TCI':'ti si ay','BB':'be be','STRIP':'strip','THYAO':'te ha ye a o','AA':'a a','NACE':'nace','ESG':'i es ci','MASAK':'masak','FATF':'fatıf','FOBİM':'fobim','PTT':'pe te te','NFC':'en ef si','BDDK':'be de de ka','ABD':'a be de','TOBB':'tob','POS':'pos','ONLINE':'onlayn','ISO':'iso','TSE':'te se e','MERSİS':'mersis','ETAHS':'etahs','SMS':'se me se','ATM':'a te me','IŞİD':'ışid','DEAŞ':'deaş','SDN':'es di en','OFAC':'ofak','MONEYVAL':'manival','PKK':'pe ka ka','EMKT':'e me ka te','FAST':'fast','TÜBİTAK':'tübitak','BEDAŞ':'bedaş','ASKİ':'aski','III':'üç','TCMB':'te ce me be','TS':'te se','EN':'e ne','IEC':'i e ce','SPL':'se pe le','TMSF':'te me se fe','BM':'be me','KHK':'ka he ka','LM':'el em','IS':'ay es','TOKİ':'toki','OECD':'o e ce de','ADR':'a de re','EDR':'e de re','GDR':'ge de re','KOBİ':'kobi','SOX':'soks','DİBS':'dibs','CEDEL':'sedel','URF':'u re fe','KYBF':'ka ye be fe','STAR':'star','GRI':'ge re i','IIRC':'i i re ce','BNK':'be ne ka','PRIV':'priv','FTSE':'futsi','IP':'ay pi'}
OZEL=[('AT and T','ey ti end ti'),('FixAPI','fiks ey pi ay'),('Standard and Poor','Standırd end Pur'),("Standard & Poor",'Standırd end Pur'),("Poor's",'Purs'),("Moody's",'Mudiz'),('Du Pont','Dü Pon'),('roll over','rol ovır'),('Ar-Ge','arge'),('Baa','be a a'),
('swap','svap'),('Swap','Svap'),('forward','forvırd'),('Forward','Forvırd'),('futures','fyuçırs'),('Futures','Fyuçırs'),('spread','spred'),('leasing','lizing'),('Leasing','Lizing'),('forfaiting','forfeyting'),('Forfaiting','Forfeyting'),('eurobond','yurobond'),('Eurobond','Yurobond'),
('Max','Maks'),('Weber','Veber'),('Minow','Minov'),('Bretton','Bretın'),('Woods','Vuds'),('Nasdaq','Nazdak'),('Dow','Dav'),('Jones','Cons'),('Markowitz','Markovits'),('Matrix','Matriks'),('Beebower','Bibover'),('Fix','Fiks'),('Sharpe','Şarp'),('Treynor','Treynır'),('Jensen','Censın'),('Macaulay','Makoley'),('Black','Blek'),('Scholes','Şols'),('Fisher','Fişır'),('Miller','Milır'),('Modigliani','Modilyani'),('Porter','Portır'),('Means','Mins'),('Vishny','Vişni'),('Elliot','Elyıt'),('Keiretsu','Keyretsu'),('Chaebol','Çebol'),('Cadbury','Kedbıri'),('Berle','Börl'),('Kimberley','Kimbırli'),('Dodd','Dad'),('Frank','Frenk'),('Basel','Bazel'),('Chrysler','Kraysler'),('Daimler','Daymler'),('Luca','Luka'),('Pacioli','Paçoli'),('Cressey','Kresi'),('Euroclear','Yuroklir'),('Clearstream','Klirstrim'),('French','Frenç'),('Carhart','Karhart'),('Roll','Rol'),('Burns','Börns'),('Mitchell','Miçıl'),('Nelson','Nelsın'),('Fibonacci','Fibonaççi'),('Brinson','Brinsın'),('Hood','Hud'),('Bailey','Beyli'),('WorldCom','Vörldkom'),('Solow','Solov'),('Oxley','Oksli'),('execute','egzekyut'),('equity','ekuiti'),('Edgeworth','Ecvört'),('Sweezy','Svizi'),('Shaw','Şov'),('Wallace','Volıs'),('Hawthorne','Hotorn'),('Western','Vestırn'),('explain','ekspleyn'),('whistleblowing','vislbloving'),('New','Nyu')]
HARF={'B':'be','C':'ce','D':'de','F':'fe','G':'ge','H':'he','J':'je','K':'ke','L':'le','M':'me','N':'ne','P':'pe','Q':'kü','R':'re','S':'se','T':'te','V':'ve','W':'dabıl yu','X':'iks','Y':'ye','Z':'ze','Ç':'çe','Ş':'şe'}
def norm(t):
    t=' '+re.sub(r'\s+',' ',t.replace('’',"'"))+' '
    for a,b in OZEL: t=re.sub(r'(?<![\w])'+re.escape(a),b,t)
    t=re.sub(r"\bTL(?=')",'te le',t)
    t=re.sub(r'\b([A-ZÇĞİÖŞÜ]{2,})\b',lambda m:KIS.get(m.group(1),m.group(1)),t)
    t=t.replace('’',"'")
    t=re.sub(r'(?<![\w\'])([BCDFGHJKLMNPQRSTVWXYZÇŞ])(?![\w])',lambda m:HARF[m.group(1)],t)
    N=r'(\d{1,3}(?:\.\d{3})+|\d+)'
    def tam(s): return s.replace('.','')
    t=re.sub(r'%\s?'+N+r',(\d+)',lambda m:'yüzde '+ondalik(tam(m.group(1)),m.group(2)),t)
    t=re.sub(r'%\s?'+N,lambda m:'yüzde '+sayi(tam(m.group(1))),t)
    t=re.sub(N+r',(\d+)',lambda m:ondalik(tam(m.group(1)),m.group(2)),t)
    t=re.sub(r'(\d)\s?[–-]\s?(\d)',r'\1 ile \2',t)
    t=re.sub(r'\b(\d{1,2})/(\d{1,3})\b',lambda m:sayi(m.group(2))+(' de ' if False else ' bölü ')+sayi(m.group(1)) if False else sayi(m.group(1))+' bölü '+sayi(m.group(2)),t)
    t=re.sub(r'(?<![\d.])(\d{1,3})\.(?= [a-zçğıöşü])',lambda m:sira(m.group(1)),t)
    t=re.sub(N,lambda m:sayi(tam(m.group(1))),t)
    t=re.sub(r"(\w)'(\w)",r'\1\2',t)
    t=t.replace('/',' ')
    t=re.sub(r'\s[–—]\s',', ',t).replace('"','').replace('“','').replace('”','')
    return re.sub(r'\s+',' ',t).strip()
if __name__=='__main__':
    for s in ["250.000 liralık faizde %15 stopaj 37.500 liradır.","1.494'te Luca, %2,5 ve 0,05; 1. bölüm 2026. Sonra 10-15 gün, 1/3'ü, 1.000.000.000 TL, SPK'nın 1001 2100 101"]: print(norm(s))
