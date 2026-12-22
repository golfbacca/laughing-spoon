import re,json,csv,glob,collections,os
src='/home/user/laughing-spoon/stock_screening/スクリーニング結果_合格と要判断.csv'
base={d['証券コード']:d for d in csv.DictReader(open(src,encoding='utf-8-sig'))}
age={}
for f in glob.glob('res/age?.json'):
    for x in json.load(open(f)): age[str(x['code'])]=x
def day(c):
    out={}
    for p in range(1,8):
        try: h=open(f'raw/d/{c}_{p}.html',encoding='utf-8',errors='replace').read()
        except: continue
        for i in [m.start() for m in re.finditer('stock_kabuka',h)]:
            pass
        for tb in re.findall(r'<table class="stock_kabuka[^"]*">.*?</table>',h,flags=re.S):
            for tr in re.findall(r'<tr.*?</tr>',tb,flags=re.S):
                m=re.search(r'(\d\d)/(\d\d)/(\d\d)',tr); tds=[re.sub(r'<[^>]+>','',x).replace(',','').strip() for x in re.findall(r'<td.*?</td>',tr,flags=re.S)]
                if m and len(tds)>=4:
                    try: out[m.group(0)]=float(tds[3])
                    except: pass
    return sorted(out.items())  # old->new
def cross(px,s,l):
    n=len(px)
    if n<l+1: return None
    ma=lambda k,i: sum(px[i-k+1:i+1])/k
    diff=[(i,ma(s,i)-ma(l,i)) for i in range(l-1,n)]
    state=diff[-1][1]>0; ago=None; kind=None
    for j in range(len(diff)-1,0,-1):
        if (diff[j][1]>0)!=(diff[j-1][1]>0):
            ago=n-1-diff[j][0]; kind='GC' if diff[j][1]>0 else 'DC'; break
    i=n-1
    return dict(above=state,ago=ago,kind=kind,ms=ma(s,i),ml=ma(l,i),l_up= ma(l,i)>ma(l,i-5) if i-5>=l-1 else None)
rows=[]
for c in open('hi.txt').read().split():
    d=day(c); px=[p for _,p in d]; b=base[c]; a=age.get(c,{})
    r=dict(code=c,name=b['会社名'],ipo=b['上場日'],cap=b['時価総額_億円'],n=len(px),last=px[-1] if px else None,lastdate=d[-1][0] if d else '',age=a.get('avg_age'),emp=a.get('employees'),hold=a.get('is_holding_small'),aconf=a.get('confidence'),period=a.get('fiscal_period'),anote=a.get('note'),asrc=a.get('source'),tenure=a.get('avg_tenure_years'),sal=a.get('avg_salary_man_yen'))
    r['c2575']=cross(px,25,75); r['c525']=cross(px,5,25)
    rows.append(r)
json.dump(rows,open('trend_day.json','w'),ensure_ascii=False)
print('days',collections.Counter(r['n']//30*30 for r in rows), rows[0]['lastdate'])
v=[r for r in rows if r['c2575']]
print('25/75判定可',len(v),'不可',[ (r['code'],r['n']) for r in rows if not r['c2575']])
ab=[r for r in v if r['c2575']['above']]
print('現在25>75',len(ab))
for w in (10,20,40,60): print(f'GCが直近{w}日以内で今も上',sum(1 for r in ab if r['c2575']['kind']=='GC' and r['c2575']['ago'] is not None and r['c2575']['ago']<=w))
print('25>75かつ75日線上向き',sum(1 for r in ab if r['c2575']['l_up']), 'さらに株価>25日線',sum(1 for r in ab if r['c2575']['l_up'] and r['last']>r['c2575']['ms']))
print('--- 25>75 の銘柄')
for r in sorted(ab,key=lambda r:(r['c2575']['ago'] if r['c2575']['ago'] is not None else 999)):
    x=r['c2575']; print(r['code'],r['name'][:14],r['cap'],'GC',x['ago'],'日前','75上向き' if x['l_up'] else '75下向き','株価>25' if r['last']>x['ms'] else '株価<25','年齢',r['age'])
print('--- 年齢分布'); ages=sorted(r['age'] for r in rows if r['age'] is not None); print(len(ages),ages)
import statistics; print('中央値',statistics.median(ages))
for t in (30,33,35,37,40): print('<=',t,sum(a<=t for a in ages))
