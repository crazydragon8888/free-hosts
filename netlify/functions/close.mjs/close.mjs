// Scheduled function: daily close snapshot (public data only)
export default async () => {
  const last = async (t) => {
    const j = await (await fetch(`https://query1.finance.yahoo.com/v8/finance/chart/${t}?range=5d&interval=1d`,{headers:{"User-Agent":"Mozilla/5.0"}})).json();
    const c = j.chart.result[0].indicators.quote[0].close.filter(Boolean);
    return c[c.length-1];
  };
  const out = {};
  for (const t of ["QQQ","SPY","NVDA","GOOGL"]) out[t] = await last(t);
  console.log(JSON.stringify({task:"close",ts:new Date().toISOString(),out}));
  return new Response("ok");
};
export const config = { schedule: "37 22 * * 1-5" };
