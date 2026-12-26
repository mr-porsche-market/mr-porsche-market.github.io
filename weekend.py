import re, json, time, urllib.request, pathlib, datetime, math
url='https://www.ig.com/en/indices/markets-indices/weekend-us-tech-100-e1'
with urllib.request.urlopen(url,timeout=25) as response:
    html=response.read().decode()
ticket=html.split('class="price-ticket__data"',1)[1][:6600]
assert 'IX.D.SUNNAS.BMU.IP' in ticket[:130]
row={k:float(re.search(r'data-field="'+k+r'">\s*([-+.0-9]+)',ticket)[1]) for k in 'BID OFR HIG LOW CPC CPT'.split()}
assert all(map(math.isfinite,row.values())) and 0<row['BID']<=row['OFR'] and 0<row['LOW']<=row['HIG']
long=re.search(r'--long-percent:\s*(\d+)%',ticket)
row.update(t=int(time.time()*1000),long=int(long[1]) if long else None)
file=pathlib.Path('weekend.json')
history=json.loads(file.read_text()) if file.exists() else []
def week(t):
    return datetime.datetime.fromtimestamp(t/1000,datetime.timezone.utc).isocalendar()[:2]
history=[r for r in history if week(r['t'])==week(row['t']) and r['t']<row['t']]
file.write_text(json.dumps(history+[row],separators=(',',':')))
print(row)
