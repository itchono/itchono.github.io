# Interactive demos

Place each optional Astro demo component in this directory. Reference its filename (without `.astro`) in a project's `demoComponent` field. `DemoMount.astro` is imported by the projects route only; do not import demos from the shared layout or standard pages. Keep browser-side code local to the individual demo and avoid adding hydration to the site shell.
