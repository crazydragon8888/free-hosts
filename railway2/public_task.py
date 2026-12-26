#!/usr/bin/env python3
"""Public-data only. No keys, no framework, no positions. Usage: public_task.py health|vix|crypto|gpu|treasury|close"""
import json, sys, urllib.request, datetime
UA={"User-Agent":"Mozilla/5.0"}
def get(url,body=True):
    with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=20) as r:
        return r.status, (r.read() if body else b"")
def jget(url): return json.loads(get(url)[1])
def health():
    out={}
    for n,u in [("healthz","https://ai-ai.us.ci/healthz"),("gslw","https://ai-ai.us.ci/1"),("chan","https://ai-ai.us.ci/cl")]:
        for _ in range(2):
            try: out[n]=get(u,body=False)[0]; break
            except Exception as e: out[n]=str(e)[:80]
    return out
def yahoo(t):
    j=jget(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=5d&interval=1d")
    c=[x for x in j["chart"]["result"][0]["indicators"]["quote"][0]["close"] if x]
    return round(c[-1],2)
def vix():
    a,b=yahoo("%5EVIX"),yahoo("%5EVIX3M")
    return {"vix":a,"vix3m":b,"ratio":round(a/b,3),"inverted":a/b>1}
def crypto():
    out={}
    for s in ["BTC-USDT","ETH-USDT"]:
        j=jget(f"https://www.okx.com/api/v5/market/candles?instId={s}&bar=1H&limit=72")
        rows=list(reversed(j["data"]))
        out[s]={"last":float(rows[-1][4]),"chg72h_pct":round((float(rows[-1][4])/float(rows[0][1])-1)*100,2)}
    return out
def gpu():
    j=jget("https://computescreener.com/data/index.json")
    return {"updated":j.get("updated"),"keys":list(j)[:8]}
def treasury():
    j=jget("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/avg_interest_rates?sort=-record_date&page[size]=3")
    return {"rows":j.get("data",[])[:3]}
def close():
    return {t:yahoo(t) for t in ["QQQ","SPY","NVDA","GOOGL"]}
TASKS={"health":health,"vix":vix,"crypto":crypto,"gpu":gpu,"treasury":treasury,"close":close}
if __name__=="__main__":
    name=sys.argv[1] if len(sys.argv)>1 else "health"
    print(json.dumps({"task":name,"ts_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"result":TASKS[name]()},ensure_ascii=False))
