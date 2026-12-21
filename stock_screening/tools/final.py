import json,glob,csv,re,collections,os
from parse_k import parse
import unicodedata
nz=lambda s:unicodedata.normalize('NFKC',s or '')
R={r['code']:r for r in json.load(open('rows3.json'))}
VC=re.compile(r'投資事業|ベンチャー|キャピタル|Capital|Venture|ファンド|Fund')
HIK=re.compile(r'光通信|UH ?Partners|HIKARI')
for r in csv.reader(open('regional.csv',encoding='utf-8')):
    if r[1] in R: continue
    k=parse(r[1]) or {}
    hs=[(nz(n),p) for n,p in k.get('holders',[]) if '自己株' not in n]
    v=[n for n,p in hs if VC.search(n) and not HIK.search(n)]
    R[r[1]]=dict(date=r[0],code=r[1],name=nz(k.get('name') or r[2]),mkt0=r[3],mkt=nz(k.get('market','')),cap=k.get('cap'),period=k.get('period',''),rep='',est='',
      top=hs[0][0] if hs else '',toppct=hs[0][1] if hs else '',vcfirms=v,nvc3=len(v),holders=' / '.join(f'{n} {p}%' for n,p in hs),
      st='nodata' if k.get('cap') is None else ('cap' if k['cap']>300 else ('vc2' if len(v)>=2 else 'ok')))
A={}
for f in sorted(glob.glob('res/b*.json'))+sorted(glob.glob('res/v*.json')):
    for x in json.load(open(f)): A[str(x['code'])]=x
OKT={'president':'社長本人','president_asset_co':'社長の資産管理会社','vice_president':'副社長本人','vp_asset_co':'副社長の資産管理会社','chairman':'会長本人','chairman_asset_co':'会長の資産管理会社','advisor':'相談役本人','advisor_asset_co':'相談役の資産管理会社'}
OTH={'other_officer':'その他の役員（社長・副社長・会長・相談役以外）','non_officer_individual':'役員でない個人','parent_or_corporate':'親会社・事業会社など','fund':'ファンド','unclear':'不明'}
JUDGE={'669A':'筆頭株主は共同代表の荒川氏（代表取締役だが肩書は社長・副社長・会長・相談役でない）。社長の橋場氏は創業者で2位',
 '220A':'創業者の古澤氏は共同代表（代表取締役執行役員Founder）で、筆頭株主は古澤氏の資産管理会社。「社長」肩書の稲次氏は創業者でない',
 '584A':'社長は共同創業者だが、筆頭株主は共同創業者の平取締役（小西祐一氏）',
 '151A':'庄子社長は創業期メンバー（2003年参画・2012年社長）。設立時の代表かは不明',
 '5597':'法人は父が設立し承継。ただし現在の事業は熊田社長が立ち上げた',
 '9564':'有報は石川社長を創業者と記載。実態は旧親会社の社内起業→MBOで独立',
 '366A':'（参考）社内ベンチャーの立ち上げ人。筆頭株主が事業会社なので④で不合格'}
ST={'technical':'対象外：テクニカル上場（持株会社化など。新規上場ではない）','nodata':'対象外：株探にデータなし（上場廃止・コード変更・上場直後など）','cap':'②不合格：時価総額300億円超',
    'oldlisting':'①不合格：別市場に5年より前から上場','vc2':'⑤不合格：大株主上位にVCが2社以上','topfund':'④不合格：筆頭株主がファンド・信託・持株会'}
rows=[]
for c,r in R.items():
    x=A.get(c,{})
    t=x.get('top_holder_type',''); f=x.get('is_founder','')
    if r['st']!='ok': res,why='不合格' if r['st'] not in('technical','nodata') else '対象外',ST[r['st']]
    elif c in JUDGE and c!='366A': res,why='要判断',JUDGE[c]
    elif f=='no': res,why='不合格','③不合格：現社長は創業者でない'
    elif t in OTH and t!='unclear': res,why='不合格','④不合格：筆頭株主が'+OTH[t]
    elif f=='yes' and t in OKT: res,why='合格',''
    else: res,why='要判断','調査で確定できず'
    pv=nz(r.get('prev',''))
    m=re.search(r'(\d{4})\s*年\s*(\d+)\s*月',pv)
    if pv and pv!='なし' and m:
        old=(int(m.group(1)),int(m.group(2)))<(2021,12)
        if 'PRO' in pv:
            if res in('合格','要判断'): why=(why+'／' if why else '')+'注：'+pv+' に先に上場（プロ向け市場）。一般市場への上場日で①を判定'
        elif old: res,why='不合格','①不合格：'+pv+' から上場（5年超）'
    if c in('231A','5039'): res,why='不合格','④不合格：筆頭株主が親会社・事業会社など'
    if r['date']=='2026/12/22' : res,why='対象外','対象外：2026/12/22上場予定（まだ上場前）'
    rows.append(dict(判定=res,証券コード=c,会社名=r['name'],上場日=r['date'],市場=r.get('mkt') or r.get('mkt0'),時価総額_億円=r['cap'] if r['cap'] is not None else '',
      現社長=x.get('president',''),肩書=x.get('title',''),上場後に社長交代='あり' if x.get('president_changed_since_ipo') else ('' if not x else 'なし'),
      創業者か={'yes':'はい','no':'いいえ','unclear':'不明'}.get(f,''),創業の根拠=x.get('founder_note',''),
      筆頭株主=r['top'],筆頭株主の比率_pct=r['toppct'],筆頭株主の区分=OKT.get(t) or OTH.get(t,''),筆頭株主の根拠=x.get('top_holder_note',''),
      VCの数=r.get('nvc3',''),VC名=' / '.join(r.get('vcfirms',[])),大株主の基準日=r['period'],大株主上位=r['holders'],
      調査の確度={'high':'高','medium':'中','low':'低'}.get(x.get('confidence'),''),理由・注記=why,根拠URL=x.get('source',''),設立=r.get('est','')))
order={'合格':0,'要判断':1,'不合格':2,'対象外':3}
rows.sort(key=lambda d:(order[d['判定']],d['上場日']),reverse=False)
rows.sort(key=lambda d:d['上場日'],reverse=True); rows.sort(key=lambda d:order[d['判定']])
out='/home/user/laughing-spoon/stock_screening'; os.makedirs(out,exist_ok=True)
def w(name,rs):
    with open(f'{out}/{name}','w',encoding='utf-8-sig',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rs)
w('スクリーニング結果_合格と要判断.csv',[d for d in rows if d['判定'] in('合格','要判断')])
w('スクリーニング結果_全件.csv',rows)
print(len(rows),collections.Counter(d['判定'] for d in rows))
print(collections.Counter(d['理由・注記'][:12] for d in rows if d['判定']=='不合格'))
p=[d for d in rows if d['判定']=='合格']
print(collections.Counter(d['調査の確度'] for d in p),collections.Counter(d['筆頭株主の区分'] for d in p))
for d in rows:
    if d['判定'] in('合格','要判断'): print(d['判定'],d['証券コード'],d['会社名'][:16],d['時価総額_億円'],d['現社長'],'|',d['筆頭株主'],d['筆頭株主の比率_pct'],d['筆頭株主の区分'][:6],d['調査の確度'],d['VCの数'],d['理由・注記'][:30])
