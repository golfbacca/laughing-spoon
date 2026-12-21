import re,html,csv,sys,os,json
def parse(code):
    p=f'raw/h/{code}.html'
    if not os.path.exists(p): return None
    h=open(p,encoding='utf-8',errors='replace').read()
    d={'code':code}
    m=re.search(r'<title>(.*?)【',h); d['name']=m.group(1).strip() if m else ''
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S)
    m=re.search(r'時価総額</th>\s*<td[^>]*>(.*?)</td>',t,flags=re.S)
    cap=None
    if m:
        s=re.sub(r'<[^>]+>','',m.group(1)).replace(',','').replace(' ','')
        mm=re.match(r'(?:(\d+)兆)?(\d+(?:\.\d+)?)?億',s)
        if mm: cap=float(mm.group(1) or 0)*10000+float(mm.group(2) or 0)
        d['cap_raw']=s
    d['cap']=cap
    m=re.search(r'<span class="market">(.*?)</span>',t); d['market']=m.group(1) if m else ''
    # period tabs & holders table
    i=t.find('<table class="stock_holder_1">')
    hs=[]
    if i>0:
        tb=t[i:t.find('</table>',i)]
        for tr in re.findall(r'<tr.*?</tr>',tb,flags=re.S):
            name=re.search(r'<th[^>]*>(.*?)</th>',tr,flags=re.S)
            tds=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'<td.*?</td>',tr,flags=re.S)]
            if name and tds:
                n=html.unescape(re.sub(r'<[^>]+>','',name.group(1))).strip()
                nums=[x for x in tds if re.match(r'^[\d.,]+$',x)]
                pct=nums[0] if nums else ''
                hs.append((n,pct))
    d['holders']=hs
    m=re.search(r'(\d{4})年(\d\d)月(\d\d)日現在',h); d['period']='/'.join(m.groups()) if m else ''
    return d
if __name__=='__main__':
    for c in sys.argv[1:]: print(json.dumps(parse(c),ensure_ascii=False))
