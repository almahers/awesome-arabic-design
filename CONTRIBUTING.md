# المساهمة في موارد التصميم العربية

شكرًا لأنك هنا. الهدف قائمة صغيرة الحجم، عالية الإشارة، وتعمل روابطها فعلًا — لا أرشيفًا لكل ما ظهر في محرك بحث.

## ما نقبله

- مورد **مجاني** أو بخطة مجانية واضحة، ويفيد المصمم أو المطوّر.
- صلة حقيقية بالتصميم، أو الواجهات، أو RTL، أو المحتوى العربي.
- رابط مباشر للصفحة المقصودة: لا صفحات وسيطة، ولا روابط إحالة أو Affiliate.
- مورد غير مكرر، ووصفه يشرح فائدته لا يكرر اسمه.

## ما نرفضه

- مواقع تعرض إعلانات مزعجة أو تفرض تسجيلًا لمجرد رؤية المحتوى.
- محتوى مسروق أو أدوات تنتهك تراخيص الآخرين.
- روابط لصفحات رئيسية عامة بلا قيمة مضافة (مثل «أفضل 100 موقع»).
- أكثر من مورد دفعة واحدة في Pull Request واحد، إلا إذا كانت مجموعة مترابطة.

## إضافة مورد

1. عدّل `data/resources.json` فقط (لا تعدّل README يدويًا؛ فهو مُولَّد).
2. أضف عنصرًا داخل القسم المناسب:

```json
{
  "name": "اسم المورد",
  "url": "https://example.com/",
  "desc": "جملة عربية واحدة تشرح ما يقدمه ولمن. حتى 100 حرف.",
  "desc_en": "One English sentence explaining what it offers and for whom.",
  "tags": ["ar", "free", "code"]
}
```

3. الوسوم المسموحة:

| الوسم | المعنى |
|---|---|
| `ar` | عربي أو يدعم RTL |
| `global` | عالمي عام |
| `free` | مجاني بالكامل |
| `freemium` | مجاني جزئيًا أو بخطة مجانية |
| `paid` | مدفوع |
| `code` | مكتبة أو كود |
| `figma` | ملف Figma |
| `tool` | أداة تفاعلية |
| `fonts` | خطوط |

4. شغّل الأمرين ثم أصلح أي خطأ:

```bash
python scripts/build_readme.py
python scripts/check_links.py --fail-on-broken
```

5. افتح Pull Request واشرح في سطرين: ماذا أضفت ولماذا يستحق مكانه.

## معايير الوصف

- جملة واحدة، بلا مبالغات («الأفضل»، «الأسرع») بلا دليل.
- اذكر القيد إن وجد: «لاتيني فقط»، «يتطلب حسابًا»، «خطة مجانية محدودة».
- لا تنسخ وصف الموقع أو README الأصلي حرفيًا.
- العربية الفصحى المبسطة، وبدون تشكيل إلا للضرورة.

## الإبلاغ عن رابط مكسور

افتح Issue من قالب «رابط مكسور» واذكر الرابط والقسم. سكربت الفحص يعمل أسبوعيًا، لكن بلاغك يسرّع الإصلاح.

## English (short version)

- Add one genuinely useful, free or freemium design/RTL resource per pull request.
- Edit `data/resources.json` only; README files are generated.
- Provide one Arabic and one English sentence, plus allowed tags.
- Run `python scripts/build_readme.py` and `python scripts/check_links.py --fail-on-broken`.
- No affiliate links, scraped content, or low-signal homepages.
- Broken link? Open the “Broken link” issue form.
