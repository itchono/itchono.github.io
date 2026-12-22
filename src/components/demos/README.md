# Interactive demos

Place optional interactive Astro components in this directory. Reference project demos by filename (without `.astro`) in a project's `demoComponent` field; `DemoMount.astro` is used by `/projects/`. The isolated `/misc/` sub-site may import its own small tools from here. Never import these components into the shared layout or the six academic routes. Keep browser-side code local to the page that mounts it and do not add hydration to the site shell.
