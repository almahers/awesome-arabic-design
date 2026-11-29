#!/usr/bin/env python3
"""Generate README.md, README.en.md and docs/resources.json from data/resources.json.

Usage:
  python scripts/build_readme.py          # write files
  python scripts/build_readme.py --check  # fail if generated files are stale
"""
from __future__ import annotations

import argparse
import html
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "resources.json"
REPORT = ROOT / "reports" / "link-report.json"
SITE = "https://almahers.github.io/awesome-arabic-design/"
REPO = "https://github.com/almahers/awesome-arabic-design"

MONTHS_AR = [
    "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
    "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر",
]
MONTHS_EN = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
TAG_AR = {
    "ar": "عربي", "global": "عالمي", "free": "مجاني", "freemium": "مجاني جزئيًا",
    "paid": "مدفوع", "code": "كود", "figma": "Figma", "tool": "أداة", "fonts": "خطوط",
}
TAG_EN = {
    "ar": "Arabic", "global": "Global", "free": "Free", "freemium": "Freemium",
    "paid": "Paid", "code": "Code", "figma": "Figma", "tool": "Tool", "fonts": "Fonts",
}


def fmt_date_ar(iso: str | None) -> str:
    if not iso:
        return "—"
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return f"{dt.day} {MONTHS_AR[dt.month - 1]} {dt.year}"


def fmt_date_en(iso: str | None) -> str:
    if not iso:
        return "—"
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return f"{dt.day} {MONTHS_EN[dt.month - 1]} {dt.year}"


def load() -> tuple[dict, dict | None]:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    report = None
    if REPORT.exists():
        report = json.loads(REPORT.read_text(encoding="utf-8"))
    return data, report


def tags_md(tags: list[str], lang: str) -> str:
    mapping = TAG_AR if lang == "ar" else TAG_EN
    return " ".join(f"`{mapping.get(t, t)}`" for t in tags)


def table(cat: dict, lang: str) -> str:
    head = "| المورد | الوصف | الوسوم |" if lang == "ar" else "| Resource | Description | Tags |"
    lines = [head, "|---|---|---|"]
    for item in cat["items"]:
        name = f"[{item['name']}]({item['url']})"
        desc = item["desc"] if lang == "ar" else item.get("desc_en", item["desc"])
        lines.append(f"| {name} | {desc} | {tags_md(item['tags'], lang)} |")
    return "\n".join(lines)


def toc(data: dict, lang: str) -> str:
    lines = []
    for i, cat in enumerate(data["categories"], 1):
        title = cat["ar"] if lang == "ar" else cat["en"]
        lines.append(f"{i}. [{title}](#{cat['id']}) · {len(cat['items'])}")
    return "\n".join(lines)


def sections(data: dict, lang: str) -> str:
    out = []
    for i, cat in enumerate(data["categories"], 1):
        title = cat["ar"] if lang == "ar" else cat["en"]
        desc = cat["desc"] if lang == "ar" else cat.get("desc_en", "")
        out.append(f'<a id="{cat["id"]}"></a>')
        out.append("")
        out.append(f"## {title} · {len(cat['items'])}")
        out.append("")
        if desc:
            out.append(desc)
            out.append("")
        out.append(table(cat, lang))
        out.append("")
        out.append(f"[↑ {"الأعلى" if lang == "ar" else "Back to top"}](#top)")
        out.append("")
    return "\n".join(out)


def badges(data: dict, lang: str) -> str:
    n = data["meta"]["count_items"]
    alt = "Awesome Arabic Design" if lang == "ar" else "Awesome list"
    return "\n".join([
        f'<a href="{REPO}"><img src="https://img.shields.io/badge/awesome-arabic--design-0E6B5C?style=flat-square" alt="{alt}"></a>',
        f'<a href="reports/link-report.json"><img src="https://img.shields.io/badge/links-{n}-0E6B5C?style=flat-square" alt="{n} links"></a>',
        '<a href=".github/workflows/link-check.yml"><img src="https://img.shields.io/badge/checked-weekly-0E6B5C?style=flat-square" alt="checked weekly"></a>',
        '<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2563EB?style=flat-square" alt="MIT license"></a>',
    ])


def guide_ar() -> str:
    code = lambda s: f'<pre dir="ltr"><code>{html.escape(s)}</code></pre>'
    return f"""## دليل سريع: العربية في الويب

### 1. الاتجاه واللغة

{code('<html lang="ar" dir="rtl">')}

`dir="rtl"` يقلب التخطيط واتجاه النص، و`lang="ar"` يخبر المتصفح باللغة (اختيار الخط الافتراضي، النطق، الترجمة). لا تستبدل `dir` بـ `text-align: right`؛ الأول يغيّر سلوك العناصر كلها.

### 2. الخصائص المنطقية بدل يمين/يسار

{code(".card {\n  margin-inline-start: 1rem;\n  padding-inline: 1.25rem;\n  border-inline-end: 1px solid var(--line);\n}")}

`margin-left` يبقى يسارًا في RTL، بينما `margin-inline-start` يتبع اتجاه القراءة تلقائيًا.

### 3. الأرقام والعملات

- `ar-SA` قد يعرض الأرقام العربية الشرقية (٠١٢٣). للتحكم استخدم `ar-SA-u-nu-latn` لعرض `0123`.
- لا تنسّق العملة يدويًا؛ استخدم `Intl.NumberFormat`.

{code("new Intl.NumberFormat('ar-SA', {\n  style: 'currency',\n  currency: 'SAR'\n}).format(1250)")}

### 4. النص المختلط (عربي + إنجليزي/أرقام)

{code('<p>اتصل على <bdi>+966 55 000 0000</bdi> أو راسلنا على <bdi>info@example.com</bdi></p>')}

`<bdi>` يعزل الاتجاه ويمنع انقلاب أرقام الهاتف والبريد والعلامات في النص العربي.

### 5. الخطوط: لا تحمّل العائلة كاملة

- اختر وزنين أو ثلاثة كحد أقصى.
- استخدم `font-display: swap`.
- قسّم الخط (subset) على الحروف المستخدمة فعليًا عبر `glyphhanger` أو `subfont`.
- اختبر على 14 و16 و20px، لا على 48px فقط.

### 6. قائمة اختبار سريعة

- [ ] نص طويل وحقيقي، وليس Lorem لاتينيًا.
- [ ] أسماء مركبة، أرقام هواتف، بريد إلكتروني، وروابط داخل فقرة عربية.
- [ ] جدول ونموذج وزر بأيقونة — في RTL وLTR.
- [ ] تباين الألوان عبر WebAIM، لا بالعين.
- [ ] الخط في وضع التحميل البطيء (FOIT/FOUT).
"""


def guide_en() -> str:
    code = lambda s: f"```{s}\n```"
    return f"""## Quick guide: Arabic on the web

### 1. Direction and language

{code('<html lang="ar" dir="rtl">')}

`dir="rtl"` flips layout and text direction; `lang="ar"` tells the browser which language it is handling. Do not replace `dir` with `text-align: right`.

### 2. Use logical properties

{code(".card {\n  margin-inline-start: 1rem;\n  padding-inline: 1.25rem;\n  border-inline-end: 1px solid var(--line);\n}")}

`margin-left` stays on the left in RTL. `margin-inline-start` follows the reading direction.

### 3. Numbers and currency

- `ar-SA` may render Eastern Arabic digits (٠١٢٣); use `ar-SA-u-nu-latn` for `0123`.
- Use `Intl.NumberFormat` instead of hand-formatting currency.

{code("new Intl.NumberFormat('ar-SA', {\n  style: 'currency',\n  currency: 'SAR'\n}).format(1250)")}

### 4. Mixed-direction text

{code('<p>Call <bdi>+966 55 000 0000</bdi> or email <bdi>info@example.com</bdi></p>')}

`<bdi>` isolates phone numbers, emails and other LTR runs inside Arabic text.

### 5. Fonts: do not ship the whole family

- Use two or three weights at most.
- Set `font-display: swap`.
- Subset to the characters you actually use with `glyphhanger` or `subfont`.
- Test at 14, 16 and 20px — not only at 48px.

### 6. Quick test list

- [ ] Real long-form Arabic copy, not Latin Lorem Ipsum.
- [ ] Compound names, phone numbers, emails and URLs inside Arabic paragraphs.
- [ ] A table, a form and a button with an icon — in both RTL and LTR.
- [ ] Contrast checked with WebAIM, not by eye.
- [ ] Slow-font behaviour (FOIT/FOUT).
"""


def readme_ar(data: dict, report: dict | None) -> str:
    n = data["meta"]["count_items"]
    s = len(data["categories"])
    checked = fmt_date_ar(report["checked_at"]) if report else "—"
    broken = report["totals"]["broken"] if report else "—"
    blocked = report["totals"]["blocked"] if report else "—"
    unreachable = report["totals"].get("unreachable", 0) if report else "—"
    return f"""<div dir="rtl">

<a id="top"></a>

<p align="center"><img src="assets/logo.svg" width="76" height="76" alt=""></p>

<h1 align="center">موارد التصميم العربية</h1>

<p align="center"><strong>قائمة منتقاة لأدوات ومصادر التصميم — عربية أولًا، وروابط متحقَّق منها آليًا.</strong></p>

<p align="center">
  <a href="README.en.md">English</a> ·
  <a href="{SITE}">الموقع</a> ·
  <a href="CONTRIBUTING.md">المساهمة</a> ·
  <a href="reports/link-report.md">تقرير الفحص</a>
</p>

<p align="center">{badges(data, "ar")}</p>

**{n} موردًا** في **{s} قسمًا**. آخر فحص آلي: **{checked}** — **{broken} مكسور** · **{blocked} محجوبًا** · **{unreachable} تعذّر الوصول** · [تقرير الفحص](reports/link-report.md). لا تُدرج القائمة رابطًا لم يُفحص.

<p align="center"><a href="{SITE}"><img src="assets/site-preview.png" alt="لقطة من موقع موارد التصميم العربية" width="920"></a></p>

## لماذا هذه القائمة؟

- **عربية أولًا، لا ملحقًا في الآخر.** الخطوط العربية، ودعم RTL، ومعالجة النص، والأيقونات الإسلامية، والكيتات العربية في صدارة الأقسام.
- **روابط تتحقق، لا تُجمَع فقط.** سكربت يفحص كل رابط أسبوعيًا عبر GitHub Actions، وينشر النتائج في `reports/`. الروابط المحجوبة عن الفحص الآلي (403) تظهر منفصلة عن المكسورة، لا تُخلط بها.
- **وسوم صريحة.** عربي/عالمي، ومجاني/مجاني جزئيًا/مدفوع، وكود/Figma — تعرف ما تدخل عليه قبل النقر.
- **دليل تطبيق، لا قائمة روابط.** ستة قرارات تقنية تفصل واجهة عربية احترافية عن ترجمة حرفية.

## ابدأ من هنا

| أريد | ابدأ بـ |
|---|---|
| خطًا عربيًا لواجهة | Cairo أو IBM Plex Sans Arabic أو Tajawal |
| دعم RTL في مشروع قائم | RTL Styling 101 ثم Bootstrap RTL أو خصائص Tailwind المنطقية |
| كيت Figma عربي | Karoon أو Wajha |
| أيقونات إسلامية | Salah Icons أو Islamicons |
| صورًا للمحتوى العربي | Unsplash — Saudi Arabia أو Pattern in Islamic Art |
| ضبط الأداء للخط العربي | glyphhanger أو subfont |

{guide_ar()}

## المحتويات

{toc(data, "ar")}

{sections(data, "ar")}

## المساهمة

المساهمة مرحّب بها: مورد جديد، رابط مكسور، أو تصحيح وصف. اقرأ [CONTRIBUTING.md](CONTRIBUTING.md) أولًا — بإيجاز: عدّل `data/resources.json`، ثم شغّل:

<pre dir="ltr"><code>python scripts/build_readme.py
python scripts/check_links.py --fail-on-broken</code></pre>

## الاعتمادات

استُلهمت بنية القائمة من قوائم `awesome` المفتوحة، ومنها
[design-resources-for-developers](https://github.com/mh-rafi/design-resources-for-developers)؛
المحتوى هنا منتقى ومكتوب من الصفر، مع إضافة الطبقة العربية وRTL والتحقق الآلي.

## الترخيص

الكود والقوالب: [MIT](LICENSE). أسماء الموارد وشعاراتها ملك لأصحابها، ولكل مورد ترخيصه الخاص — راجعه قبل الاستخدام التجاري.

</div>
"""


def readme_en(data: dict, report: dict | None) -> str:
    n = data["meta"]["count_items"]
    s = len(data["categories"])
    checked = fmt_date_en(report["checked_at"]) if report else "—"
    broken = report["totals"]["broken"] if report else "—"
    blocked = report["totals"]["blocked"] if report else "—"
    unreachable = report["totals"].get("unreachable", 0) if report else "—"
    return f"""<a id="top"></a>

<p align="center"><img src="assets/logo.svg" width="76" height="76" alt=""></p>

<h1 align="center">Awesome Arabic Design</h1>

<p align="center"><strong>A curated list of design resources — Arabic-first, with automatically verified links.</strong></p>

<p align="center">
  <a href="README.md">العربية</a> ·
  <a href="{SITE}">Website</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="reports/link-report.md">Link report</a>
</p>

<p align="center">{badges(data, "en")}</p>

**{n} resources** across **{s} sections**. Last automated check: **{checked}** — **{broken} broken** · **{blocked} blocked** · **{unreachable} unreachable** · [link report](reports/link-report.md).

<p align="center"><a href="{SITE}"><img src="assets/site-preview.png" alt="A screenshot of the Awesome Arabic Design website" width="920"></a></p>

## Why this list?

- **Arabic-first, not an appendix.** Arabic fonts, RTL support, Arabic text processing, Islamic icon sets and Arabic Figma kits lead the list.
- **Links that are checked, not just collected.** A script checks every URL weekly via GitHub Actions and publishes results in `reports/`. Bot-blocked links (HTTP 403) are reported separately from broken ones.
- **Explicit tags.** Arabic/Global, Free/Freemium/Paid, Code/Figma — you know what you are opening.
- **A practical guide.** Six decisions separate a professional Arabic interface from a literal translation.

## Start here

| I need | Start with |
|---|---|
| An Arabic UI font | Cairo, IBM Plex Sans Arabic or Tajawal |
| RTL in an existing project | RTL Styling 101, then Bootstrap RTL or Tailwind logical utilities |
| An Arabic Figma kit | Karoon or Wajha |
| Islamic icons | Salah Icons or Islamicons |
| Arab/Middle East imagery | Unsplash — Saudi Arabia or Pattern in Islamic Art |
| Arabic font performance | glyphhanger or subfont |

{guide_en()}

## Contents

{toc(data, "en")}

{sections(data, "en")}

## Contributing

Issues and pull requests are welcome: a new resource, a broken link, or a description fix. Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: edit `data/resources.json`, then run:

```
python scripts/build_readme.py
python scripts/check_links.py --fail-on-broken
```

## Credits

Structure inspired by open `awesome` lists, including
[design-resources-for-developers](https://github.com/mh-rafi/design-resources-for-developers).
All descriptions here are original, with an Arabic/RTL layer and automated link checking added.

## License

Code and templates: [MIT](LICENSE). Resource names and logos belong to their owners; each resource keeps its own licence — check it before commercial use.
"""


def site_payload(data: dict, report: dict | None) -> dict:
    payload = json.loads(json.dumps(data, ensure_ascii=False))
    payload["meta"]["check"] = {
        "checked_at": report["checked_at"] if report else None,
        "checked_at_ar": fmt_date_ar(report["checked_at"]) if report else None,
        "totals": report["totals"] if report else None,
        "report": "reports/link-report.json",
    }
    return payload


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    data, report = load()
    outputs = {
        ROOT / "README.md": readme_ar(data, report),
        ROOT / "README.en.md": readme_en(data, report),
        ROOT / "docs" / "resources.json": json.dumps(site_payload(data, report), ensure_ascii=False, indent=2) + "\n",
        ROOT / "docs" / "assets" / "logo.svg": (ROOT / "assets" / "logo.svg").read_text(encoding="utf-8"),
    }
    binaries = {
        ROOT / "docs" / "assets" / "og.png": (ROOT / "assets" / "og.png").read_bytes(),
    }

    if args.check:
        stale = []
        for path, content in outputs.items():
            current = path.read_text(encoding="utf-8") if path.exists() else ""
            if current != content:
                stale.append(str(path.relative_to(ROOT)))
        for path, content in binaries.items():
            current = path.read_bytes() if path.exists() else b""
            if current != content:
                stale.append(str(path.relative_to(ROOT)))
        if stale:
            print("Stale generated files: " + ", ".join(stale))
            print("Run: python scripts/build_readme.py")
            return 1
        print("Generated files are up to date.")
        return 0

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT)} ({len(content)} chars)")
    for path, content in binaries.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        print(f"wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
