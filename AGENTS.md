# Project instructions

## Purpose and visual rules

This is a living academic CV and project hub, not a recruitment portfolio or marketing site. Keep it humble, text-first, high-contrast, and easy to maintain. Use a single centered column with `max-width: 74ch`, system serif body text, monospace for code/metadata, plain `<hr>` dividers, and classic link colors (`#0044aa` unvisited and `#551a8b` visited in light mode). Use CSS custom properties and `prefers-color-scheme` for a clean light/dark palette.

Do not add hero banners, cards-as-marketing, drop-shadows, floating/sticky navigation, animations, CSS frameworks, or unnecessary client-side interactivity. Preserve semantic HTML and keyboard access.

## Architecture rules

- Astro must remain in static output mode.
- Standard pages must ship zero client-side JavaScript. Do not add hydration directives or scripts to the shared layout or standard pages.
- Keep any interactive Canvas/JavaScript/WebAssembly demo implementation under `src/components/demos/`. Mount a demo only from the projects route that names it; do not make standard routes import demo code.
- Keep all site-wide styles in `src/styles/global.css`, using CSS custom properties.
- Math must be rendered at build time with `remark-math` and `rehype-katex`.
- Publications live in `src/data/publications.bib`, are parsed at build time, and expose selectable/copyable BibTeX in native `<details>` blocks.
- Project records live in `src/data/projects.json`. `scripts/sync_github.py` may populate GitHub metadata; preserve locally curated optional `media` and `demoComponent` fields when syncing.
- Teaching records are Markdown files in `src/content/teaching/`.
- The user supplies `public/cv.pdf`; do not generate or fabricate a CV PDF.

## Content integrity

Never invent the site owner's name, affiliation, contact information, publications, project details, course history, or dates. Keep explicit TODO markers until the owner supplies content. Do not put credentials, private tokens, or personal contact data in source control without authorization.

## Verification

Before declaring a change complete:

1. Run `npm run build` and resolve build errors.
2. Run `npm run check` when practical.
3. Inspect the built HTML for all six routes and ensure ordinary pages contain no client-side script bundles.
4. Check rendered pages at desktop `1280x800` and mobile `390x844` for horizontal overflow. If using a browser test, assert `document.documentElement.scrollWidth <= window.innerWidth` at both viewports for every route.
5. Confirm the page remains one column, readable without JavaScript, and respects reduced visual complexity (no motion or decorative framework UI).
