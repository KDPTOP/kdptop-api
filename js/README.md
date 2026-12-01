# kdptop

Amazon KDP book market data for JavaScript and TypeScript: category Best Sellers lists, a book's rank, price and
review history, sales estimates from sales rank, niche opportunity scores, breakout new releases, authors and search
keywords. No dependencies; Node 18+, Deno, Bun and browsers.

```bash
npm install kdptop
```

Get a free key (10 calls a day) at [kdptop.com/developer](https://kdptop.com/developer?utm_source=npm&utm_medium=readme).

```js
import { KDPTop, KDPTopError } from 'kdptop'

const kdp = new KDPTop({ apiKey: process.env.KDPTOP_API_KEY })

// Rank 4,200 at $9.99: copies a day and a month, with the range
const est = await kdp.estimateSales({ bsr: 4200, price: 9.99 })
console.log(est.daily_units, est.monthly_units, est.monthly_units_lo, est.monthly_units_hi)

// Today's Best Sellers of a category
const list = await kdp.getList({ node_id: 7538396011, list_type: 'best', limit: 10 })
for (const b of list.items) console.log(b.rank, b.title, b.est_monthly_units)

// A book's sales rank, one value a day
const hist = await kdp.getBookHistory({ asin: 'B0CRQHRDK1', metric: 'rank', days: 30 })

// Any operation by its id
const cats = await kdp.call('searchCategories', { q: 'cozy mystery' })

try {
  await kdp.getStats()
} catch (e) {
  if (e instanceof KDPTopError && e.status === 429) console.log('wait', e.retryAfter, 'seconds')
}
console.log(kdp.quota) // { limit, remaining, reset } as of the last call
```

Every operation of the API is a method with typed arguments (see `index.d.ts`); the full reference is at
[kdptop.com/docs/api](https://kdptop.com/docs/api?utm_source=npm&utm_medium=readme).

## Command line

```bash
npx kdptop ops                                   # the operations and their arguments
npx kdptop estimate-sales --bsr 4200 --price 9.99
npx kdptop search-categories --q "coloring books"
npx kdptop get-books-batch --asins B0CRQHRDK1,B0H6R3KYY7
```

The key is read from `KDPTOP_API_KEY`. Output is JSON (`--compact` for one line), so it pipes into `jq`.

Sales figures are estimates from Amazon sales rank, not reported earnings. MIT license.
KDPTop is not affiliated with Amazon.
