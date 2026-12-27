# Project instructions

## Purpose and visual rules

This is a living academic CV and project hub, not a recruitment portfolio or marketing site. Keep it humble, text-first, high-contrast, and easy to maintain. Use a single centered column with `max-width: 74ch`, system serif body text, monospace for code/metadata, plain `<hr>` dividers, and classic link colors (`#0044aa` unvisited and `#551a8b` visited in light mode). Use CSS custom properties and `prefers-color-scheme` for a clean light/dark palette.

Do not add hero banners, cards-as-marketing, drop-shadows, floating/sticky navigation, animations, CSS frameworks, or unnecessary client-side interactivity. Preserve semantic HTML and keyboard access.

## Architecture rules

- Astro must remain in static output mode.
- Standard pages must ship zero client-side JavaScript. Do not add hydration directives or scripts to the shared layout or standard pages.
- Keep interactive Canvas/JavaScript/WebAssembly demos and tools under `src/components/demos/`. Mount project demos only from `/projects/`; the dedicated `/misc/` sub-site may import its own tools. Do not let demo code enter the shared layout or the six standard academic routes.
- Keep all site-wide styles in `src/styles/global.css`, using CSS custom properties. The secondary `/misc/` page may have its own theme via scoped CSS variables in this same file.
- Math must be rendered at build time with `remark-math` and `rehype-katex`.
- Publications live in `src/data/publications.bib`, are parsed at build time, and expose selectable/copyable BibTeX in native `<details>` blocks.
- Project records live in `src/data/projects.json`. The Projects page currently renders `coursework`, `professional`, and `academic` sections; personal projects may use `category: "personal"` when/if that section is restored. Unclassified GitHub repositories stay hidden. Repository URLs are optional for curated projects without public source repositories. `scripts/sync_github.py` preserves curated `title`, `summary`, `media`, `document`, `demoComponent`, `category`, `featured`, and `order` fields, plus categorized local-only projects.
- Teaching records are Markdown files in `src/content/teaching/`.
- The footer's “Last edited” date is computed at build time from Git history and dirty source-file mtimes, with a source-file mtime fallback when Git metadata is unavailable. Do not add a browser script for it.
- `public/cv.pdf` is the CV-only extract (pages 2–5) from the user-supplied AER306 application package; never publish the application letter page.
- `ext_artifacts/` contains development-only source PDFs and notes. It is ignored by Git and must never be staged. Only the user's explicitly selected, renamed public copies under `public/` may be versioned.

## Content integrity

Never invent the site owner's name, affiliation, contact information, publications, project details, course history, or dates. Keep explicit TODO markers until the owner supplies content. Do not put credentials, private tokens, or personal contact data in source control without authorization.

## Verification

Before declaring a change complete:

1. Run `npm run build` and resolve build errors.
2. Run `npm run check` when practical.
3. Inspect the built HTML for the six academic routes and ensure they contain no client-side script bundles. `/misc/` is the explicit exception and may load its own isolated tools.
4. Check rendered pages at desktop `1280x800` and mobile `390x844` for horizontal overflow. If using a browser test, assert `document.documentElement.scrollWidth <= window.innerWidth` at both viewports for every route.
5. Confirm the page remains one column, readable without JavaScript, and respects reduced visual complexity (no motion or decorative framework UI).
