# KDPTop API clients

Amazon KDP book market data in your own code: category Best Sellers lists, a book's rank, price and review
history, sales estimates from sales rank, niche opportunity scores, breakout new releases, authors and search
keywords. US store (Amazon.com Books and Kindle Store), updated daily.

| | Install | Docs |
| --- | --- | --- |
| JavaScript / TypeScript | `npm install kdptop` | [js/](js/) |
| Python | `pip install kdptop` | [python/](python/) |
| Command line | either package installs `kdptop` | below |
| REST | nothing to install | [kdptop.com/docs/api](https://kdptop.com/docs/api?utm_source=github&utm_medium=readme&utm_campaign=kdptop-api) |

Get a free key (10 calls a day, no card) at
[kdptop.com/developer](https://kdptop.com/developer?utm_source=github&utm_medium=readme&utm_campaign=kdptop-api)
and put it in `KDPTOP_API_KEY`.

```bash
export KDPTOP_API_KEY=kdp_your_key

# How many copies a month is rank 4,200 at $9.99?
kdptop estimate-sales --bsr 4200 --price 9.99

# Today's top 10 of a category (Books > Mystery > Cozy)
kdptop get-list --node_id 7538396011 --list_type best --limit 10

# A book's sales rank, one value a day
kdptop get-book-history --asin B0CRQHRDK1 --metric rank --days 30

# Every operation and its arguments
kdptop ops
```

```js
import { KDPTop } from 'kdptop'

const kdp = new KDPTop()
const { items } = await kdp.findOpportunities({ q: 'coloring', max_median_reviews: 300, limit: 10 })
for (const c of items) console.log(c.opportunity_score, c.path)
```

```python
from kdptop import KDPTop

kdp = KDPTop()
for book in kdp.get_breakouts(days=30, max_reviews=100, limit=20)["items"]:
    print(book["title"], book.get("est_monthly_units"))
```

## What is in the API

31 operations; the two clients have a method for each, written from the API's own schema.

| Area | Operations |
| --- | --- |
| Categories and lists | `searchCategories`, `getCategory`, `getList`, `getExtendedRanks`, `getCategoryProfile`, `getTaxonomy` |
| Should I write here | `getDecisionCard`, `listDirections`, `findOpportunities`, `findSegments` |
| Books | `searchBooks`, `getBook`, `getBookHistory`, `getBooksBatch`, `estimateSales`, `analyzeProduct` |
| What is moving | `getBreakouts`, `getMovers` |
| Authors | `findAuthors`, `getAuthor`, `getAuthorTimeline`, `compareAuthors` |
| Keywords | `searchKeywords`, `getKeyword`, `suggestKdpKeywords` |
| KDP listing | `resolveKdpCategory`, `recommendKdpCategories` |
| Your account | `getUsage`, `getStats`, `getFeed`, `setFollow` |

The machine-readable description is [openapi/kdptop-api.json](openapi/kdptop-api.json) (OpenAPI 3.1, also live at
`https://kdptop.com/api/v1/openapi.json`); [openapi/postman-collection.json](openapi/postman-collection.json) imports
into Postman.

Sales, revenue and royalty figures are estimates from Amazon sales rank, not reported earnings.

## Limits

| Plan | Calls a day | History | Price |
| --- | --- | --- | --- |
| Free | 10 | 3 days | $0 |
| Creator | 50 | 90 days | $7.99 a month |
| Pro | 3,000 | 365 days | $19 a month |
| Team | 30,000 | 730 days | $49 a month |

Each response carries `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset`; both clients keep the
last ones in `quota`. A call over the limit answers 429 with `Retry-After`.

## More

- For AI assistants: the same data as an MCP server, [KDPTOP/kdptop-mcp](https://github.com/KDPTOP/kdptop-mcp)
- Agent Skills: [KDPTOP/kdptop-skills](https://github.com/KDPTOP/kdptop-skills)
- Workflow templates for n8n: [n8n/](n8n/)
- Free widgets for your site: [kdptop.com/widgets](https://kdptop.com/widgets?utm_source=github&utm_medium=readme&utm_campaign=kdptop-api)
- Private Zapier integration (invite only, not publicly listed yet): https://zapier.com/developer/public-invite/252100/f6d13410fe0c77c14894ab615a538415/

MIT license for the code in this repository. The data is KDPTop's; see the [terms](https://kdptop.com/terms).
KDPTop is not affiliated with Amazon.
