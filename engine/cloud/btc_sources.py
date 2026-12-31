import json, urllib.request, time, datetime as dt
from zoneinfo import ZoneInfo
L=[]; say=lambda *a:(print(*a),L.append(" ".join(map(str,a))))
def get(u):
    t=time.time()
    try: r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"prop-lab"}),timeout=15).read(); say("OK",round(time.time()-t,2),len(r),u); return json.loads(r)
    except Exception as e: say("NO",u,repr(e)[:100])
n=dt.datetime.now(ZoneInfo("America/New_York")); P="https://gamma-api.polymarket.com/events?slug="; ts=int(time.time())
S=[]
for i in (1,2,5): q=n.replace(minute=0)+dt.timedelta(hours=i); S.append(f"bitcoin-above-on-{q:%B}".lower()+f"-{q.day}-{q.year}-{q.strftime('%I').lstrip('0')}{q.strftime('%p').lower()}-et")
S+=[f"bitcoin-above-on-{n:%B}".lower()+f"-{n.day}-{n.year}",f"btc-updown-15m-{ts-ts%900}",f"btc-updown-5m-{ts-ts%300}",f"btc-updown-4h-{ts-ts%14400}",f"btc-updown-4h-{ts-ts%14400+3600}",f"bitcoin-up-or-down-{n:%B}".lower()+f"-{n.day}-{n.year}-{n.strftime('%I').lstrip('0')}{n.strftime('%p').lower()}-et"]
for z in S:
    x=get(P+z)
    for e in x or []: say("  ",e["slug"],e.get("endDate"),len(e["markets"]),[(m.get("groupItemTitle"),m.get("question","")[:44],m.get("bestBid"),m.get("bestAsk"),m.get("outcomePrices")) for m in e["markets"]][3:7]); say("   ",str(e["markets"][0].get("description"))[:420].replace("\n"," "))
x=get("https://www.deribit.com/api/v2/public/get_book_summary_by_currency?currency=BTC&kind=option"); r=x["result"]; ex={}
for q in r:
    k=q["instrument_name"].split("-"); 
    if q.get("mark_iv") and abs(float(k[2])/q["underlying_price"]-1)<.01: ex.setdefault(k[1],[]).append((k[2],k[3],q["mark_iv"]))
say({k:v[:4] for k,v in ex.items()})
open("data/predictions/sources.txt","w").write("\n".join(L))
