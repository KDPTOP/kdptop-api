"""Written by scripts/distribution_specs.py from the API's own schema. Do not edit by hand."""
OPERATIONS = {
    "getStats": {
        "method": "GET",
        "path": "/stats",
        "summary": "Dataset coverage and freshness, and what the book maker costs",
        "pathParams": [],
        "query": [],
        "required": [],
        "body": []
    },
    "searchCategories": {
        "method": "GET",
        "path": "/categories/search",
        "summary": "Fuzzy-search categories by English or Chinese name/path",
        "pathParams": [],
        "query": [
            "q",
            "store",
            "limit"
        ],
        "required": [
            "q"
        ],
        "body": []
    },
    "getCategory": {
        "method": "GET",
        "path": "/categories/{node_id}",
        "summary": "Category detail with latest metrics and sub-categories",
        "pathParams": [
            "node_id"
        ],
        "query": [],
        "required": [
            "node_id"
        ],
        "body": []
    },
    "getList": {
        "method": "GET",
        "path": "/lists/{node_id}/{list_type}",
        "summary": "Ranked books of a Best Sellers / New Releases / Top 100 Free list",
        "pathParams": [
            "node_id",
            "list_type"
        ],
        "query": [
            "date",
            "limit"
        ],
        "required": [
            "node_id",
            "list_type"
        ],
        "body": []
    },
    "searchBooks": {
        "method": "GET",
        "path": "/books/search",
        "summary": "Search books by ASIN, title or author",
        "pathParams": [],
        "query": [
            "q",
            "store",
            "limit"
        ],
        "required": [
            "q"
        ],
        "body": []
    },
    "getBooksBatch": {
        "method": "POST",
        "path": "/books/batch",
        "summary": "Sales estimates and list positions for up to 50 ASINs",
        "pathParams": [],
        "query": [],
        "required": [
            "items"
        ],
        "body": [
            "items"
        ]
    },
    "getBook": {
        "method": "GET",
        "path": "/books/{asin}",
        "summary": "Book detail with daily ranking history per list",
        "pathParams": [
            "asin"
        ],
        "query": [
            "days"
        ],
        "required": [
            "asin"
        ],
        "body": []
    },
    "getBookHistory": {
        "method": "GET",
        "path": "/books/{asin}/history",
        "summary": "A book's daily history of sales rank, price, review count or rating",
        "pathParams": [
            "asin"
        ],
        "query": [
            "metric",
            "days"
        ],
        "required": [
            "asin"
        ],
        "body": []
    },
    "estimateSales": {
        "method": "GET",
        "path": "/estimate/sales",
        "summary": "Estimated sales at a Best Sellers Rank",
        "pathParams": [],
        "query": [
            "bsr",
            "store",
            "price"
        ],
        "required": [
            "bsr"
        ],
        "body": []
    },
    "findOpportunities": {
        "method": "GET",
        "path": "/opportunities",
        "summary": "Rank niche categories by opportunity score",
        "pathParams": [],
        "query": [
            "store",
            "q",
            "min_depth",
            "max_depth",
            "leaf_only",
            "max_median_reviews",
            "min_median_price",
            "sort",
            "limit"
        ],
        "required": [],
        "body": []
    },
    "getBreakouts": {
        "method": "GET",
        "path": "/breakouts",
        "summary": "New releases that already reached a Best Sellers list, with each author's track record",
        "pathParams": [],
        "query": [
            "days",
            "sort",
            "limit",
            "offset",
            "store",
            "root_id",
            "direction",
            "book_type",
            "age_band",
            "occasion",
            "persona",
            "indie",
            "max_reviews",
            "min_price",
            "max_price"
        ],
        "required": [],
        "body": []
    },
    "getMovers": {
        "method": "GET",
        "path": "/movers",
        "summary": "Biggest rank gains on category lists since the previous day",
        "pathParams": [],
        "query": [
            "list_type",
            "limit",
            "offset",
            "store",
            "root_id",
            "direction",
            "book_type",
            "age_band",
            "occasion",
            "persona",
            "indie",
            "max_reviews",
            "min_price",
            "max_price"
        ],
        "required": [],
        "body": []
    },
    "getExtendedRanks": {
        "method": "GET",
        "path": "/categories/{node_id}/extended",
        "summary": "Category ranks 101-10,000 by Amazon sales rank (beyond the official Top 100)",
        "pathParams": [
            "node_id"
        ],
        "query": [
            "limit",
            "offset"
        ],
        "required": [
            "node_id"
        ],
        "body": []
    },
    "getDecisionCard": {
        "method": "GET",
        "path": "/decision-card",
        "summary": "The 30-day decision card for a category or writing direction: enter / compete / watch / avoid",
        "pathParams": [],
        "query": [
            "node_id",
            "direction",
            "store"
        ],
        "required": [],
        "body": []
    },
    "listDirections": {
        "method": "GET",
        "path": "/directions",
        "summary": "Writing directions (cozy mystery, romantasy, kids coloring...) with their category nodes",
        "pathParams": [],
        "query": [],
        "required": [],
        "body": []
    },
    "findAuthors": {
        "method": "GET",
        "path": "/authors",
        "summary": "Search and rank authors (pen names merged by Amazon Author ID)",
        "pathParams": [],
        "query": [
            "q",
            "store",
            "book_type",
            "indie",
            "min_books",
            "sort",
            "limit",
            "offset"
        ],
        "required": [],
        "body": []
    },
    "compareAuthors": {
        "method": "GET",
        "path": "/authors/compare",
        "summary": "Compare 2-5 authors side by side",
        "pathParams": [],
        "query": [
            "keys"
        ],
        "required": [
            "keys"
        ],
        "body": []
    },
    "getAuthor": {
        "method": "GET",
        "path": "/authors/{key}",
        "summary": "Author detail: metrics, top categories, tracked books with est. sales, author-store catalog",
        "pathParams": [
            "key"
        ],
        "query": [],
        "required": [
            "key"
        ],
        "body": []
    },
    "getAuthorTimeline": {
        "method": "GET",
        "path": "/authors/{key}/timeline",
        "summary": "Author timeline: every work (editions merged) by release date and when it reached Best Sellers",
        "pathParams": [
            "key"
        ],
        "query": [
            "limit"
        ],
        "required": [
            "key"
        ],
        "body": []
    },
    "getFeed": {
        "method": "GET",
        "path": "/feed",
        "summary": "New events about what you follow: authors' new books and Best Sellers entries, lists, categories",
        "pathParams": [],
        "query": [
            "group",
            "before",
            "limit"
        ],
        "required": [],
        "body": []
    },
    "setFollow": {
        "method": "POST",
        "path": "/follows",
        "summary": "Follow or unfollow an author, book, category, keyword or list (feeds /feed and site alerts)",
        "pathParams": [],
        "query": [],
        "required": [
            "kind",
            "ref"
        ],
        "body": [
            "kind",
            "ref",
            "on"
        ]
    },
    "getUsage": {
        "method": "GET",
        "path": "/usage",
        "summary": "Today's API quota: used, remaining, reset time, calls by channel and endpoint (not counted)",
        "pathParams": [],
        "query": [],
        "required": [],
        "body": []
    },
    "resolveKdpCategory": {
        "method": "GET",
        "path": "/kdp/resolve",
        "summary": "Map an Amazon link, ASIN/ISBN, node id or keywords to KDP backend categories",
        "pathParams": [],
        "query": [
            "q",
            "store"
        ],
        "required": [
            "q"
        ],
        "body": []
    },
    "recommendKdpCategories": {
        "method": "POST",
        "path": "/kdp/recommend",
        "summary": "Recommend KDP categories for a book description",
        "pathParams": [],
        "query": [],
        "required": [
            "text"
        ],
        "body": [
            "text",
            "store",
            "use_ai"
        ]
    },
    "suggestKdpKeywords": {
        "method": "POST",
        "path": "/kdp/keywords",
        "summary": "Suggest the 7 KDP backend keyword slots for a title",
        "pathParams": [],
        "query": [],
        "required": [
            "text"
        ],
        "body": [
            "text"
        ]
    },
    "getCategoryProfile": {
        "method": "GET",
        "path": "/categories/{node_id}/profile",
        "summary": "AI profile of a category: book types, ages, audiences, expertise, opportunities",
        "pathParams": [
            "node_id"
        ],
        "query": [],
        "required": [
            "node_id"
        ],
        "body": []
    },
    "findSegments": {
        "method": "GET",
        "path": "/segments",
        "summary": "Rank book type x age band opportunities across categories",
        "pathParams": [],
        "query": [
            "store",
            "book_type",
            "age_band",
            "q",
            "root_id",
            "min_score",
            "max_reviews",
            "feasible_only",
            "sort",
            "limit"
        ],
        "required": [],
        "body": []
    },
    "searchKeywords": {
        "method": "GET",
        "path": "/keywords",
        "summary": "Amazon search keywords with monthly searches, growth and competition",
        "pathParams": [],
        "query": [
            "q",
            "sort",
            "book_type",
            "limit",
            "offset"
        ],
        "required": [],
        "body": []
    },
    "getKeyword": {
        "method": "GET",
        "path": "/keywords/{kw}",
        "summary": "Keyword detail: search trend, related terms and charted books whose titles match",
        "pathParams": [
            "kw"
        ],
        "query": [],
        "required": [
            "kw"
        ],
        "body": []
    },
    "getTaxonomy": {
        "method": "GET",
        "path": "/taxonomy",
        "summary": "Book type, age band, audience, occasion and persona codes used by AI tags",
        "pathParams": [],
        "query": [],
        "required": [],
        "body": []
    },
    "analyzeProduct": {
        "method": "POST",
        "path": "/products/{asin}/analysis",
        "summary": "AI single-book analysis: positioning, why it sells, what to learn, differentiation, risks, verdict",
        "pathParams": [
            "asin"
        ],
        "query": [],
        "required": [
            "asin"
        ],
        "body": [
            "page",
            "refresh"
        ]
    }
}
