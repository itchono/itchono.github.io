# Website specification

## Product intent

A static, living academic CV and project hub. It should feel like a classic 1995 professor homepage modernized for accessibility and maintainability: personal, direct, text-first, and information-dense without looking like a job-seeking portfolio or marketing landing page.

## Design system

- One centered text column, maximum width `74ch`; responsive horizontal padding.
- System serif for prose and headings; system monospace for code, identifiers, and metadata.
- High contrast, plain background, plain horizontal rules, and classic link colors (`#0044aa` / `#551a8b`) in light mode.
- Light and dark themes follow `prefers-color-scheme` with CSS custom properties.
- Semantic landmarks and headings; ordinary document flow.
- No CSS frameworks, hero banners, drop-shadows, floating/sticky navigation, animations, or decorative card grids.

## Routes and content

Navigation order: **Home | Research | Teaching | Projects | CV | Contact**.

- `/`: short bio, affiliation, key links, and concise Recent/Active list.
- `/research`: publications parsed at build time from `src/data/publications.bib`; show available PDF/DOI/code links and a native `<details>` BibTeX disclosure for each entry. BibTeX should remain selectable/copyable without JavaScript.
- `/teaching`: course pages sourced from Markdown in `src/content/teaching/`; support syllabi, notes, and problem sets.
- `/projects`: academic projects sourced from `src/data/projects.json`; optional screenshots/videos via `media`, optional interactive demos via `demoComponent`. A separate secondary Personal Projects and Interests section may show explicitly curated `personal` entries and selected legacy miscellany; unclassified repositories stay hidden.
- `/cv`: structured HTML CV and a prominent `/cv.pdf` download link. The public PDF is a CV-only extract from the user-supplied AER306 application package; never publish its application letter page.
- `/contact`: TODO-backed email, Scholar, ORCID, GitHub, and Calendly links.

No biographical facts, publications, project details, affiliations, or dates should be invented. Empty content is preferable to plausible-looking fake content.

## Implementation constraints

- Astro static output.
- Shared semantic layout and one site-wide stylesheet at `src/styles/global.css`.
- Zero client-side JavaScript on standard pages. Any interactive demo code belongs strictly in `src/components/demos/` and is reachable only from the projects page that mounts it.
- Build-time math via `remark-math` and `rehype-katex`.
- BibTeX parsing is build-time only.
- GitHub metadata sync uses `scripts/sync_github.py`, preserving curated categories, titles, summaries, media, demo names, featured flags, and ordering. The original source PDFs and audit notes remain in ignored `ext_artifacts/`; only explicitly selected public assets belong under `public/`.

## Verification checklist

- `npm run build` succeeds and emits all six static routes.
- `npm run check` reports no project errors (or any remaining diagnostics are explained).
- Standard routes do not include client-side scripts.
- Desktop `1280x800` and mobile `390x844`: no horizontal overflow (`scrollWidth <= innerWidth`) on each route.
- Navigation is semantic and usable by keyboard; pages remain readable without JavaScript.
- Styles contain no animation, sticky/fixed navigation, framework imports, or drop-shadows.
