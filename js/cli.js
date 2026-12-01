#!/usr/bin/env node
// kdptop <operation> [--name value ...]     e.g.  kdptop estimate-sales --bsr 4200 --price 9.99
// kdptop ops                                 the operations and their arguments
import { KDPTop, KDPTopError, OPERATIONS, VERSION } from './index.js'

const kebab = (s) => s.replace(/[A-Z]/g, (c) => `-${c.toLowerCase()}`)
const byName = Object.fromEntries(Object.keys(OPERATIONS).flatMap((id) => [[id, id], [kebab(id), id], [id.toLowerCase(), id]]))

function help() {
  const rows = Object.entries(OPERATIONS).map(([id, op]) => {
    const args = [...op.pathParams, ...op.query, ...op.body].map((k) => (op.required.includes(k) ? `--${k}` : `[--${k}]`)).join(' ')
    return `  ${kebab(id).padEnd(26)} ${op.summary}\n  ${''.padEnd(26)} ${args}`
  })
  return `kdptop ${VERSION}: Amazon KDP market data (https://kdptop.com/docs/api)\n\nUsage: kdptop <operation> [--name value ...] [--compact]\n`
    + `The key is read from KDPTOP_API_KEY (free key: https://kdptop.com/developer).\n\n${rows.join('\n')}\n`
}

function value(raw) {
  if (raw === 'true') return true
  if (raw === 'false') return false
  if (/^[[{]/.test(raw)) {
    try {
      return JSON.parse(raw)
    } catch { /* a plain string that starts with a bracket */ }
  }
  return /^-?\d+(\.\d+)?$/.test(raw) && raw.length < 16 ? Number(raw) : raw
}

async function main(argv) {
  const [name, ...rest] = argv
  if (!name || name === 'ops' || name === 'help' || name === '--help' || name === '-h') return console.log(help())
  if (name === '--version' || name === '-v') return console.log(VERSION)
  const id = byName[name]
  if (!id) {
    console.error(`Unknown operation "${name}". Run "kdptop ops" for the list.`)
    process.exitCode = 2
    return
  }
  const op = OPERATIONS[id]
  const params = {}
  let compact = false
  for (let i = 0; i < rest.length; i++) {
    const a = rest[i]
    if (a === '--compact') {
      compact = true
      continue
    }
    if (!a.startsWith('--')) {
      console.error(`Expected --name value, got "${a}"`)
      process.exitCode = 2
      return
    }
    const [k, inline] = a.slice(2).split(/=(.*)/s)
    const key = k.replace(/-/g, '_')
    const raw = inline !== undefined ? inline : rest[++i]
    if (raw === undefined) {
      console.error(`--${k} needs a value`)
      process.exitCode = 2
      return
    }
    // An ASIN, a category id or an author key stays text even when it is all digits.
    params[key] = op.pathParams.includes(key) || key === 'q' || key === 'keys' || key === 'text' ? raw : value(raw)
  }
  // Books for getBooksBatch can be given as --asins B0...,B0...
  if (id === 'getBooksBatch' && params.asins && !params.items) {
    params.items = String(params.asins).split(',').map((asin) => ({ asin: asin.trim() }))
  }
  try {
    const out = await new KDPTop().call(id, params)
    console.log(JSON.stringify(out, null, compact ? 0 : 2))
  } catch (e) {
    console.error(e instanceof KDPTopError ? `KDPTop ${e.status}${e.code ? ` ${e.code}` : ''}: ${e.message}` : String(e.message || e))
    process.exitCode = 1
  }
}

main(process.argv.slice(2))
