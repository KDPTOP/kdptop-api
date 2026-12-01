import assert from 'node:assert/strict'
import { test } from 'node:test'
import { KDPTop, KDPTopError, OPERATIONS } from '../index.js'

const fake = (answer) => {
  const calls = []
  const f = async (url, init) => {
    calls.push({ url: String(url), init })
    const a = typeof answer === 'function' ? answer(url, init) : answer
    return new Response(JSON.stringify(a.body), { status: a.status || 200, headers: a.headers || {} })
  }
  return { f, calls }
}

test('a call puts path, query and key where the API reads them', async () => {
  const { f, calls } = fake({ body: { items: [] }, headers: { 'X-RateLimit-Limit': '3000', 'X-RateLimit-Remaining': '2999', 'X-RateLimit-Reset': '1796083200' } })
  const kdp = new KDPTop({ apiKey: 'kdp_test', fetch: f })
  await kdp.getList({ node_id: 7538396011, list_type: 'best', limit: 5 })
  assert.equal(calls[0].url, 'https://kdptop.com/api/v1/lists/7538396011/best?limit=5')
  assert.equal(calls[0].init.method, 'GET')
  assert.equal(calls[0].init.headers.Authorization, 'Bearer kdp_test')
  assert.deepEqual(kdp.quota, { limit: 3000, remaining: 2999, reset: 1796083200 })
  await kdp.getBooksBatch({ items: [{ asin: 'B0CRQHRDK1' }] })
  assert.equal(calls[1].init.method, 'POST')
  assert.deepEqual(JSON.parse(calls[1].init.body), { items: [{ asin: 'B0CRQHRDK1' }] })
  await kdp.getKeyword({ kw: 'cozy mystery' })
  assert.ok(calls[2].url.endsWith('/keywords/cozy%20mystery'))
})

test('an error carries the status, the code and the message the API gave', async () => {
  const { f } = fake({ status: 429, body: { detail: { code: 'rate_limited', message: 'Daily limit reached' } }, headers: { 'Retry-After': '3600' } })
  const kdp = new KDPTop({ apiKey: 'kdp_test', fetch: f })
  await assert.rejects(kdp.getStats(), (e) => e instanceof KDPTopError && e.status === 429 && e.code === 'rate_limited' && e.message === 'Daily limit reached' && e.retryAfter === 3600)
  const bad = fake({ status: 422, body: { detail: [{ loc: ['query', 'bsr'], msg: 'Input should be greater than or equal to 1' }] } })
  await assert.rejects(new KDPTop({ apiKey: 'k', fetch: bad.f }).estimateSales({ bsr: 0 }), /query\.bsr: Input should be/)
})

test('what is missing is said before a call is made', async () => {
  const { f, calls } = fake({ body: {} })
  await assert.rejects(new KDPTop({ apiKey: '', fetch: f }).getStats(), /No API key/)
  await assert.rejects(new KDPTop({ apiKey: 'k', fetch: f }).getBook({}), /getBook needs asin/)
  await assert.rejects(new KDPTop({ apiKey: 'k', fetch: f }).call('nope'), /Unknown operation/)
  assert.equal(calls.length, 0)
})

test('every operation of the API is a method', () => {
  assert.ok(Object.keys(OPERATIONS).length >= 31)
  for (const name of Object.keys(OPERATIONS)) assert.equal(typeof KDPTop.prototype[name], 'function', name)
})
