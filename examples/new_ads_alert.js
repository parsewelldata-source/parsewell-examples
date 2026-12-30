// Daily check for new Google ads from competitors.
// Usage: APIFY_TOKEN=... node new_ads_alert.js competitor1.com competitor2.com
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const yesterday = new Date(Date.now() - 86400000).toISOString().slice(0, 10);

const run = await client.actor('parsewelldata/google-ads-transparency-scraper').call({
    queries: process.argv.slice(2),
    shownAfter: yesterday,
    shownBefore: new Date().toISOString().slice(0, 10),
    maxAdsPerQuery: 100,
    source: 'github',
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
const fresh = items.filter((a) => a.status === 'ok' && a.firstShown?.slice(0, 10) >= yesterday);
console.log(`${fresh.length} new ads since ${yesterday}`);
for (const a of fresh) console.log(`- ${a.advertiserName}: ${a.headline ?? a.format} ${a.transparencyUrl}`);
