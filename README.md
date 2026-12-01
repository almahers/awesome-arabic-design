<div dir="rtl">

<a id="top"></a>

<p align="center"><img src="assets/logo.svg" width="76" height="76" alt=""></p>

<h1 align="center">موارد التصميم العربية</h1>

<p align="center"><strong>قائمة منتقاة لأدوات ومصادر التصميم — عربية أولًا، وروابط متحقَّق منها آليًا.</strong></p>

<p align="center">
  <a href="README.en.md">English</a> ·
  <a href="https://almahers.github.io/awesome-arabic-design/">الموقع</a> ·
  <a href="CONTRIBUTING.md">المساهمة</a> ·
  <a href="reports/link-report.md">تقرير الفحص</a>
</p>

<p align="center"><a href="https://github.com/almahers/awesome-arabic-design"><img src="https://img.shields.io/badge/awesome-arabic--design-0E6B5C?style=flat-square" alt="Awesome Arabic Design"></a>
<a href="reports/link-report.json"><img src="https://img.shields.io/badge/links-163-0E6B5C?style=flat-square" alt="163 links"></a>
<a href=".github/workflows/link-check.yml"><img src="https://img.shields.io/badge/checked-weekly-0E6B5C?style=flat-square" alt="checked weekly"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2563EB?style=flat-square" alt="MIT license"></a></p>

**163 موردًا** في **14 قسمًا**. آخر فحص آلي: **29 نوفمبر 2026** — **0 مكسور** · **18 محجوبًا** · **1 تعذّر الوصول** · [تقرير الفحص](reports/link-report.md). لا تُدرج القائمة رابطًا لم يُفحص.

<p align="center"><a href="https://almahers.github.io/awesome-arabic-design/"><img src="assets/site-preview.png" alt="لقطة من موقع موارد التصميم العربية" width="920"></a></p>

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

## دليل سريع: العربية في الويب

### 1. الاتجاه واللغة

<pre dir="ltr"><code>&lt;html lang=&quot;ar&quot; dir=&quot;rtl&quot;&gt;</code></pre>

`dir="rtl"` يقلب التخطيط واتجاه النص، و`lang="ar"` يخبر المتصفح باللغة (اختيار الخط الافتراضي، النطق، الترجمة). لا تستبدل `dir` بـ `text-align: right`؛ الأول يغيّر سلوك العناصر كلها.

### 2. الخصائص المنطقية بدل يمين/يسار

<pre dir="ltr"><code>.card {
  margin-inline-start: 1rem;
  padding-inline: 1.25rem;
  border-inline-end: 1px solid var(--line);
}</code></pre>

`margin-left` يبقى يسارًا في RTL، بينما `margin-inline-start` يتبع اتجاه القراءة تلقائيًا.

### 3. الأرقام والعملات

- `ar-SA` قد يعرض الأرقام العربية الشرقية (٠١٢٣). للتحكم استخدم `ar-SA-u-nu-latn` لعرض `0123`.
- لا تنسّق العملة يدويًا؛ استخدم `Intl.NumberFormat`.

<pre dir="ltr"><code>new Intl.NumberFormat(&#x27;ar-SA&#x27;, {
  style: &#x27;currency&#x27;,
  currency: &#x27;SAR&#x27;
}).format(1250)</code></pre>

### 4. النص المختلط (عربي + إنجليزي/أرقام)

<pre dir="ltr"><code>&lt;p&gt;اتصل على &lt;bdi&gt;+966 55 000 0000&lt;/bdi&gt; أو راسلنا على &lt;bdi&gt;info@example.com&lt;/bdi&gt;&lt;/p&gt;</code></pre>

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


## المحتويات

1. [الخطوط العربية](#fonts) · 19
2. [أدوات الخط والطباعة](#type-tools) · 14
3. [الألوان والتباين](#colors) · 14
4. [الأيقونات](#icons) · 15
5. [الصور والفيديو والصوت](#media) · 16
6. [الرسوم والتوضيحات](#illustrations) · 13
7. [واجهات ومكتبات RTL](#ui) · 17
8. [قوالب ومكونات جاهزة](#templates) · 8
9. [أدوات التصميم](#tools) · 12
10. [الموكبات والعروض](#mockups) · 4
11. [الإلهام](#inspiration) · 15
12. [تحسين الأصول](#optimize) · 6
13. [معالجة العربية للمطورين](#arabic-dev) · 5
14. [معايير ومراجع](#standards) · 6

<a id="fonts"></a>

## الخطوط العربية · 19

خطوط عربية مفتوحة وتجارية، من النسخ التقليدي إلى خطوط الواجهات الحديثة.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Google Fonts — Arabic](https://fonts.google.com/?script=Arab) | مكتبة Google مع فلتر خاص بالخط العربي: 58 عائلة عربية، كلها مفتوحة المصدر. | `عربي` `مجاني` `خطوط` |
| [خطوط مجمع الملك فهد](https://fonts.qurancomplex.gov.sa/fonts) | خطوط المجمع بالمدينة المنورة: رسم عثماني، نسخ، كوفي، وخطوط مخصصة للشاشات. | `عربي` `مجاني` `خطوط` |
| [Amiri](https://github.com/aliftype/amiri) | نسخ كلاسيكي مفتوح للكتب والنصوص المطولة، بجودة طباعة عالية. | `عربي` `مجاني` `كود` `خطوط` |
| [Noto Arabic](https://github.com/notofonts/arabic) | عائلات Noto Sans وKufi وNaskh العربية من Google، بتغطية واسعة للرموز. | `عربي` `مجاني` `كود` `خطوط` |
| [IBM Plex Sans Arabic](https://github.com/IBM/plex) | خط واجهات من IBM يوازن بين العربية واللاتينية، ومصمم للشاشات. | `عربي` `مجاني` `كود` `خطوط` |
| [Cairo](https://fonts.google.com/specimen/Cairo) | خط Sans عصري شائع للواجهات، بأوزان متعددة ودعم لاتيني متناسق. | `عربي` `مجاني` `خطوط` |
| [Tajawal](https://github.com/googlefonts/tajawal) | خط هندسي حديث من Boutros، مناسب للعناوين والواجهات الرقمية. | `عربي` `مجاني` `كود` `خطوط` |
| [Almarai](https://fonts.google.com/specimen/Almarai) | خط واجهات من Boutros، بسيط وواضح حتى في الأحجام الصغيرة. | `عربي` `مجاني` `خطوط` |
| [Rubik](https://fonts.google.com/specimen/Rubik) | عائلة Sans مرنة تدعم العربية واللاتينية، ممتازة للعناوين والواجهات. | `عربي` `مجاني` `خطوط` |
| [Readex Pro](https://fonts.google.com/specimen/Readex+Pro) | خط متغير (Variable) للقراءة الطويلة، يدعم العربية بأوزان متصلة. | `عربي` `مجاني` `خطوط` |
| [Scheherazade New](https://software.sil.org/scheherazade/) | نسخ تقليدي من SIL يغطي الحروف العربية النادرة والتشكيل الكامل. | `عربي` `مجاني` `خطوط` |
| [El Messiri](https://github.com/Gue3bara/El-Messiri) | خط عرض عربي بلمسة منحنية، مناسب للعناوين والهوية البصرية. | `عربي` `مجاني` `كود` `خطوط` |
| [Aref Ruqaa](https://fonts.google.com/specimen/Aref+Ruqaa) | خط رقعة بلمسة يدوية، للعناوين القصيرة والتصاميم التراثية. | `عربي` `مجاني` `خطوط` |
| [Reem Kufi](https://fonts.google.com/specimen/Reem+Kufi) | كوفي هندسي حديث للعناوين والشعارات، بأوزان متعددة. | `عربي` `مجاني` `خطوط` |
| [Vazirmatn](https://github.com/rastikerdar/vazirmatn) | خط واجهات متغير يدعم العربية والفارسية، ومريح للنصوص الطويلة. | `عربي` `مجاني` `كود` `خطوط` |
| [Fontsource](https://fontsource.org/) | استضافة ذاتية للخطوط عبر npm، مع حزم جاهزة للخطوط العربية. | `عالمي` `مجاني` `كود` `خطوط` |
| [29LT](https://29lt.com/) | مكتب خطوط عربية معاصرة؛ أعمال احترافية وعينات مجانية للتجربة. | `عربي` `مدفوع` `خطوط` |
| [TPTQ Arabic](https://www.tptq-arabic.com/) | مكتبة خطوط عربية معاصرة بجودة تحريرية عالية. | `عربي` `مدفوع` `خطوط` |
| [Khatt Foundation](https://khtt.org/) | أبحاث ومشاريع ومبادرات في الطباعة العربية وتصميم الحروف. | `عربي` `مجاني` `خطوط` |

[↑ الأعلى](#top)

<a id="type-tools"></a>

## أدوات الخط والطباعة · 14

أدوات فحص الخطوط وتقسيمها وتوليد النصوص التجريبية.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Fontdrop](https://fontdrop.info/) | افحص ملف الخط: الجداول والحروف وميزات OpenType، ومهم لفحص تشكيل العربية. | `عالمي` `مجاني` `أداة` |
| [Wudooh](https://wudooh.app/) | إضافة متصفح تزيد وضوح الخط العربي على المواقع التي تستخدم خطوطًا رقيقة. | `عربي` `مجاني` `أداة` |
| [FontForge](https://fontforge.org/) | برنامج مفتوح المصدر لتحرير الخطوط وصناعتها من الصفر. | `عالمي` `مجاني` `كود` |
| [FontTools](https://github.com/fonttools/fonttools) | مكتبة Python لتعديل الخطوط وتقسيمها (subsetting) آليًا. | `عالمي` `مجاني` `كود` |
| [glyphhanger](https://github.com/filamentgroup/glyphhanger) | يستخرج الحروف المستخدمة فعليًا في موقعك لتقسيم الخط وتقليل حجمه. | `عالمي` `مجاني` `كود` |
| [subfont](https://github.com/Munter/subfont) | تقسيم تلقائي للخطوط حسب الصفحة؛ مفيد للخطوط العربية الثقيلة. | `عالمي` `مجاني` `كود` |
| [Font Flipper](https://fontflipper.com/) | جرّب مئات خطوط Google على تصميمك مباشرة قبل التحميل. | `عالمي` `مجاني` `أداة` |
| [Fontjoy](https://fontjoy.com/) | توليد اقتراحات توافق بين الخطوط اللاتينية؛ استخدمه كنقطة بداية. | `عالمي` `مجاني` `أداة` |
| [Fontpair](https://fontpair.co/) | أزواج خطوط Google منسجمة، مع أمثلة مباشرة. | `عالمي` `مجاني` `أداة` |
| [Typescale](https://typescale.com/) | احسب مقياس أحجام النص والمسافات الطباعية لموقعك. | `عالمي` `مجاني` `أداة` |
| [Google Fonts Knowledge](https://fonts.google.com/knowledge) | أدلة ومقالات طباعية، منها مواد عن الخط العربي وسلوكه على الشاشة. | `عالمي` `مجاني` |
| [Aripsum](https://github.com/housamz/aripsum) | مولّد نص عربي عشوائي لاختبار التصميم بدل Lorem Ipsum اللاتيني. | `عربي` `مجاني` `كود` |
| [Arabic Keyboard](https://arabic-keyboard.org/) | لوحة مفاتيح عربية على الإنترنت للكتابة والنسخ السريع. | `عربي` `مجاني` `أداة` |
| [Yamli](https://yamli.com/) | اكتب العربية بحروف لاتينية (Arabizi) وحوّلها فورًا. | `عربي` `مجاني` `أداة` |

[↑ الأعلى](#top)

<a id="colors"></a>

## الألوان والتباين · 14

لوحات ألوان وتدرجات وأدوات فحص التباين.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Coolors](https://coolors.co/) | مولّد لوحات ألوان سريع مع قفل الألوان وتصدير بصيغ متعددة. | `عالمي` `مجاني` |
| [Color Hunt](https://colorhunt.co/) | آلاف اللوحات المنتقاة يدويًا، مرتبة حسب الاتجاه. | `عالمي` `مجاني` |
| [Happy Hues](https://www.happyhues.co/) | لوحات جاهزة مع أمثلة تطبيق حقيقية على صفحة كاملة. | `عالمي` `مجاني` |
| [Realtime Colors](https://realtimecolors.com/) | جرّب الألوان والخطوط على صفحة كاملة قبل كتابة CSS. | `عالمي` `مجاني` `أداة` |
| [Radix Colors](https://www.radix-ui.com/colors) | مقاييس ألوان بعشرات الدرجات، مصممة لتباين واضح في الوضعين. | `عالمي` `مجاني` `كود` |
| [Open Color](https://yeun.github.io/open-color/) | لوحة ألوان مفتوحة بسيطة ومنسجمة، جاهزة للمتغيرات. | `عالمي` `مجاني` `كود` |
| [UI Colors](https://uicolors.app/create) | يولّد تدرجات Tailwind كاملة من أي لون أساسي. | `عالمي` `مجاني` `أداة` |
| [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | تحقق من تباين النص والخلفية وفق معايير WCAG. | `عالمي` `مجاني` `أداة` |
| [Who Can Use](https://www.whocanuse.com/) | يعرض كيف يرى الألوان أصحاب أنواع ضعف الرؤية المختلفة. | `عالمي` `مجاني` `أداة` |
| [Color Review](https://color.review/) | اختبر تباين الألوان وقابلية القراءة بصريًا. | `عالمي` `مجاني` `أداة` |
| [WebGradients](https://webgradients.com/) | تدرجات CSS جاهزة للنسخ والاستخدام. | `عالمي` `مجاني` |
| [Gradient Hunt](https://gradienthunt.com/) | آلاف التدرجات المصنفة مع معاينة مباشرة. | `عالمي` `مجاني` |
| [uiGradients](https://uigradients.com/) | تدرجات جاهزة بتصدير CSS وTailwind. | `عالمي` `مجاني` |
| [Viz Palette](https://projects.susielu.com/viz-palette) | اختبر لوحات الرسوم البيانية وإمكانية تمييز البيانات. | `عالمي` `مجاني` `أداة` |

[↑ الأعلى](#top)

<a id="icons"></a>

## الأيقونات · 15

أيقونات SVG وأنظمة أيقونات، مع مجموعات عربية وإسلامية.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Lucide](https://lucide.dev/) | أيقونات SVG مفتوحة ومتناسقة، متاحة لـ React وVue وغيرها. | `عالمي` `مجاني` `كود` |
| [Phosphor Icons](https://phosphoricons.com/) | 9000+ أيقونة بستة أوزان، مناسبة لواجهات المنتجات. | `عالمي` `مجاني` `كود` |
| [Heroicons](https://heroicons.com/) | أيقونات SVG من فريق Tailwind، بنمطي Outline وSolid. | `عالمي` `مجاني` `كود` |
| [Tabler Icons](https://tabler.io/icons) | 5000+ أيقونة شبكية قابلة للتخصيص والتحميل. | `عالمي` `مجاني` `كود` |
| [Remix Icon](https://remixicon.com/) | نظام أيقونات محايد على شبكة 24px، بأسلوبي الخط والتعبئة. | `عالمي` `مجاني` `كود` |
| [Material Symbols](https://fonts.google.com/icons) | أيقونات Google الحديثة كخط متغير، مع تحكم في الوزن والملء. | `عالمي` `مجاني` |
| [Iconify](https://iconify.design/) | واجهة موحدة لآلاف مجموعات الأيقونات مع API ومكونات. | `عالمي` `مجاني` `كود` |
| [Icônes](https://icones.js.org/) | متصفح سريع لمجموعات Iconify مع نسخ جاهز لكل إطار. | `عالمي` `مجاني` `أداة` |
| [Iconoir](https://iconoir.com/) | 1500+ أيقونة خطية مفتوحة بأسلوب نظيف. | `عالمي` `مجاني` `كود` |
| [SVG Repo](https://www.svgrepo.com/) | مئات الآلاف من ملفات SVG بتراخيص متنوعة؛ راجع الترخيص لكل أيقونة. | `عالمي` `مجاني` |
| [Font Awesome](https://fontawesome.com/) | أشهر مكتبة أيقونات، مع مجموعة مجانية وأخرى مدفوعة. | `عالمي` `مجاني جزئيًا` |
| [Noun Project](https://thenounproject.com/) | ملايين الأيقونات من مجتمع عالمي، مجانية بشرط الإسناد. | `عالمي` `مجاني جزئيًا` |
| [Salah Icons](https://salahicons.com/) | 345 أيقونة إسلامية SVG و3D للصلاة والقرآن والحج، بترخيص CC BY 4.0. | `عربي` `مجاني` |
| [Islamicons](https://islamicons.org/en) | أيقونات إسلامية مفتوحة على شبكة 24px، للقرآن والصلاة والزكاة. | `عربي` `مجاني` |
| [Islamic Phrase Icons](https://github.com/owaisalhashimi/Islamic-Phrase-Icons) | أيقونات عبارات إسلامية (ﷺ، رضي الله عنه) جاهزة للويب. | `عربي` `مجاني` `كود` |

[↑ الأعلى](#top)

<a id="media"></a>

## الصور والفيديو والصوت · 16

صور وفيديو ومؤثرات مجانية، مع مداخل مخصصة للمحتوى العربي.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Unsplash](https://unsplash.com/) | صور عالية الجودة مجانية الاستخدام، بترخيص مرن. | `عالمي` `مجاني` |
| [Pexels](https://www.pexels.com/) | صور وفيديو مجانية بترخيص مرن، مع بحث عربي. | `عالمي` `مجاني` |
| [Pixabay](https://pixabay.com/) | صور وفيديو ورسوميات ومؤثرات مجانية. | `عالمي` `مجاني` |
| [Openverse](https://openverse.org/) | محرك بحث للمحتوى المفتوح بتراخيص Creative Commons. | `عالمي` `مجاني` `أداة` |
| [Wikimedia Commons](https://commons.wikimedia.org/) | ملايين الصور والوسائط الحرة، منها صور التراث الإسلامي والعربي. | `عالمي` `مجاني` |
| [The Met — Islamic Art](https://www.metmuseum.org/art/collection/search?department=14) | مجموعة الفن الإسلامي في متحف المتروبوليتان، وكثير منها ملك عام. | `عالمي` `مجاني` |
| [Pattern in Islamic Art](https://patterninislamicart.com/) | أرشيف 5000+ صورة لأنماط وزخارف إسلامية عالية الجودة. | `عربي` `مجاني` |
| [Smithsonian Open Access](https://www.si.edu/openaccess) | ملايين الصور والأصول المفتوحة بترخيص CC0. | `عالمي` `مجاني` |
| [Library of Congress — Free to Use](https://www.loc.gov/free-to-use/) | مجموعات مجانية الاستخدام من مكتبة الكونغرس. | `عالمي` `مجاني` |
| [Burst](https://burst.shopify.com/) | صور مجانية للمنتجات والتجارة الإلكترونية. | `عالمي` `مجاني` |
| [Kaboompics](https://kaboompics.com/) | صور مع لوحات ألوان مرافقة لكل صورة. | `عالمي` `مجاني` |
| [Coverr](https://coverr.co/) | فيديوهات خلفية مجانية للمواقع والصفحات. | `عالمي` `مجاني` |
| [Mixkit](https://mixkit.co/) | فيديو وموسيقى ومؤثرات مجانية للفيديو. | `عالمي` `مجاني` |
| [Freesound](https://freesound.org/) | مكتبة مؤثرات صوتية بتراخيص مفتوحة. | `عالمي` `مجاني` |
| [Unsplash — Saudi Arabia](https://unsplash.com/s/photos/saudi-arabia) | مجموعة صور السعودية: مدن، صحراء، تراث، وحياة يومية. | `عربي` `مجاني` |
| [Pexels — Middle East](https://www.pexels.com/search/middle%20east/) | صور الشرق الأوسط من Pexels. | `عربي` `مجاني` |

[↑ الأعلى](#top)

<a id="illustrations"></a>

## الرسوم والتوضيحات · 13

رسوم وشخصيات ومشاهد ثلاثية الأبعاد قابلة للتخصيص.

| المورد | الوصف | الوسوم |
|---|---|---|
| [unDraw](https://undraw.co/) | رسوم SVG قابلة لتغيير اللون، مفتوحة للاستخدام التجاري. | `عالمي` `مجاني` |
| [Humaaans](https://www.humaaans.com/) | شخصيات قابلة للتركيب والتخصيص في Figma وSketch. | `عالمي` `مجاني` |
| [Open Peeps](https://www.openpeeps.com/) | شخصيات مرسومة يدويًا قابلة للتخصيص والتركيب. | `عالمي` `مجاني` |
| [Open Doodles](https://www.opendoodles.com/) | رسوم اسكتش مجانية بأسلوب عفوي. | `عالمي` `مجاني` |
| [DrawKit](https://www.drawkit.com/) | رسوم وأيقونات للمنتجات والشركات، مع خطة مجانية. | `عالمي` `مجاني جزئيًا` |
| [Blush](https://blush.design/) | إنشاء تركيبات رسوم من مكتبات فنانين، مع خطة مجانية. | `عالمي` `مجاني جزئيًا` |
| [Storyset](https://storyset.com/) | رسوم قابلة للتخصيص والتحريك، مع ألوان وأنماط متعددة. | `عالمي` `مجاني جزئيًا` |
| [IRA Design](https://iradesign.io/) | مولّد رسوم متدرجة قابلة للتعديل والتصدير. | `عالمي` `مجاني` |
| [Popsy](https://popsy.co/) | رسوم حديثة للأعمال والمواقع. | `عالمي` `مجاني` |
| [3D Icons](https://3dicons.co/) | أيقونات 3D مجانية عالية الجودة للمنتجات. | `عالمي` `مجاني` |
| [Shapefest](https://shapefest.com/) | آلاف الأشكال ثلاثية الأبعاد والرسوم الجاهزة. | `عالمي` `مجاني` |
| [Spline](https://spline.design/) | تصميم مشاهد 3D تفاعلية وتصديرها للويب، مع خطة مجانية. | `عالمي` `مجاني جزئيًا` |
| [Illlustrations](https://illlustrations.co/) | 100 رسم متجهي مفتوح بأسلوب موحد. | `عالمي` `مجاني` |

[↑ الأعلى](#top)

<a id="ui"></a>

## واجهات ومكتبات RTL · 17

دعم RTL في أشهر أطر العمل، وكيتات Figma عربية جاهزة.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Bootstrap — RTL](https://getbootstrap.com/docs/5.3/getting-started/rtl/) | النسخة الرسمية RTL من Bootstrap 5، بديل مباشر للنسخة الإنجليزية. | `عربي` `عالمي` `مجاني` `كود` |
| [MUI — RTL](https://mui.com/material-ui/customization/right-to-left/) | دعم Material UI للاتجاه عبر stylis-plugin-rtl وإعداد الثيم. | `عربي` `عالمي` `مجاني` `كود` |
| [Ant Design — Direction](https://ant.design/docs/react/i18n) | تفعيل RTL في Ant Design عبر ConfigProvider. | `عربي` `عالمي` `مجاني` `كود` |
| [Mantine — RTL](https://mantine.dev/styles/rtl/) | DirectionProvider ودعم كامل لمكونات Mantine. | `عربي` `عالمي` `مجاني` `كود` |
| [Chakra UI v2 — RTL](https://v2.chakra-ui.com/docs/styled-system/rtl-support) | طريقة دعم RTL في Chakra v2 عبر stylis-plugin-rtl. | `عربي` `عالمي` `مجاني` `كود` |
| [Vuetify — RTL](https://vuetifyjs.com/en/features/rtl/) | تفعيل RTL في Vuetify عبر اللغة أو إعداد الاتجاه. | `عربي` `عالمي` `مجاني` `كود` |
| [shadcn/ui — RTL](https://ui.shadcn.com/docs/rtl) | دليل دعم الاتجاه في مكونات shadcn المبنية على Radix. | `عربي` `عالمي` `مجاني` `كود` |
| [RTL Styling 101](https://rtlstyling.com/) | مرجع عملي شامل لأنماط RTL والخصائص المنطقية في CSS. | `عربي` `مجاني` |
| [RTLCSS](https://rtlcss.com/) | أداة تحويل CSS من LTR إلى RTL آليًا، مع دعم القيم والصور. | `عربي` `مجاني` `كود` |
| [Tailwind — RTL](https://tailwindcss.com/docs/hover-focus-and-other-states#rtl-support) | متغيرات rtl: وltr: مع الخصائص المنطقية ms/me/ps/pe. | `عربي` `عالمي` `مجاني` `كود` |
| [Karoon RTL Kit](https://www.figma.com/community/file/1698394041960849933) | كيت Figma عربي/فارسي/إنجليزي: 17 مكونًا و10 قوالب وLucide كاملة. | `عربي` `مجاني` `Figma` |
| [Wajha](https://www.figma.com/community/file/1690813016952651844) | قالب موقع شركات عربي RTL مبني على نظام تصميم ومتغيرات جاهزة. | `عربي` `مجاني` `Figma` |
| [Flip UI](https://www.figma.com/community/file/1547247832612935088) | كيت Figma مجاني يدعم RTL وLTR بـ500+ مكون و800+ متغير. | `عربي` `مجاني` `Figma` |
| [Untitled UI](https://www.untitledui.com/) | أكبر كيت Figma مجاني، وأساس جيد للتوطين العربي. | `عالمي` `مجاني جزئيًا` `Figma` |
| [shadcn/ui](https://ui.shadcn.com/) | مكونات قابلة للنسخ مبنية على Radix وTailwind، تتحكم في كودها بالكامل. | `عالمي` `مجاني` `كود` |
| [DaisyUI](https://daisyui.com/) | مكونات Tailwind جاهزة بأسماء دلالية وشروط عرض متعددة. | `عالمي` `مجاني` `كود` |
| [Preline UI](https://preline.co/) | مكونات Tailwind مفتوحة مع أمثلة جاهزة. | `عالمي` `مجاني` `كود` |

[↑ الأعلى](#top)

<a id="templates"></a>

## قوالب ومكونات جاهزة · 8

قوالب مواقع ومكونات واجهة قابلة للتعديل.

| المورد | الوصف | الوسوم |
|---|---|---|
| [HTML5 UP](https://html5up.net/) | قوالب HTML/CSS متجاوبة مجانية بترخيص CC BY. | `عالمي` `مجاني` |
| [Start Bootstrap](https://startbootstrap.com/) | قوالب ومظلات Bootstrap مجانية للمواقع والمدونات. | `عالمي` `مجاني` |
| [Cruip](https://cruip.com/) | قوالب Tailwind مجانية للمنتجات والشركات. | `عالمي` `مجاني` |
| [TemplateMo](https://templatemo.com/) | مئات القوالب المجانية بتصنيفات متنوعة. | `عالمي` `مجاني` |
| [Free Frontend](https://freefrontend.com/) | أكواد ومكونات HTML/CSS/JS جاهزة للنسخ. | `عالمي` `مجاني` |
| [21st.dev](https://21st.dev/) | مكونات React/Tailwind عصرية من المجتمع. | `عالمي` `مجاني` `كود` |
| [Aceternity UI](https://ui.aceternity.com/) | مكونات React حركية بتأثيرات بصرية حديثة. | `عالمي` `مجاني` `كود` |
| [Magic UI](https://magicui.design/) | مكونات وحركات Tailwind جاهزة للمنتجات. | `عالمي` `مجاني` `كود` |

[↑ الأعلى](#top)

<a id="tools"></a>

## أدوات التصميم · 12

محررات وتوليدات بصرية تعمل في المتصفح.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Figma](https://www.figma.com/) | محرر التصميم التعاوني الأشهر، مع مجتمع ملفات ضخم. | `عالمي` `مجاني جزئيًا` `أداة` |
| [Penpot](https://penpot.app/) | بديل مفتوح المصدر لـ Figma يعمل في المتصفح. | `عالمي` `مجاني` `كود` `أداة` |
| [Kite](https://kite.new/) | محرر تصميم يتشاركه فريقك ووكلاء الذكاء الاصطناعي عبر MCP مستضاف، بطبقات قابلة للتحرير وخطة مجانية. | `عالمي` `مجاني جزئيًا` `أداة` |
| [Excalidraw](https://excalidraw.com/) | رسم مخططات وWireframes بأسلوب يدوي سريع. | `عالمي` `مجاني` `أداة` |
| [Canva](https://www.canva.com/) | تصميم سريع للسوشيال والمطبوعات، مع خطة مجانية. | `عالمي` `مجاني جزئيًا` `أداة` |
| [Photopea](https://www.photopea.com/) | بديل Photoshop في المتصفح يفتح PSD وAI. | `عالمي` `مجاني` `أداة` |
| [Haikei](https://haikei.app/) | توليد خلفيات SVG: موجات، بقع، أنماط، وتدرجات. | `عالمي` `مجاني` `أداة` |
| [Get Waves](https://getwaves.io/) | موجات SVG جاهزة للفواصل والأقسام. | `عالمي` `مجاني` `أداة` |
| [CSS Gradient](https://cssgradient.io/) | بناء تدرجات CSS بصريًا ونسخ الكود. | `عالمي` `مجاني` `أداة` |
| [Neumorphism](https://neumorphism.io/) | توليد ظلال Neumorphism جاهزة للنسخ. | `عالمي` `مجاني` `أداة` |
| [Shadows Brumm](https://shadows.brumm.af/) | توليد ظلال ناعمة متعددة الطبقات. | `عالمي` `مجاني` `أداة` |
| [CSS Grid Generator](https://cssgrid-generator.netlify.app/) | بناء شبكات CSS بسرعة مع كود جاهز. | `عالمي` `مجاني` `أداة` |

[↑ الأعلى](#top)

<a id="mockups"></a>

## الموكبات والعروض · 4

موكبات جاهزة لعرض التصاميم على الأجهزة والمطبوعات.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Mockup World](https://www.mockupworld.co/) | مكتبة كبيرة من الموكبات المجانية لكل الأجهزة. | `عالمي` `مجاني` |
| [Mockups Design](https://mockups-design.com/) | موكبات مجانية عالية الجودة للأجهزة والمطبوعات. | `عالمي` `مجاني` |
| [Pixeden](https://www.pixeden.com/) | موكبات وأصول تصميم، مع مجموعة مجانية. | `عالمي` `مجاني جزئيًا` |
| [Figma Community](https://www.figma.com/community) | ملفات وموكبات وكيتات مجانية قابلة للنسخ والتعديل. | `عالمي` `مجاني` `Figma` |

[↑ الأعلى](#top)

<a id="inspiration"></a>

## الإلهام · 15

مواقع ومراجع لاستلهام الاتجاهات والتفاصيل.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Awwwards](https://www.awwwards.com/) | أفضل مواقع الويب من حيث التصميم والتجربة. | `عالمي` `مجاني` |
| [Behance — Arabic Typography](https://www.behance.net/search/projects?search=arabic%20typography) | أعمال طباعة وغرافيك عربية من مصممين حول العالم. | `عربي` `مجاني` |
| [Dribbble — Arab](https://dribbble.com/tags/arab) | تصاميم وواجهات عربية من مجتمع Dribbble. | `عربي` `مجاني` |
| [Godly](https://godly.website/) | أفضل تصميمات الويب الحديثة، منتقاة بعناية. | `عالمي` `مجاني` |
| [Land-book](https://land-book.com/) | مكتبة صفحات هبوط مصنفة حسب النمط والقطاع. | `عالمي` `مجاني` |
| [Lapa Ninja](https://www.lapa.ninja/) | قوالب وصفحات هبوط ملهمة مع تفاصيل التنفيذ. | `عالمي` `مجاني` |
| [Refero](https://refero.design/) | لقطات شاشة لمنتجات حقيقية، للبحث في أنماط الواجهات. | `عالمي` `مجاني جزئيًا` |
| [Mobbin](https://mobbin.com/) | مكتبة واجهات تطبيقات ومواقع، مع خطة مجانية. | `عالمي` `مجاني جزئيًا` |
| [SiteInspire](https://www.siteinspire.com/) | مواقع مصنفة حسب الأسلوب والنوع. | `عالمي` `مجاني` |
| [Httpster](https://httpster.net/) | مواقع ويب مميزة بتصنيفات بسيطة. | `عالمي` `مجاني` |
| [Navbar Gallery](https://navbar.gallery/) | معرض أنماط شريط التنقل من مواقع حقيقية. | `عالمي` `مجاني` |
| [Design Spells](https://designspells.com/) | تفاصيل تصميمية صغيرة تصنع فرقًا في التجربة. | `عالمي` `مجاني` |
| [Codrops](https://tympanus.net/codrops/) | دروس وأفكار واجهات وتأثيرات بكسوم. | `عالمي` `مجاني` `كود` |
| [Frontend Mentor](https://www.frontendmentor.io/) | تحديات بناء واجهات من تصاميم حقيقية. | `عالمي` `مجاني` |
| [SaaS Landing Page](https://saaslandingpage.com/) | أفضل أمثلة صفحات هبوط شركات SaaS. | `عالمي` `مجاني` |

[↑ الأعلى](#top)

<a id="optimize"></a>

## تحسين الأصول · 6

ضغط الصور وSVG وتقليل حجم الخطوط العربية.

| المورد | الوصف | الوسوم |
|---|---|---|
| [Squoosh](https://squoosh.app/) | ضغط الصور وتحويل الصيغ محليًا في المتصفح. | `عالمي` `مجاني` `أداة` |
| [TinyPNG](https://tinypng.com/) | ضغط PNG وJPEG بجودة عالية وواجهة بسيطة. | `عالمي` `مجاني` `أداة` |
| [SVGOMG](https://jakearchibald.github.io/svgomg/) | تحسين ملفات SVG وتقليل حجمها مع معاينة مباشرة. | `عالمي` `مجاني` `أداة` |
| [iLoveIMG](https://www.iloveimg.com/) | أدوات صور سريعة: ضغط، قص، تحويل، وتغيير حجم. | `عالمي` `مجاني` `أداة` |
| [Compressor.io](https://compressor.io/) | ضغط JPEG وPNG وGIF وSVG مع مقارنة النتيجة. | `عالمي` `مجاني` `أداة` |
| [Bulk Resize Photos](https://bulkresizephotos.com/) | تغيير حجم وضغط الصور دفعة واحدة داخل المتصفح. | `عالمي` `مجاني` `أداة` |

[↑ الأعلى](#top)

<a id="arabic-dev"></a>

## معالجة العربية للمطورين · 5

مكتبات وأدوات للتعامل مع النص العربي برمجيًا.

| المورد | الوصف | الوسوم |
|---|---|---|
| [CAMeL Tools](https://camel-tools.readthedocs.io/) | أدوات NLP عربية: تطبيع، تشكيل، لهجات، وتحليل صرفي. | `عربي` `مجاني` `كود` |
| [PyArabic](https://github.com/linuxscout/pyarabic) | معالجة النصوص العربية: تشكيل، أرقام، حروف، وترميز. | `عربي` `مجاني` `كود` |
| [Arabic Reshaper](https://github.com/mpcabd/python-arabic-reshaper) | تشكيل الحروف العربية للطباعة في بيئات لا تدعم الاتصال. | `عربي` `مجاني` `كود` |
| [CLDR](https://cldr.unicode.org/) | بيانات التوطين: الأرقام والتواريخ والجمع العربي. | `عربي` `مجاني` |
| [Mishkal](https://tahadz.com/mishkal) | تشكيل النصوص العربية آليًا قبل النشر أو التصميم. | `عربي` `مجاني` `أداة` |

[↑ الأعلى](#top)

<a id="standards"></a>

## معايير ومراجع · 6

مواصفات W3C وUnicode التي تحكم تخطيط العربية واتجاه النص.

| المورد | الوصف | الوسوم |
|---|---|---|
| [W3C — Arabic Layout Requirements](https://www.w3.org/TR/alreq/) | متطلبات تخطيط العربية والفارسية على الويب: الاتجاه، التشكيل، والفواصل. | `عربي` `عالمي` `مجاني` |
| [W3C — dir attribute](https://www.w3.org/International/questions/qa-html-dir/) | دليل عملي لاستخدام dir واتجاه النص في HTML. | `عربي` `عالمي` `مجاني` |
| [MDN — Logical Properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values) | الخصائص المنطقية في CSS التي تجعل التصميم يعمل في الاتجاهين. | `عربي` `عالمي` `مجاني` |
| [MDN — dir](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir) | مرجع سريع لسمة dir وقيمها على مستوى العنصر. | `عربي` `عالمي` `مجاني` |
| [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/) | مرجع سريع لمعايير إمكانية الوصول عند تصميم واجهات عربية. | `عالمي` `مجاني` |
| [Unicode UAX #9](https://www.unicode.org/reports/tr9/) | المواصفة الكاملة لخوارزمية الاتجاه ثنائي Bidi. | `عربي` `عالمي` `مجاني` |

[↑ الأعلى](#top)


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
