// Vercel Hobby cron: once/day treasury snapshot (public data only)
export default async function handler(req, res) {
  const j = await (await fetch("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/avg_interest_rates?sort=-record_date&page[size]=3")).json();
  res.status(200).json({task:"treasury",ts:new Date().toISOString(),rows:j.data});
}
