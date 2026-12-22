// ---------- economy rules: every money lever in one place. Check changes with tools/economy-model.js ----------
const ECON = {
  // Things found lying around are pocket money. Things you grow, breed, cook and build are the real income.
  forage: p => p <= 24 ? p : Math.round(24 + (p - 24) * .3), bug: p => Math.round(8 + p * .26),
  fish: (p, loc) => Math.max(8, Math.round(p * ({ r: .42, o: .4, l: .42, m: .42, c: .42, s: .45 }[loc] || .5))),
  crop: (p, days, cost) => days < 8 ? p : Math.round(p * (cost > 1000 ? 1.15 : 1.45)), // patience and dearer seed pay better than quick greens
  sapling: (c, seasons) => Math.round(c * [0, 1.3, 1.6, 2, 2.6][seasons] / 50) * 50, // year-round trees need no work, so they cost the most
  artisan: (p, m, flat) => p * (1 + (m - 1) / (1 + p / 5000)) + flat * .4, // processing always helps, but cannot multiply a treasure forever
  craftResale: .7, // selling a crafted item never beats selling its materials
};
const TOOLCOST = [0, 1200, 3600, 9000, 21000, 46000, 90000, 150000, 260000, 480000, 1000000];
const HOUSES = [0, 9000, 28000, 80000, 220000];
const BOARDPAY = [1.5, 40, 1]; // price multiplier, flat thanks, new requests a day
// The village can only eat so much of one thing. Selling a mountain of a single item lowers its price for a few days, never below 60%.
const MARKET = { cap: 3500, floor: .6, recover: .25 };
const marketRate = (sold, kinds = 1) => { const x = Math.max(0, sold / kinds - MARKET.cap) / (MARKET.cap * 8); return Math.max(MARKET.floor, 1 / (1 + x)); };
const KO = { share: .08, safe: 300, max: 25000 }; // a knockout costs a share of the purse; a nearly empty purse is left alone
const cityCost = i => { const c = 3500 * Math.pow(1.052, i); return c < 10000 ? Math.round(c / 50) * 50 : Math.round(c / 500) * 500; };
const cityRent = y => Math.round(y * 26 + Math.pow(y, 1.8) * 2.6), cityUpkeep = y => y < 11 ? 0 : Math.round(Math.pow(y - 10, 1.8) * .9); // more city earns more, and costs more to run
