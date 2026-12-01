<a id="top"></a>

<p align="center"><img src="assets/logo.svg" width="76" height="76" alt=""></p>

<h1 align="center">Awesome Arabic Design</h1>

<p align="center"><strong>A curated list of design resources — Arabic-first, with automatically verified links.</strong></p>

<p align="center">
  <a href="README.md">العربية</a> ·
  <a href="https://almahers.github.io/awesome-arabic-design/">Website</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="reports/link-report.md">Link report</a>
</p>

<p align="center"><a href="https://github.com/almahers/awesome-arabic-design"><img src="https://img.shields.io/badge/awesome-arabic--design-0E6B5C?style=flat-square" alt="Awesome list"></a>
<a href="reports/link-report.json"><img src="https://img.shields.io/badge/links-163-0E6B5C?style=flat-square" alt="163 links"></a>
<a href=".github/workflows/link-check.yml"><img src="https://img.shields.io/badge/checked-weekly-0E6B5C?style=flat-square" alt="checked weekly"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2563EB?style=flat-square" alt="MIT license"></a></p>

**163 resources** across **14 sections**. Last automated check: **29 November 2026** — **0 broken** · **18 blocked** · **1 unreachable** · [link report](reports/link-report.md).

<p align="center"><a href="https://almahers.github.io/awesome-arabic-design/"><img src="assets/site-preview.png" alt="A screenshot of the Awesome Arabic Design website" width="920"></a></p>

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

## Quick guide: Arabic on the web

### 1. Direction and language

```<html lang="ar" dir="rtl">
```

`dir="rtl"` flips layout and text direction; `lang="ar"` tells the browser which language it is handling. Do not replace `dir` with `text-align: right`.

### 2. Use logical properties

```.card {
  margin-inline-start: 1rem;
  padding-inline: 1.25rem;
  border-inline-end: 1px solid var(--line);
}
```

`margin-left` stays on the left in RTL. `margin-inline-start` follows the reading direction.

### 3. Numbers and currency

- `ar-SA` may render Eastern Arabic digits (٠١٢٣); use `ar-SA-u-nu-latn` for `0123`.
- Use `Intl.NumberFormat` instead of hand-formatting currency.

```new Intl.NumberFormat('ar-SA', {
  style: 'currency',
  currency: 'SAR'
}).format(1250)
```

### 4. Mixed-direction text

```<p>Call <bdi>+966 55 000 0000</bdi> or email <bdi>info@example.com</bdi></p>
```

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


## Contents

1. [Arabic Fonts](#fonts) · 19
2. [Typography & Type Tools](#type-tools) · 14
3. [Colors & Contrast](#colors) · 14
4. [Icons](#icons) · 15
5. [Stock Media](#media) · 16
6. [Illustrations & 3D](#illustrations) · 13
7. [RTL UI & Libraries](#ui) · 17
8. [Templates & Components](#templates) · 8
9. [Design Tools](#tools) · 12
10. [Mockups](#mockups) · 4
11. [Inspiration](#inspiration) · 15
12. [Optimization](#optimize) · 6
13. [Arabic for Developers](#arabic-dev) · 5
14. [Standards & Specs](#standards) · 6

<a id="fonts"></a>

## Arabic Fonts · 19

Open and commercial Arabic typefaces, from traditional Naskh to modern UI families.

| Resource | Description | Tags |
|---|---|---|
| [Google Fonts — Arabic](https://fonts.google.com/?script=Arab) | Google's font library filtered to Arabic — 58 open-source families. | `Arabic` `Free` `Fonts` |
| [خطوط مجمع الملك فهد](https://fonts.qurancomplex.gov.sa/fonts) | Quran Complex fonts: Uthmanic script, Naskh, Kufi and screen-optimised faces. | `Arabic` `Free` `Fonts` |
| [Amiri](https://github.com/aliftype/amiri) | An open Naskh revival for books and long-form text, with excellent print quality. | `Arabic` `Free` `Code` `Fonts` |
| [Noto Arabic](https://github.com/notofonts/arabic) | Google's Noto Sans, Kufi and Naskh Arabic families with broad symbol coverage. | `Arabic` `Free` `Code` `Fonts` |
| [IBM Plex Sans Arabic](https://github.com/IBM/plex) | IBM's bilingual Arabic/Latin UI family, designed for screens. | `Arabic` `Free` `Code` `Fonts` |
| [Cairo](https://fonts.google.com/specimen/Cairo) | A popular modern sans for interfaces, with multiple weights and Latin support. | `Arabic` `Free` `Fonts` |
| [Tajawal](https://github.com/googlefonts/tajawal) | A geometric Arabic/Latin family by Boutros, built for headings and UI. | `Arabic` `Free` `Code` `Fonts` |
| [Almarai](https://fonts.google.com/specimen/Almarai) | A clean Boutros UI face that stays legible at small sizes. | `Arabic` `Free` `Fonts` |
| [Rubik](https://fonts.google.com/specimen/Rubik) | A versatile sans covering Arabic and Latin — strong for headlines and UI. | `Arabic` `Free` `Fonts` |
| [Readex Pro](https://fonts.google.com/specimen/Readex+Pro) | A variable Arabic/Latin family tuned for long-form reading. | `Arabic` `Free` `Fonts` |
| [Scheherazade New](https://software.sil.org/scheherazade/) | SIL's traditional Naskh with rare Arabic letters and full vocalisation. | `Arabic` `Free` `Fonts` |
| [El Messiri](https://github.com/Gue3bara/El-Messiri) | A curvy Arabic display face for headlines and brand identities. | `Arabic` `Free` `Code` `Fonts` |
| [Aref Ruqaa](https://fonts.google.com/specimen/Aref+Ruqaa) | A Ruqaa-style display face with a hand-drawn feel. | `Arabic` `Free` `Fonts` |
| [Reem Kufi](https://fonts.google.com/specimen/Reem+Kufi) | A modern geometric Kufi for headlines and logos. | `Arabic` `Free` `Fonts` |
| [Vazirmatn](https://github.com/rastikerdar/vazirmatn) | A variable Arabic/Persian UI family, comfortable for long text. | `Arabic` `Free` `Code` `Fonts` |
| [Fontsource](https://fontsource.org/) | Self-host open fonts via npm, including Arabic subsets. | `Global` `Free` `Code` `Fonts` |
| [29LT](https://29lt.com/) | A contemporary Arabic type foundry; commercial faces with free trials. | `Arabic` `Paid` `Fonts` |
| [TPTQ Arabic](https://www.tptq-arabic.com/) | A high-craft contemporary Arabic type foundry. | `Arabic` `Paid` `Fonts` |
| [Khatt Foundation](https://khtt.org/) | Research, projects and initiatives on Arabic typography and type design. | `Arabic` `Free` `Fonts` |

[↑ Back to top](#top)

<a id="type-tools"></a>

## Typography & Type Tools · 14

Inspect, subset and test fonts, and generate Arabic placeholder copy.

| Resource | Description | Tags |
|---|---|---|
| [Fontdrop](https://fontdrop.info/) | Inspect a font's tables, glyphs and OpenType features — useful for Arabic shaping. | `Global` `Free` `Tool` |
| [Wudooh](https://wudooh.app/) | A browser extension that improves Arabic text clarity on thin-font sites. | `Arabic` `Free` `Tool` |
| [FontForge](https://fontforge.org/) | An open-source editor for drawing and producing fonts. | `Global` `Free` `Code` |
| [FontTools](https://github.com/fonttools/fonttools) | A Python library for editing, subsetting and inspecting fonts. | `Global` `Free` `Code` |
| [glyphhanger](https://github.com/filamentgroup/glyphhanger) | Extract the characters a site actually uses and subset fonts accordingly. | `Global` `Free` `Code` |
| [subfont](https://github.com/Munter/subfont) | Automatic per-page font subsetting; useful for heavy Arabic families. | `Global` `Free` `Code` |
| [Font Flipper](https://fontflipper.com/) | Preview hundreds of Google Fonts on your own design before downloading. | `Global` `Free` `Tool` |
| [Fontjoy](https://fontjoy.com/) | Generate font pairings (Latin); a starting point, not an Arabic pairing tool. | `Global` `Free` `Tool` |
| [Fontpair](https://fontpair.co/) | Curated Google Font pairings with live examples (Latin). | `Global` `Free` `Tool` |
| [Typescale](https://typescale.com/) | Build a type scale and spacing system for your site. | `Global` `Free` `Tool` |
| [Google Fonts Knowledge](https://fonts.google.com/knowledge) | Typography guides and articles, including Arabic script material. | `Global` `Free` |
| [Aripsum](https://github.com/housamz/aripsum) | Generate random Arabic placeholder text instead of Latin Lorem Ipsum. | `Arabic` `Free` `Code` |
| [Arabic Keyboard](https://arabic-keyboard.org/) | An online Arabic keyboard for quick typing and copying. | `Arabic` `Free` `Tool` |
| [Yamli](https://yamli.com/) | Type Arabic in Latin letters (Arabizi) and convert it instantly. | `Arabic` `Free` `Tool` |

[↑ Back to top](#top)

<a id="colors"></a>

## Colors & Contrast · 14

Palettes, gradients and contrast checkers.

| Resource | Description | Tags |
|---|---|---|
| [Coolors](https://coolors.co/) | A fast palette generator with locking, shades and multiple export formats. | `Global` `Free` |
| [Color Hunt](https://colorhunt.co/) | Thousands of hand-picked palettes, sorted by trend. | `Global` `Free` |
| [Happy Hues](https://www.happyhues.co/) | Ready palettes shown in a real page context, not just swatches. | `Global` `Free` |
| [Realtime Colors](https://realtimecolors.com/) | Try colours and fonts on a full page before writing CSS. | `Global` `Free` `Tool` |
| [Radix Colors](https://www.radix-ui.com/colors) | Accessible colour scales with light/dark steps and alpha variants. | `Global` `Free` `Code` |
| [Open Color](https://yeun.github.io/open-color/) | A small, harmonious open-source colour palette for variables. | `Global` `Free` `Code` |
| [UI Colors](https://uicolors.app/create) | Generate full Tailwind colour scales from any base colour. | `Global` `Free` `Tool` |
| [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | Check text/background contrast against WCAG thresholds. | `Global` `Free` `Tool` |
| [Who Can Use](https://www.whocanuse.com/) | See how a colour pair looks with different types of colour vision deficiency. | `Global` `Free` `Tool` |
| [Color Review](https://color.review/) | Visually test contrast and readability of colour pairs. | `Global` `Free` `Tool` |
| [WebGradients](https://webgradients.com/) | Ready-made CSS gradients you can copy. | `Global` `Free` |
| [Gradient Hunt](https://gradienthunt.com/) | Thousands of curated gradients with live previews. | `Global` `Free` |
| [uiGradients](https://uigradients.com/) | Gradients with CSS and Tailwind export. | `Global` `Free` |
| [Viz Palette](https://projects.susielu.com/viz-palette) | Test chart palettes for categorical and sequential readability. | `Global` `Free` `Tool` |

[↑ Back to top](#top)

<a id="icons"></a>

## Icons · 15

SVG icon systems, including Arabic and Islamic sets.

| Resource | Description | Tags |
|---|---|---|
| [Lucide](https://lucide.dev/) | Consistent open-source SVG icons for React, Vue and more. | `Global` `Free` `Code` |
| [Phosphor Icons](https://phosphoricons.com/) | 9000+ icons in six weights for product interfaces. | `Global` `Free` `Code` |
| [Heroicons](https://heroicons.com/) | SVG icons from the Tailwind team, in outline and solid styles. | `Global` `Free` `Code` |
| [Tabler Icons](https://tabler.io/icons) | 5000+ customisable grid icons, available as packages. | `Global` `Free` `Code` |
| [Remix Icon](https://remixicon.com/) | A neutral 24px icon system in line and fill styles. | `Global` `Free` `Code` |
| [Material Symbols](https://fonts.google.com/icons) | Google's variable icon font with weight and fill controls. | `Global` `Free` |
| [Iconify](https://iconify.design/) | One API and component set for thousands of icon collections. | `Global` `Free` `Code` |
| [Icônes](https://icones.js.org/) | A fast browser for Iconify sets with framework-ready copy. | `Global` `Free` `Tool` |
| [Iconoir](https://iconoir.com/) | 1500+ clean open-source line icons. | `Global` `Free` `Code` |
| [SVG Repo](https://www.svgrepo.com/) | Hundreds of thousands of SVGs under mixed licences — check each one. | `Global` `Free` |
| [Font Awesome](https://fontawesome.com/) | The best-known icon library; free and paid tiers. | `Global` `Freemium` |
| [Noun Project](https://thenounproject.com/) | Millions of community icons, free with attribution. | `Global` `Freemium` |
| [Salah Icons](https://salahicons.com/) | 345 Islamic SVG and 3D icons for prayer, Quran and Hajj (CC BY 4.0). | `Arabic` `Free` |
| [Islamicons](https://islamicons.org/en) | Open Islamic icons on a 24px grid for worship, Quran and finance. | `Arabic` `Free` |
| [Islamic Phrase Icons](https://github.com/owaisalhashimi/Islamic-Phrase-Icons) | Inline SVG icons for Islamic honorifics such as ﷺ. | `Arabic` `Free` `Code` |

[↑ Back to top](#top)

<a id="media"></a>

## Stock Media · 16

Free photos, video and sound, with entry points for Arab and Middle East content.

| Resource | Description | Tags |
|---|---|---|
| [Unsplash](https://unsplash.com/) | High-quality free photos under a permissive licence. | `Global` `Free` |
| [Pexels](https://www.pexels.com/) | Free photos and video under a permissive licence, with Arabic search. | `Global` `Free` |
| [Pixabay](https://pixabay.com/) | Free photos, video, vectors and sound effects. | `Global` `Free` |
| [Openverse](https://openverse.org/) | Search openly licensed media across Creative Commons sources. | `Global` `Free` `Tool` |
| [Wikimedia Commons](https://commons.wikimedia.org/) | Millions of free media files, including Islamic and Arab heritage. | `Global` `Free` |
| [The Met — Islamic Art](https://www.metmuseum.org/art/collection/search?department=14) | The Met's Islamic art collection; many works are public domain. | `Global` `Free` |
| [Pattern in Islamic Art](https://patterninislamicart.com/) | An archive of 5000+ Islamic pattern and ornament images. | `Arabic` `Free` |
| [Smithsonian Open Access](https://www.si.edu/openaccess) | Millions of CC0 images and assets from the Smithsonian. | `Global` `Free` |
| [Library of Congress — Free to Use](https://www.loc.gov/free-to-use/) | Free-to-use image sets from the Library of Congress. | `Global` `Free` |
| [Burst](https://burst.shopify.com/) | Free product and ecommerce photography by Shopify. | `Global` `Free` |
| [Kaboompics](https://kaboompics.com/) | Free photos with matching colour palettes. | `Global` `Free` |
| [Coverr](https://coverr.co/) | Free background videos for websites. | `Global` `Free` |
| [Mixkit](https://mixkit.co/) | Free stock video, music and sound effects. | `Global` `Free` |
| [Freesound](https://freesound.org/) | A library of openly licensed sound effects. | `Global` `Free` |
| [Unsplash — Saudi Arabia](https://unsplash.com/s/photos/saudi-arabia) | Saudi Arabia photo collection: cities, desert, heritage, daily life. | `Arabic` `Free` |
| [Pexels — Middle East](https://www.pexels.com/search/middle%20east/) | Middle East photography on Pexels. | `Arabic` `Free` |

[↑ Back to top](#top)

<a id="illustrations"></a>

## Illustrations & 3D · 13

Customisable illustrations, characters and 3D scenes.

| Resource | Description | Tags |
|---|---|---|
| [unDraw](https://undraw.co/) | Colour-customisable open SVG illustrations for any idea. | `Global` `Free` |
| [Humaaans](https://www.humaaans.com/) | Mix-and-match character illustrations for Figma and Sketch. | `Global` `Free` |
| [Open Peeps](https://www.openpeeps.com/) | Hand-drawn character library you can remix. | `Global` `Free` |
| [Open Doodles](https://www.opendoodles.com/) | Free sketchy doodle illustrations. | `Global` `Free` |
| [DrawKit](https://www.drawkit.com/) | Illustrations and icons for products and startups, with a free tier. | `Global` `Freemium` |
| [Blush](https://blush.design/) | Build custom illustration scenes from artist libraries, with a free tier. | `Global` `Freemium` |
| [Storyset](https://storyset.com/) | Customisable illustrations with animation and colour options. | `Global` `Freemium` |
| [IRA Design](https://iradesign.io/) | Generate gradient illustrations and export them. | `Global` `Free` |
| [Popsy](https://popsy.co/) | Modern illustrations for businesses and websites. | `Global` `Free` |
| [3D Icons](https://3dicons.co/) | High-quality free 3D icons for products. | `Global` `Free` |
| [Shapefest](https://shapefest.com/) | Thousands of 3D shapes and ready-made assets. | `Global` `Free` |
| [Spline](https://spline.design/) | Design interactive 3D scenes and export them for the web; free tier. | `Global` `Freemium` |
| [Illlustrations](https://illlustrations.co/) | 100 open vector illustrations in one consistent style. | `Global` `Free` |

[↑ Back to top](#top)

<a id="ui"></a>

## RTL UI & Libraries · 17

RTL support for major frameworks, plus ready-made Arabic Figma kits.

| Resource | Description | Tags |
|---|---|---|
| [Bootstrap — RTL](https://getbootstrap.com/docs/5.3/getting-started/rtl/) | The official RTL build of Bootstrap 5 — a direct swap for the LTR CSS. | `Arabic` `Global` `Free` `Code` |
| [MUI — RTL](https://mui.com/material-ui/customization/right-to-left/) | Material UI's RTL guide using stylis-plugin-rtl and theme direction. | `Arabic` `Global` `Free` `Code` |
| [Ant Design — Direction](https://ant.design/docs/react/i18n) | Enable RTL in Ant Design through ConfigProvider. | `Arabic` `Global` `Free` `Code` |
| [Mantine — RTL](https://mantine.dev/styles/rtl/) | DirectionProvider and first-class RTL support across components. | `Arabic` `Global` `Free` `Code` |
| [Chakra UI v2 — RTL](https://v2.chakra-ui.com/docs/styled-system/rtl-support) | RTL setup for Chakra v2 with stylis-plugin-rtl. | `Arabic` `Global` `Free` `Code` |
| [Vuetify — RTL](https://vuetifyjs.com/en/features/rtl/) | Enable RTL in Vuetify through locale or direction settings. | `Arabic` `Global` `Free` `Code` |
| [shadcn/ui — RTL](https://ui.shadcn.com/docs/rtl) | Direction handling for shadcn components built on Radix. | `Arabic` `Global` `Free` `Code` |
| [RTL Styling 101](https://rtlstyling.com/) | A practical guide to RTL layouts and CSS logical properties. | `Arabic` `Free` |
| [RTLCSS](https://rtlcss.com/) | Convert LTR CSS to RTL automatically, including values and images. | `Arabic` `Free` `Code` |
| [Tailwind — RTL](https://tailwindcss.com/docs/hover-focus-and-other-states#rtl-support) | Use rtl:/ltr: variants with logical ms/me/ps/pe utilities. | `Arabic` `Global` `Free` `Code` |
| [Karoon RTL Kit](https://www.figma.com/community/file/1698394041960849933) | A Figma kit for Arabic/Persian/English: 17 components and 10 templates. | `Arabic` `Free` `Figma` |
| [Wajha](https://www.figma.com/community/file/1690813016952651844) | An Arabic RTL corporate site template built on a token-based system. | `Arabic` `Free` `Figma` |
| [Flip UI](https://www.figma.com/community/file/1547247832612935088) | A free Figma kit with 500+ components and full RTL/LTR support. | `Arabic` `Free` `Figma` |
| [Untitled UI](https://www.untitledui.com/) | The largest free Figma UI kit; a solid base for localisation. | `Global` `Freemium` `Figma` |
| [shadcn/ui](https://ui.shadcn.com/) | Copy-in React components built on Radix and Tailwind. | `Global` `Free` `Code` |
| [DaisyUI](https://daisyui.com/) | Tailwind components with semantic class names and themes. | `Global` `Free` `Code` |
| [Preline UI](https://preline.co/) | Open Tailwind components with ready-made examples. | `Global` `Free` `Code` |

[↑ Back to top](#top)

<a id="templates"></a>

## Templates & Components · 8

Editable website templates and UI components.

| Resource | Description | Tags |
|---|---|---|
| [HTML5 UP](https://html5up.net/) | Free responsive HTML/CSS templates under CC BY. | `Global` `Free` |
| [Start Bootstrap](https://startbootstrap.com/) | Free Bootstrap templates and themes for sites and blogs. | `Global` `Free` |
| [Cruip](https://cruip.com/) | Free Tailwind templates for products and startups. | `Global` `Free` |
| [TemplateMo](https://templatemo.com/) | Hundreds of free website templates across categories. | `Global` `Free` |
| [Free Frontend](https://freefrontend.com/) | Ready-to-copy HTML/CSS/JS snippets and components. | `Global` `Free` |
| [21st.dev](https://21st.dev/) | Modern React/Tailwind components from the community. | `Global` `Free` `Code` |
| [Aceternity UI](https://ui.aceternity.com/) | Animated React components with striking visual effects. | `Global` `Free` `Code` |
| [Magic UI](https://magicui.design/) | Tailwind components and animations for product pages. | `Global` `Free` `Code` |

[↑ Back to top](#top)

<a id="tools"></a>

## Design Tools · 12

Editors and visual generators that run in the browser.

| Resource | Description | Tags |
|---|---|---|
| [Figma](https://www.figma.com/) | The collaborative design standard, with a huge community file library. | `Global` `Freemium` `Tool` |
| [Penpot](https://penpot.app/) | An open-source Figma alternative that runs in the browser. | `Global` `Free` `Code` `Tool` |
| [Kite](https://kite.new/) | Design editor your team and AI agents share via hosted MCP, with real editable layers and a free plan. | `Global` `Freemium` `Tool` |
| [Excalidraw](https://excalidraw.com/) | Fast hand-drawn diagrams and wireframes. | `Global` `Free` `Tool` |
| [Canva](https://www.canva.com/) | Quick design for social and print, with a free tier. | `Global` `Freemium` `Tool` |
| [Photopea](https://www.photopea.com/) | A browser Photoshop alternative that opens PSD and AI files. | `Global` `Free` `Tool` |
| [Haikei](https://haikei.app/) | Generate SVG backgrounds: waves, blobs, patterns and gradients. | `Global` `Free` `Tool` |
| [Get Waves](https://getwaves.io/) | Ready SVG wave dividers for sections. | `Global` `Free` `Tool` |
| [CSS Gradient](https://cssgradient.io/) | Build CSS gradients visually and copy the code. | `Global` `Free` `Tool` |
| [Neumorphism](https://neumorphism.io/) | Generate soft neumorphic shadows. | `Global` `Free` `Tool` |
| [Shadows Brumm](https://shadows.brumm.af/) | Generate layered, natural-looking shadows. | `Global` `Free` `Tool` |
| [CSS Grid Generator](https://cssgrid-generator.netlify.app/) | Build CSS grids quickly with copyable code. | `Global` `Free` `Tool` |

[↑ Back to top](#top)

<a id="mockups"></a>

## Mockups · 4

Device and print mockups for presenting designs.

| Resource | Description | Tags |
|---|---|---|
| [Mockup World](https://www.mockupworld.co/) | A large library of free device and print mockups. | `Global` `Free` |
| [Mockups Design](https://mockups-design.com/) | High-quality free mockups for devices and print. | `Global` `Free` |
| [Pixeden](https://www.pixeden.com/) | Mockups and design assets, with a free section. | `Global` `Freemium` |
| [Figma Community](https://www.figma.com/community) | Free, remixable design files, mockups and kits. | `Global` `Free` `Figma` |

[↑ Back to top](#top)

<a id="inspiration"></a>

## Inspiration · 15

Galleries and references for trends and interaction details.

| Resource | Description | Tags |
|---|---|---|
| [Awwwards](https://www.awwwards.com/) | The best websites for design and experience. | `Global` `Free` |
| [Behance — Arabic Typography](https://www.behance.net/search/projects?search=arabic%20typography) | Arabic type and graphic work from designers worldwide. | `Arabic` `Free` |
| [Dribbble — Arab](https://dribbble.com/tags/arab) | Arabic interfaces and visual design on Dribbble. | `Arabic` `Free` |
| [Godly](https://godly.website/) | A curated feed of the best modern web design. | `Global` `Free` |
| [Land-book](https://land-book.com/) | A gallery of landing pages by style and industry. | `Global` `Free` |
| [Lapa Ninja](https://www.lapa.ninja/) | Landing page inspiration with implementation details. | `Global` `Free` |
| [Refero](https://refero.design/) | Screenshots of real products for interface research. | `Global` `Freemium` |
| [Mobbin](https://mobbin.com/) | A library of app and web UI patterns, with a free tier. | `Global` `Freemium` |
| [SiteInspire](https://www.siteinspire.com/) | Websites filtered by style and type. | `Global` `Free` |
| [Httpster](https://httpster.net/) | A curated showcase of well-designed websites. | `Global` `Free` |
| [Navbar Gallery](https://navbar.gallery/) | Real-world navigation bar patterns. | `Global` `Free` |
| [Design Spells](https://designspells.com/) | Small interaction details that make products feel right. | `Global` `Free` |
| [Codrops](https://tympanus.net/codrops/) | Front-end tutorials, UI ideas and effects. | `Global` `Free` `Code` |
| [Frontend Mentor](https://www.frontendmentor.io/) | Build real designs as front-end challenges. | `Global` `Free` |
| [SaaS Landing Page](https://saaslandingpage.com/) | The best SaaS landing page examples. | `Global` `Free` |

[↑ Back to top](#top)

<a id="optimize"></a>

## Optimization · 6

Compress images and SVG, and cut Arabic font weight.

| Resource | Description | Tags |
|---|---|---|
| [Squoosh](https://squoosh.app/) | Compress and convert images locally in the browser. | `Global` `Free` `Tool` |
| [TinyPNG](https://tinypng.com/) | High-quality PNG and JPEG compression with a simple UI. | `Global` `Free` `Tool` |
| [SVGOMG](https://jakearchibald.github.io/svgomg/) | Optimise SVGs and compare the result live. | `Global` `Free` `Tool` |
| [iLoveIMG](https://www.iloveimg.com/) | Quick image tools: compress, crop, convert and resize. | `Global` `Free` `Tool` |
| [Compressor.io](https://compressor.io/) | Compress JPEG, PNG, GIF and SVG with before/after comparison. | `Global` `Free` `Tool` |
| [Bulk Resize Photos](https://bulkresizephotos.com/) | Bulk resize and compress images in the browser. | `Global` `Free` `Tool` |

[↑ Back to top](#top)

<a id="arabic-dev"></a>

## Arabic for Developers · 5

Libraries for processing Arabic text in code.

| Resource | Description | Tags |
|---|---|---|
| [CAMeL Tools](https://camel-tools.readthedocs.io/) | Arabic NLP: normalisation, diacritisation, dialects and morphology. | `Arabic` `Free` `Code` |
| [PyArabic](https://github.com/linuxscout/pyarabic) | Arabic text utilities: diacritics, numbers, letters and encoding. | `Arabic` `Free` `Code` |
| [Arabic Reshaper](https://github.com/mpcabd/python-arabic-reshaper) | Shape Arabic letters for environments that do not join them. | `Arabic` `Free` `Code` |
| [CLDR](https://cldr.unicode.org/) | Unicode locale data: Arabic numbers, dates and plural rules. | `Arabic` `Free` |
| [Mishkal](https://tahadz.com/mishkal) | Automatic Arabic diacritisation before publishing or design. | `Arabic` `Free` `Tool` |

[↑ Back to top](#top)

<a id="standards"></a>

## Standards & Specs · 6

W3C and Unicode specifications for Arabic layout and direction.

| Resource | Description | Tags |
|---|---|---|
| [W3C — Arabic Layout Requirements](https://www.w3.org/TR/alreq/) | Arabic and Persian layout requirements for the web: direction, shaping, breaks. | `Arabic` `Global` `Free` |
| [W3C — dir attribute](https://www.w3.org/International/questions/qa-html-dir/) | A practical guide to dir and text direction in HTML. | `Arabic` `Global` `Free` |
| [MDN — Logical Properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values) | CSS logical properties that make layouts work in both directions. | `Arabic` `Global` `Free` |
| [MDN — dir](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir) | A quick reference for the dir attribute and its values. | `Arabic` `Global` `Free` |
| [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/) | Accessibility requirements for designing Arabic interfaces. | `Global` `Free` |
| [Unicode UAX #9](https://www.unicode.org/reports/tr9/) | The full specification of the Unicode bidirectional algorithm. | `Arabic` `Global` `Free` |

[↑ Back to top](#top)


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
