#!/usr/bin/env python3
"""Check every resource URL in data/resources.json.

Status buckets:
  ok          -> HTTP < 400
  blocked     -> 401/403/429/999 (bot protection; the link can still work in a browser)
  unreachable -> timeouts / DNS / connection errors after retries (network noise, not proof of a dead page)
  broken      -> 404/410/5xx

Usage:
  python scripts/check_links.py                 # report only
  python scripts/check_links.py --fail-on-broken
"""
from __future__ import annotations

import argparse
import json
import ssl
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "resources.json"
REPORTS = ROOT / "reports"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
BLOCKED_CODES = {401, 403, 429, 999}
TIMEOUT = 30
WORKERS = 16


def load_items() -> tuple[dict, list[dict]]:
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    items: list[dict] = []
    for cat in payload["categories"]:
        for entry in cat["items"]:
            items.append(
                {
                    "name": entry["name"],
                    "url": entry["url"],
                    "category": cat["ar"],
                    "category_id": cat["id"],
                }
            )
    return payload, items


def fetch(url: str) -> tuple[int | None, str, str | None]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "ar,en;q=0.9",
            "Cache-Control": "no-cache",
        },
        method="GET",
    )
    context = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=context) as resp:
            resp.read(2048)
            return resp.status, resp.geturl(), None
    except urllib.error.HTTPError as exc:
        return exc.code, url, None
    except Exception as exc:  # noqa: BLE001 - report the real error text
        return None, url, f"{type(exc).__name__}: {exc}"


def check(item: dict) -> dict:
    code = None
    final = item["url"]
    error = None
    for attempt in range(3):
        code, final, error = fetch(item["url"])
        if code is not None:
            break
        time.sleep(2 * (attempt + 1))
    if code is None:
        status = "unreachable"
    elif code < 400:
        status = "ok"
    elif code in BLOCKED_CODES:
        status = "blocked"
    else:
        status = "broken"
    return {
        **item,
        "status": status,
        "http": code,
        "final": final,
        "error": error,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fail-on-broken", action="store_true")
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()

    payload, items = load_items()
    if args.limit:
        items = items[: args.limit]

    print(f"Checking {len(items)} URLs with {WORKERS} workers…", flush=True)
    started = time.time()
    results: list[dict] = []
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(check, item): item for item in items}
        for done, fut in enumerate(as_completed(futures), 1):
            results.append(fut.result())
            if done % 25 == 0 or done == len(items):
                print(f"  {done}/{len(items)}", flush=True)

    order = {item["url"]: i for i, item in enumerate(items)}
    results.sort(key=lambda r: order[r["url"]])
    totals = {
        "ok": sum(1 for r in results if r["status"] == "ok"),
        "blocked": sum(1 for r in results if r["status"] == "blocked"),
        "unreachable": sum(1 for r in results if r["status"] == "unreachable"),
        "broken": sum(1 for r in results if r["status"] == "broken"),
        "total": len(results),
    }
    report = {
        "checked_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "duration_seconds": round(time.time() - started, 1),
        "repo": payload["meta"]["repo"],
        "totals": totals,
        "items": results,
    }

    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "link-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    lines = [
        "# تقرير فحص الروابط — Link check report",
        "",
        f"- التاريخ: **{report['checked_at']}**",
        f"- الإجمالي: **{totals['total']}** · سليم: **{totals['ok']}** · "
        f"محجوب آليًا: **{totals['blocked']}** · تعذّر الوصول: **{totals['unreachable']}** · "
        f"مكسور: **{totals['broken']}**",
        "",
    ]
    broken = [r for r in results if r["status"] == "broken"]
    if broken:
        lines += ["## روابط مكسورة", "", "| القسم | المورد | الرابط | الحالة |", "|---|---|---|---|"]
        lines += [
            f"| {r['category']} | {r['name']} | <{r['url']}> | {r['http'] or r['error']} |"
            for r in broken
        ]
        lines.append("")
    blocked = [r for r in results if r["status"] == "blocked"]
    if blocked:
        lines += [
            "## محجوب عن الفحص الآلي (يعمل عادة في المتصفح)",
            "",
            "| القسم | المورد | الرابط | HTTP |",
            "|---|---|---|---|",
        ]
        lines += [
            f"| {r['category']} | {r['name']} | <{r['url']}> | {r['http']} |" for r in blocked
        ]
        lines.append("")
    unreachable = [r for r in results if r["status"] == "unreachable"]
    if unreachable:
        lines += [
            "## تعذّر الوصول بعد إعادة المحاولة (شبكة/مهلة)",
            "",
            "| القسم | المورد | الرابط | الخطأ |",
            "|---|---|---|---|",
        ]
        lines += [
            f"| {r['category']} | {r['name']} | <{r['url']}> | {r['error']} |" for r in unreachable
        ]
        lines.append("")
    (REPORTS / "link-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(
        f"\nTotal {totals['total']} | ok {totals['ok']} | "
        f"blocked {totals['blocked']} | unreachable {totals['unreachable']} | "
        f"broken {totals['broken']} ({report['duration_seconds']}s)"
    )
    for r in broken:
        print(f"  BROKEN {r['http']} {r['name']} -> {r['url']} {r['error'] or ''}")
    for r in unreachable:
        print(f"  UNREACHABLE {r['name']} -> {r['url']} {r['error'] or ''}")
    return 2 if (broken and args.fail_on_broken) else 0


if __name__ == "__main__":
    sys.exit(main())
