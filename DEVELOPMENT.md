# Development handoff and beginner's guide

**Snapshot date:** 2026-12-27

**Purpose:** Quick orientation for returning to this website later.

## 1. The project in one minute

This is Mingde Yin's static Astro academic website. It has six academic routes (`/`, `/research/`, `/teaching/`, `/projects/`, `/cv/`, `/contact/`) and a deliberately separate personal sub-site at `/misc/`.

The main site takes cues from old professor homepages: a narrow serif-text column, blue links, plain rules, a dense but readable list structure, and a small portrait/photo gallery. `/misc/` is more playful and uses a warmer paper color. The small “Personal: Miscellany” link in the header goes there; `/misc/` has a “Back to the academic site” link.

Astro builds the site to static HTML. The six academic routes ship no browser JavaScript. The only current client-side script is for the compliment generator and cipher on `/misc/`, implemented in `src/components/demos/MiscPlayground.astro`.

## 2. Current checkpoint and Git state

- Baseline commit: `e5f2e1d` — `Candidate 1: complete academic website`.
- Annotated tag: `candidate-1` (tag message: `Candidate 1`). Git does not allow spaces in tag names, so the tag's name uses a hyphen.
- The professor-inspired changes and `/misc/` work are committed locally in `90e40e1` — `significant content and style changes`; `candidate-1` remains the earlier design baseline.
- The development repository remote `origin` is `https://github.com/itchono/website.git`; the intended production repository is `https://github.com/itchono/itchono.github.io.git`. Do not confuse the two remotes.
- Deployment commit `a225e60` (`Prepare GitHub Pages deployment`) was pushed to a newly created `main` branch on `itchono/itchono.github.io` on 2026-12-27. The existing `portfolio-site` and `react-stuff` branches were preserved.
- As of the last unauthenticated GitHub API check, the target repository's **default branch was still `portfolio-site`**. A git push cannot change the default-branch setting; change it in GitHub repository Settings → General → Default branch → `main`.
- The production workflow run was triggered by the push: <https://github.com/itchono/itchono.github.io/actions/runs/52068908365>. At the last status check, the build/upload steps had completed successfully and the full workflow was still marked in progress.
- Verify the repository's Pages deployment source in Settings → Pages. It must be set to **GitHub Actions** for `.github/workflows/deploy.yaml` (`withastro/action@v6` and `actions/deploy-pages@v5`) to publish the artifact. If the run fails because Pages is not configured, select GitHub Actions, then rerun the workflow from the Actions tab.
- `public/CNAME` contains `mingdey.in`; `astro.config.mjs` declares `site: 'https://mingdey.in'`; the generated `dist/CNAME` is correct. The apex domain resolves to GitHub Pages IPv4 addresses.
- `ext_artifacts/` is ignored and contains development-only source PDFs and private working notes. Do not stage that folder. The selected, intentionally published copies are under `public/`.
- Successful checks on 2026-12-27: `npm run check`; `npm run build` (seven static routes); root-relative built asset links resolve; build output contains CNAME and no bundled JS files (the `/misc/` script is inline in its own route).

### Current working tree

The deployment workflow, CNAME, README correction, and this handoff are committed in the current `main` history. Check `git status --short --ignored` before making further changes and keep `ext_artifacts/` ignored.

## 3. “Guide for dummies”: day-to-day commands

Run commands from the project directory:

```bash
cd /home/mingde/code/website
```

### Start the live-reload development site

```bash
npm run dev
```

Open <http://localhost:4321>. Stop it with `Ctrl+C`.

### Build and check before sharing changes

```bash
npm run check
npm run build
```

To preview the production build:

```bash
npm run preview
```

Astro uses port 4321 by default; if it is occupied, choose another port:

```bash
npm run preview -- --host 127.0.0.1 --port 4322
```

The local environment has headless Chromium available. Its last viewport check covered all seven routes at `1280x800` and `390x844`: no horizontal overflow. The six academic routes had zero script tags; `/misc/` had its one isolated script. The misc tools were also tested. These checks should be rerun after layout or content changes.

### See what will be committed

```bash
git status --short --ignored
git diff candidate-1 --stat
```

`ext_artifacts/` should show as ignored (`!!`), never staged. To commit reviewed Candidate 2 work:

```bash
git add -A
git diff --cached --stat
git commit -m "Tune professor-style site and add miscellany"
```

Optionally tag that point afterward:

```bash
git tag -a candidate-2 -m "Candidate 2"
```

Review the staged file list before committing, especially because PDFs under `public/` are intentionally published while originals under `ext_artifacts/` are not.

## 4. Where to edit content

- **Home / research interests / selected photographs / recent work:** `src/pages/index.astro`
- **Publications:** `src/data/publications.bib`. Add verified BibTeX entries here; PDF/DOI/code links are rendered at build time. Keep paper status precise and do not infer acceptance or publication dates.
- **Research overview and undergraduate thesis:** `src/pages/research.astro`; the thesis PDF is under `public/thesis/`. Committee reports are not currently included in the public site.
- **Teaching:** one Markdown file per course in `src/content/teaching/`. Current files cover AER306, AER406, AER407, AER506, and ESC103. Use frontmatter fields `title`, optional `term`, and optional `syllabus`; put course text and links in the Markdown body.
- **Course, professional, and academic projects:** `src/data/projects.json`. The Projects page renders only entries with `category: "coursework"`, `"professional"`, or `"academic"`; unclassified GitHub repositories stay hidden. The sync script preserves curated fields and categorized local-only projects; inspect the diff after running it.
- **Projects page:** `src/pages/projects.astro`; categories currently include `coursework`, `professional`, and `academic`. Optional image/video files are stored under `public/` and linked from each project's `media` array using `{ "kind": "image" | "video", "src": "/...", "alt": "...", "caption": "..." }`. Project reports use the optional `document` field; repository URLs are optional for work without public code.
- **CV:** `src/pages/cv.astro`; downloadable file is `public/cv.pdf`. The PDF is the CV-only extract from pages 2–5 of the AER306 application package; it intentionally excludes the application letter.
- **Contact links:** `src/pages/contact.astro`.
- **Personal sub-site:** `src/pages/misc/index.astro`, layout in `src/layouts/MiscLayout.astro`, interactive tools in `src/components/demos/MiscPlayground.astro`.
- **Photos:** put selected image assets under `public/images/` and reference them with paths such as `/images/profile.jpg`.
- **Site-wide styles:** `src/styles/global.css`. Keep CSS in this one file; the misc palette is scoped with `html.misc-theme`.
- **Architecture/design rules:** `AGENTS.md` and `SPEC.md`.

Anything placed in `public/` becomes a public static file in the built website. For example, `public/papers/paper.pdf` is served at `/papers/paper.pdf`.

## 5. Updating the “Last edited” date

No manual date edit is needed. `src/utils/site-last-edited.ts` computes the latest date from the Git commit history and modified/untracked source or public assets at build time. If Git metadata is unavailable (for example, building from a source archive), it falls back to the source file's modification time. The date appears in the footer without adding client-side JavaScript.

## 6. Content/feature checklist

### Complete in this snapshot

- [x] Candidate 1 baseline is committed and tagged.
- [x] Main academic routes have identity, research, course, project, CV, and contact content.
- [x] Public CV-only PDF, AER306 notes, undergraduate thesis, selected manuscript PDFs, project reports, images, and videos are in `public/`.
- [x] ORCID, Scholar, GitHub, LinkedIn, email, and Calendly links are present.
- [x] Projects are separated into coursework, professional, and academic sections.
- [x] Profile photo and three-image home gallery are local assets.
- [x] `/misc/` is linked separately and has working compliment/cipher tools plus links to the old games/interpolator.
- [x] Automated last-edited date is in both layouts.
- [x] Build/type checks and current desktop/mobile overflow checks pass.

### Good next actions

- [ ] Add figures/screenshots for SLyGA, qlipper/cshanty, cislunar transfers, debris mission planning, and formation-flying projects. Supply original/high-resolution figures and preferred captions/alt text.
- [ ] Decide whether to migrate Conway's Game of Life and the linear interpolator from the legacy site, and whether Battleship or the meme site should remain external.
- [ ] Consider a modest isolated browser demo (start with a two-body orbit visualizer; a full low-thrust/multi-target planner would be a larger project).
- [ ] Add syllabi, problem sets, or notes for teaching assignments other than AER306 if you want them online.
- [ ] Review the HTML CV and replace/update `public/cv.pdf` after the post-teaching CV is ready.
- [ ] Review the WIP 2027 paper label and JGCD preprint status before launch.
- [ ] Decide whether to refresh the old technical-image carousel/gallery assets from the original homepage.
- [ ] Before deployment, run the checks above and review all personal/public PDFs and photos in the built site.
