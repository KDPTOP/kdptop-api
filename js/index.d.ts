// Written by scripts/distribution_specs.py from the API's own schema. Do not edit by hand.

export interface KDPTopOptions {
  /** A key from https://kdptop.com/developer. Default: the KDPTOP_API_KEY environment variable. */
  apiKey?: string
  /** Default https://kdptop.com/api/v1 */
  baseUrl?: string
  /** Milliseconds before a call is given up. Default 30000. */
  timeout?: number
  fetch?: typeof fetch
}

export interface Quota { limit: number | null; remaining: number | null; reset: number | null }

export declare class KDPTopError extends Error {
  status: number
  code: string | null
  body: unknown
  retryAfter: number | null
}

export declare const OPERATIONS: Record<string, { method: string; path: string; summary: string; pathParams: string[]; query: string[]; required: string[]; body: string[] }>

export declare class KDPTop {
  constructor(options?: KDPTopOptions)
  /** The daily allowance as of the last call (the X-RateLimit headers). */
  quota: Quota
  /** Any operation by its id, for example call('getBook', { asin: 'B0CRQHRDK1' }). */
  call<T = any>(operation: string, params?: Record<string, unknown>): Promise<T>
  /** Dataset coverage and freshness, and what the book maker costs (GET /stats) */
  getStats<T = any>(): Promise<T>
  /** Fuzzy-search categories by English or Chinese name/path (GET /categories/search) */
  searchCategories<T = any>(params: { q: string; store?: "books" | "kindle"; limit?: number }): Promise<T>
  /** Category detail with latest metrics and sub-categories (GET /categories/{node_id}) */
  getCategory<T = any>(params: { node_id: number }): Promise<T>
  /** Ranked books of a Best Sellers / New Releases / Top 100 Free list (GET /lists/{node_id}/{list_type}) */
  getList<T = any>(params: { node_id: number; list_type: "best" | "new" | "free"; date?: string; limit?: number }): Promise<T>
  /** Search books by ASIN, title or author (GET /books/search) */
  searchBooks<T = any>(params: { q: string; store?: "books" | "kindle"; limit?: number }): Promise<T>
  /** Sales estimates and list positions for up to 50 ASINs (POST /books/batch) */
  getBooksBatch<T = any>(params: { items: unknown[] }): Promise<T>
  /** Book detail with daily ranking history per list (GET /books/{asin}) */
  getBook<T = any>(params: { asin: string; days?: number }): Promise<T>
  /** A book's daily history of sales rank, price, review count or rating (GET /books/{asin}/history) */
  getBookHistory<T = any>(params: { asin: string; metric?: "rank" | "price" | "reviews" | "rating"; days?: number }): Promise<T>
  /** Estimated sales at a Best Sellers Rank (GET /estimate/sales) */
  estimateSales<T = any>(params: { bsr: number; store?: "books" | "kindle"; price?: number }): Promise<T>
  /** Rank niche categories by opportunity score (GET /opportunities) */
  findOpportunities<T = any>(params?: { store?: "books" | "kindle"; q?: string; min_depth?: number; max_depth?: number; leaf_only?: boolean; max_median_reviews?: number; min_median_price?: number; sort?: "score" | "reviews" | "price" | "turnover" | "new_ratio"; limit?: number }): Promise<T>
  /** New releases that already reached a Best Sellers list, with each author's track record (GET /breakouts) */
  getBreakouts<T = any>(params?: { days?: number; sort?: "best_rank" | "first_best_at" | "first_new_release_at" | "sales" | "review_count"; limit?: number; offset?: number; store?: "books" | "kindle"; root_id?: number; direction?: string; book_type?: string; age_band?: string; occasion?: string; persona?: string; indie?: boolean; max_reviews?: number; min_price?: number; max_price?: number }): Promise<T>
  /** Biggest rank gains on category lists since the previous day (GET /movers) */
  getMovers<T = any>(params?: { list_type?: "best" | "new" | "free"; limit?: number; offset?: number; store?: "books" | "kindle"; root_id?: number; direction?: string; book_type?: string; age_band?: string; occasion?: string; persona?: string; indie?: boolean; max_reviews?: number; min_price?: number; max_price?: number }): Promise<T>
  /** Category ranks 101-10,000 by Amazon sales rank (beyond the official Top 100) (GET /categories/{node_id}/extended) */
  getExtendedRanks<T = any>(params: { node_id: number; limit?: number; offset?: number }): Promise<T>
  /** The 30-day decision card for a category or writing direction: enter / compete / watch / avoid (GET /decision-card) */
  getDecisionCard<T = any>(params?: { node_id?: number; direction?: string; store?: "books" | "kindle" }): Promise<T>
  /** Writing directions (cozy mystery, romantasy, kids coloring...) with their category nodes (GET /directions) */
  listDirections<T = any>(): Promise<T>
  /** Search and rank authors (pen names merged by Amazon Author ID) (GET /authors) */
  findAuthors<T = any>(params?: { q?: string; store?: "books" | "kindle"; book_type?: string; indie?: boolean; min_books?: number; sort?: string; limit?: number; offset?: number }): Promise<T>
  /** Compare 2-5 authors side by side (GET /authors/compare) */
  compareAuthors<T = any>(params: { keys: string }): Promise<T>
  /** Author detail: metrics, top categories, tracked books with est. sales, author-store catalog (GET /authors/{key}) */
  getAuthor<T = any>(params: { key: string }): Promise<T>
  /** Author timeline: every work (editions merged) by release date and when it reached Best Sellers (GET /authors/{key}/timeline) */
  getAuthorTimeline<T = any>(params: { key: string; limit?: number }): Promise<T>
  /** New events about what you follow: authors' new books and Best Sellers entries, lists, categories (GET /feed) */
  getFeed<T = any>(params?: { group?: "author" | "line" | "list" | "market"; before?: string; limit?: number }): Promise<T>
  /** Follow or unfollow an author, book, category, keyword or list (feeds /feed and site alerts) (POST /follows) */
  setFollow<T = any>(params: { kind: "author" | "product" | "category" | "keyword" | "list"; ref: string; on?: boolean }): Promise<T>
  /** Today's API quota: used, remaining, reset time, calls by channel and endpoint (not counted) (GET /usage) */
  getUsage<T = any>(): Promise<T>
  /** Map an Amazon link, ASIN/ISBN, node id or keywords to KDP backend categories (GET /kdp/resolve) */
  resolveKdpCategory<T = any>(params: { q: string; store?: "books" | "kindle" }): Promise<T>
  /** Recommend KDP categories for a book description (POST /kdp/recommend) */
  recommendKdpCategories<T = any>(params: { text: string; store?: "books" | "kindle"; use_ai?: boolean }): Promise<T>
  /** Suggest the 7 KDP backend keyword slots for a title (POST /kdp/keywords) */
  suggestKdpKeywords<T = any>(params: { text: string }): Promise<T>
  /** AI profile of a category: book types, ages, audiences, expertise, opportunities (GET /categories/{node_id}/profile) */
  getCategoryProfile<T = any>(params: { node_id: number }): Promise<T>
  /** Rank book type x age band opportunities across categories (GET /segments) */
  findSegments<T = any>(params?: { store?: "books" | "kindle"; book_type?: string; age_band?: string; q?: string; root_id?: number; min_score?: number; max_reviews?: number; feasible_only?: boolean; sort?: "score" | "momentum" | "demand" | "reviews" | "newcomers" | "searches"; limit?: number }): Promise<T>
  /** Amazon search keywords with monthly searches, growth and competition (GET /keywords) */
  searchKeywords<T = any>(params?: { q?: string; sort?: "searches" | "growth" | "score" | "title_hits"; book_type?: string; limit?: number; offset?: number }): Promise<T>
  /** Keyword detail: search trend, related terms and charted books whose titles match (GET /keywords/{kw}) */
  getKeyword<T = any>(params: { kw: string }): Promise<T>
  /** Book type, age band, audience, occasion and persona codes used by AI tags (GET /taxonomy) */
  getTaxonomy<T = any>(): Promise<T>
  /** AI single-book analysis: positioning, why it sells, what to learn, differentiation, risks, verdict (POST /products/{asin}/analysis) */
  analyzeProduct<T = any>(params: { asin: string; page?: Record<string, unknown>; refresh?: boolean }): Promise<T>
}

export default KDPTop
