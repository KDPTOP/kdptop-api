# n8n workflow templates

Four ready-made workflows on the KDPTop API. They use n8n's built-in **HTTP Request** node, so there is nothing
to install.

| File | What it does |
| --- | --- |
| [`01-daily-category-new-entries.json`](01-daily-category-new-entries.json) | Every morning: the books that are new on a category's Best Sellers list |
| [`02-weekly-breakout-report.json`](02-weekly-breakout-report.json) | Every Monday: new self-published releases that reached Best Sellers |
| [`03-competitor-book-tracker.json`](03-competitor-book-tracker.json) | Every day: rank, price and estimated sales of the books you watch |
| [`04-niche-check-form.json`](04-niche-check-form.json) | A form: type a niche, get the verdict and the top 10 books |

## Use one

1. Get a free API key at [kdptop.com/developer](https://kdptop.com/developer?utm_source=n8n&utm_medium=template).
2. In n8n: **Credentials > New > Header Auth**. Name `Authorization`, value `Bearer YOUR_KEY`. Call it `KDPTop API key`.
3. **Workflows > Import from file**, pick a `.json` from this folder, and choose the credential in each KDPTop node.
4. Add where the result should go (Google Sheets, Slack, Email, Telegram) after the last node.

The free plan covers 10 calls a day, enough to try every workflow; a daily tracker of one category uses one call a day.
Plans: [kdptop.com/pricing](https://kdptop.com/pricing?utm_source=n8n&utm_medium=template).
