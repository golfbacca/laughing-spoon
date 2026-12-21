import re,csv,json,os,subprocess,unicodedata,sys
from parse_k import parse
def nz(s): return unicodedata.normalize('NFKC',s or '')
ipo=[r[:4] for r in csv.reader(open('jpx_ipo.csv',encoding='utf-8'))]+[r for r in csv.reader(open('dec21.csv',encoding='utf-8'))]
def outline(code):
    p=f'raw/o/{code}.pdf'
    if not os.path.exists(p): return {}
    try: t=subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout
    except Exception: return {}
    t=nz(t); d={}
    def g(lbl):
        m=re.search(lbl+r'\s{2,}(.+)',t); return m.group(1).strip() if m else ''
    d['rep']=g(r'代\s*表\s*者\s*の\s*役\s*職\s*氏\s*名')
    d['est']=g(r'設\s*立\s*年\s*月\s*日')
    d['prev']=g(r'既\s*上\s*場\s*市\s*場')
    return d
VC=re.compile(r'投資事業|ベンチャー|キャピタル|ファンド|Fund|FUND|Capital|CAPITAL|Venture|VENTURE|L\.?P\.?$|LPS|インベストメント|Investment|INVESTMENT|パートナーズ|Partners|PARTNERS|イノベーション|グロース|組合',)
NOTVC=re.compile(r'持株会|信託|カストディ|証券|ブラウン|ステート|BNY|バンク|BANK|Bank|ノーザン|JPモルガン|モルガン|ゴールドマン|UBS|銀行|自己株')
rows=[]
for date,code,name,mkt in ipo:
    k=parse(code) or {}
    o=outline(code)
    hs=[(nz(n),p) for n,p in k.get('holders',[]) if '自己株' not in n]
    vcs=[n for n,p in hs if VC.search(n) and not NOTVC.search(n)]
    rep=o.get('rep','')
    repname=re.sub(r'\s','',re.sub(r'^.*?(社長|CEO|会長|執行役員|取締役|執行役)\s+','',rep)) if rep else ''
    repname=re.sub(r'\(.*','',repname)
    top=hs[0][0] if hs else ''
    rows.append(dict(date=date,code=code,name=nz(k.get('name') or name),jpxname=nz(name),mkt0=mkt,mkt=nz(k.get('market','')),cap=k.get('cap'),period=k.get('period',''),
        rep=rep,repname=repname,est=o.get('est',''),prev=o.get('prev',''),top=top,toppct=hs[0][1] if hs else '',
        top_is_rep= bool(repname) and re.sub(r'\s','',top)==repname, nvc=len(vcs),vcs=' / '.join(vcs),holders=' / '.join(f'{n} {p}%' for n,p in hs),fetched=bool(k)))
json.dump(rows,open('rows.json','w'),ensure_ascii=False,indent=0)
f=[r for r in rows if r['fetched']]
print('total',len(rows),'fetched',len(f),'nocap',sum(r['cap'] is None for r in f),'noholders',sum(not r['top'] for r in f))
c=[r for r in f if r['cap'] is not None and r['cap']<=300]
print('cap<=300',len(c),'nvc<=1',sum(r['nvc']<=1 for r in c),'top_is_rep',sum(r['top_is_rep'] and r['nvc']<=1 for r in c))
