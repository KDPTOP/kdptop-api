// KDPTop API client. No dependencies: Node 18+, Deno, Bun and browsers (anything with fetch).
//   import { KDPTop } from 'kdptop'
//   const kdp = new KDPTop({ apiKey: 'kdp_...' })      // or set KDPTOP_API_KEY
//   const est = await kdp.estimateSales({ bsr: 4200, price: 9.99 })
import { OPERATIONS } from './operations.js'

export { OPERATIONS }
export const VERSION = '1.0.0'
const BASE = 'https://kdptop.com/api/v1'

export class KDPTopError extends Error {
  constructor(status, code, message, body, retryAfter = null) {
    super(message)
    this.name = 'KDPTopError'
    this.status = status
    this.code = code
    this.body = body
    this.retryAfter = retryAfter
  }
}

const env = (name) => (typeof process !== 'undefined' && process.env ? process.env[name] : undefined)
const int = (v) => (v == null || v === '' || Number.isNaN(Number(v)) ? null : Number(v))

export class KDPTop {
  constructor({ apiKey = env('KDPTOP_API_KEY'), baseUrl = env('KDPTOP_BASE_URL') || BASE, timeout = 30000, fetch: f = globalThis.fetch } = {}) {
    if (!f) throw new Error('kdptop needs fetch: use Node 18 or later, or pass { fetch }')
    this.apiKey = apiKey
    this.baseUrl = String(baseUrl).replace(/\/+$/, '')
    this.timeout = timeout
    this.fetch = f
    this.quota = { limit: null, remaining: null, reset: null }
  }

  async call(operation, params = {}) {
    const op = OPERATIONS[operation]
    if (!op) throw new Error(`Unknown operation "${operation}". One of: ${Object.keys(OPERATIONS).join(', ')}`)
    if (!this.apiKey) throw new Error('No API key. Pass { apiKey } or set KDPTOP_API_KEY (free key: https://kdptop.com/developer)')
    const missing = op.required.filter((k) => params[k] == null)
    if (missing.length) throw new Error(`${operation} needs ${missing.join(', ')}`)
    let path = op.path
    for (const k of op.pathParams) path = path.replace(`{${k}}`, encodeURIComponent(String(params[k])))
    const url = new URL(this.baseUrl + path)
    for (const k of op.query) {
      const v = params[k]
      if (v != null) url.searchParams.set(k, Array.isArray(v) ? v.join(',') : String(v))
    }
    const init = {
      method: op.method,
      headers: { Authorization: `Bearer ${this.apiKey}`, Accept: 'application/json', 'X-KDPTop-Client': `js/${VERSION}` },
    }
    if (op.body.length) {
      init.headers['Content-Type'] = 'application/json'
      init.body = JSON.stringify(Object.fromEntries(op.body.filter((k) => params[k] !== undefined).map((k) => [k, params[k]])))
    }
    if (typeof AbortSignal !== 'undefined' && AbortSignal.timeout) init.signal = AbortSignal.timeout(this.timeout)
    const res = await this.fetch(url, init)
    const h = res.headers
    if (h.get('x-ratelimit-limit') != null) {
      this.quota = { limit: int(h.get('x-ratelimit-limit')), remaining: int(h.get('x-ratelimit-remaining')), reset: int(h.get('x-ratelimit-reset')) }
    }
    const text = await res.text()
    let body = text
    try {
      body = text ? JSON.parse(text) : null
    } catch { /* not JSON: an error page from a proxy */ }
    if (!res.ok) {
      const d = body && typeof body === 'object' ? body.detail : null
      const message = typeof d === 'string' ? d : d?.message || (Array.isArray(d) ? d.map((x) => `${(x.loc || []).join('.')}: ${x.msg}`).join('; ') : `HTTP ${res.status}`)
      throw new KDPTopError(res.status, (d && typeof d === 'object' && !Array.isArray(d) && d.code) || null, message, body, int(h.get('retry-after')))
    }
    return body
  }
}

for (const name of Object.keys(OPERATIONS)) {
  KDPTop.prototype[name] = function (params) {
    return this.call(name, params)
  }
}

export default KDPTop
