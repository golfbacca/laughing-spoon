import re,html,csv,sys
rows=[]
for f in ['index','a01','a02','a03','a04']:
    h=open(f'raw/jpx_{f}.html',encoding='utf-8').read()
    for tb in re.findall(r'<tbody.*?</tbody>',h,flags=re.S):
        trs=re.findall(r'<tr.*?</tr>',tb,flags=re.S)
        for a,b in zip(trs[0::2],trs[1::2]):
            tds=[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip() for x in re.findall(r'<td.*?</td>',a,flags=re.S)]
            tdb=[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip() for x in re.findall(r'<td.*?</td>',b,flags=re.S)]
            if len(tds)<3: continue
            m=re.match(r'(\d{4}/\d\d/\d\d)',tds[0])
            if not m: print('skip',tds[:3],file=sys.stderr); continue
            rows.append([m.group(1),tds[2].split()[0],tds[1],tdb[0],f])
print(len(rows))
from collections import Counter
print(Counter(r[0][:4] for r in rows)); print(Counter(r[3] for r in rows))
csv.writer(open('jpx_ipo.csv','w',encoding='utf-8',newline='')).writerows(rows)
for r in rows[:3]+rows[-3:]: print(r)
