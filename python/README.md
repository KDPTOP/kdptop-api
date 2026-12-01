# kdptop

Amazon KDP book market data for Python: category Best Sellers lists, a book's rank, price and review history,
sales estimates from sales rank, niche opportunity scores, breakout new releases, authors and search keywords.
No dependencies; Python 3.9+.

```bash
pip install kdptop
```

Get a free key (10 calls a day) at [kdptop.com/developer](https://kdptop.com/developer?utm_source=pypi&utm_medium=readme).

```python
from kdptop import KDPTop, KDPTopError

kdp = KDPTop(api_key="kdp_...")  # or set KDPTOP_API_KEY

# Rank 4,200 at $9.99: copies a day and a month, with the range
est = kdp.estimate_sales(bsr=4200, price=9.99)
print(est["daily_units"], est["monthly_units"], est["monthly_units_lo"], est["monthly_units_hi"])

# Today's Best Sellers of a category
for b in kdp.get_list(node_id=7538396011, list_type="best", limit=10)["items"]:
    print(b["rank"], b["title"], b.get("est_monthly_units"))

# A book's sales rank, one value a day, straight into pandas
import pandas as pd
hist = kdp.get_book_history(asin="B0CRQHRDK1", metric="rank", days=30)
df = pd.DataFrame(hist["points"])

# Any operation by the id the API gives it
cats = kdp.call("searchCategories", q="cozy mystery")

try:
    kdp.get_stats()
except KDPTopError as e:
    if e.status == 429:
        print("wait", e.retry_after, "seconds")
print(kdp.quota)  # {"limit", "remaining", "reset"} as of the last call
```

Every operation of the API is a method, in snake_case; the full reference is at
[kdptop.com/docs/api](https://kdptop.com/docs/api?utm_source=pypi&utm_medium=readme).

## Command line

```bash
kdptop ops                                   # the operations and their arguments
kdptop estimate-sales --bsr 4200 --price 9.99
kdptop search-categories --q "coloring books"
kdptop get-books-batch --asins B0CRQHRDK1,B0H6R3KYY7
```

The key is read from `KDPTOP_API_KEY`. Output is JSON (`--compact` for one line), so it pipes into `jq`.

Sales figures are estimates from Amazon sales rank, not reported earnings. MIT license.
KDPTop is not affiliated with Amazon.
