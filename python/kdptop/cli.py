"""kdptop <operation> [--name value ...]     e.g.  kdptop estimate-sales --bsr 4200 --price 9.99
kdptop ops                                 the operations and their arguments"""
import json
import re
import sys

from .client import KDPTop, KDPTopError, VERSION, _SNAKE
from ._operations import OPERATIONS

_TEXT = {"q", "keys", "text"}


def _help() -> str:
    rows = []
    for snake, name in _SNAKE.items():
        op = OPERATIONS[name]
        args = " ".join(f"--{k}" if k in op["required"] else f"[--{k}]" for k in [*op["pathParams"], *op["query"], *op["body"]])
        rows.append(f"  {snake.replace('_', '-'):26} {op['summary']}\n  {'':26} {args}")
    return (f"kdptop {VERSION}: Amazon KDP market data (https://kdptop.com/docs/api)\n\n"
            "Usage: kdptop <operation> [--name value ...] [--compact]\n"
            "The key is read from KDPTOP_API_KEY (free key: https://kdptop.com/developer).\n\n" + "\n".join(rows) + "\n")


def _value(raw: str):
    if raw in ("true", "false"):
        return raw == "true"
    if raw[:1] in "[{":
        try:
            return json.loads(raw)
        except ValueError:
            pass
    if re.fullmatch(r"-?\d+", raw) and len(raw) < 16:
        return int(raw)
    if re.fullmatch(r"-?\d+\.\d+", raw):
        return float(raw)
    return raw


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("ops", "help", "--help", "-h"):
        print(_help())
        return 0
    if argv[0] in ("--version", "-v"):
        print(VERSION)
        return 0
    name = _SNAKE.get(argv[0].replace("-", "_")) or (argv[0] if argv[0] in OPERATIONS else None)
    if name is None:
        print(f'Unknown operation "{argv[0]}". Run "kdptop ops" for the list.', file=sys.stderr)
        return 2
    op, params, compact, rest = OPERATIONS[name], {}, False, argv[1:]
    i = 0
    while i < len(rest):
        a = rest[i]
        i += 1
        if a == "--compact":
            compact = True
            continue
        if not a.startswith("--"):
            print(f'Expected --name value, got "{a}"', file=sys.stderr)
            return 2
        key, eq, raw = a[2:].partition("=")
        if not eq:
            if i >= len(rest):
                print(f"--{key} needs a value", file=sys.stderr)
                return 2
            raw = rest[i]
            i += 1
        key = key.replace("-", "_")
        # An ASIN, a category id or an author key stays text even when it is all digits.
        params[key] = raw if key in op["pathParams"] or key in _TEXT else _value(raw)
    if name == "getBooksBatch" and params.get("asins") and not params.get("items"):
        params["items"] = [{"asin": a.strip()} for a in str(params.pop("asins")).split(",")]
    try:
        out = KDPTop().call(name, **params)
    except KDPTopError as e:
        print(f"KDPTop {e.status}{' ' + e.code if e.code else ''}: {e.message}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1
    print(json.dumps(out, indent=None if compact else 2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
