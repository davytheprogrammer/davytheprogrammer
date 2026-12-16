# EXECUTED — see git history. Status: done, README rewrite shipped in working tree.
# Davis Ogega — README Total Rewrite Plan (v2)
Status: PLAN ONLY. Scope corrected: README only. The 3D thing is OUT.
No code touched yet. Decision needed only on deleting `docs/` (§4).

## 0. What is actually being nuked, and why

Current repo has two UIs pretending to be one brand:

1. **`README.md` + `assets/*.svg` (140K, 19 hand-made SVGs)** — the GitHub
   profile. This is what visitors see. This is the rewrite target.
2. **`docs/index.html` + `docs/assets/` (3.1M)** — the Three.js moon-rock
   site (GLTF + 1.4M HDRI + Bloom/Bokeh, CDN imports, scroll-orbit camera).
   Linked from the README in THREE places. Per owner: remove it.
   It earns nothing: anyone landing on it from GitHub already saw the
   README, and the 3D scene hid content behind a boot screen.

Deleting `docs/` also kills the live Pages URL
`davytheprogrammer.github.io/davytheprogrammer/` — that link must be
removed from README (badge row, mid-page CTA, closing CTA) in the same commit.

### Problems with the current README (specific, not vibes)

- **Section-title SVG spam:** 7 full-width title banners + matching content
  banners (`tech-stack`, `terminal`, `status-panel`, `roadmap`, `skills`).
  19 SVGs to maintain by hand for what markdown headings + badges do free.
- **Widget pile-up:** typing-SVG + profile-views + activity graph + snake
  + self-generated stats (`output` branch). Five external services, three of
  them saying the same "I'm active on GitHub" thing. Redundant = clutter.
- **Content duplication:** projects exist in README tables AND hardcoded in
  the 3D page's JS. They will drift. (Deleting the 3D page fixes half of this.)
- **No hierarchy:** everything is centered, everything is a banner. A visitor
  cannot find projects (the only thing that matters) in under 10 seconds.
- **Dead weight:** `title-core-arsenal.svg` / `skills.svg` linger from removed
  sections. Orphaned assets are a smell.

## 1. Constraints GitHub imposes (design within them, not against them)

- Markdown + a sanitized HTML subset only. No JS, no external CSS, no webfonts.
- SVG images in-repo CAN animate (SMIL) and are the only real "custom UI" surface.
- `prefers-color-scheme` `<picture>` switching works for generated widgets.
- Tables, shields.io badges, `<details>` collapsibles all render reliably.
- External widget services (github-readme-stats et al.) = uptime risk you don't
  control. Keep at most ONE, with a static fallback mindset.

## 2. New direction — futuristic without the cosplay

"Futuristic" on a README ≠ more glowing banners. It is: restraint, mono type,
hairline rules, one accent system, content first.

- **Palette (keep continuity, cut noise):** void `#05070D`, panel `#0B0F1A`,
  cyan `#38BDF8`, violet `#818CF8`, muted text `#8B98B8`. No gradients-on-everything.
- **Type:** JetBrains Mono micro-labels in generated SVGs; markdown headings
  (`##` with mono-style prefixes like `// builds`) for the rest. Text stays text —
  searchable, accessible, translatable. Banner-SVGs-as-headings die.
- **Motion budget:** exactly two animated elements — the hero SVG (subtle
  gradient sweep / orbit ring, SMIL) and the existing typing line (or drop it).
  Everything else static. Animation that doesn't inform is decoration debt.
- **Layout:** left-aligned, asymmetric, generous whitespace. Centered-everything
  is blog-template energy from 2019.

## 3. Proposed README structure (top to bottom — order is the design)

```text
1. HERO        Generated SVG banner: name, role, one-line value prop.
               (Replaces hero.svg + typing-svg + view counter stack.)
2. STATUS BAR  3-4 flat shields: location, current focus, open-to-work COLLAPSE:
               only if true. Profile-views counter: drop or keep tiny.
3. ABOUT       3 lines max, plain markdown. Who/what/how-you-work. No "AI-augmented
               systems builder" word salad unless it's actually true and specific.
4. SELECTED BUILDS   The point of the page. Markdown table or 2-col table-cards:
               name, one-line outcome (not tech bragging), stack chips, → repo.
               4-6 best only. Link each name to live demo where one exists.
5. STACK       Compact shields grouped: Backend / Frontend / Mobile / Infra / AI.
               Replaces tech-stack.svg + skills.svg walls.
6. GITHUB PULSE      ONE widget: activity graph OR stats card (owner picks).
               Snake: drop — cute, meaningless, another moving part (`output` branch).
7. TRAJECTORY  Simple markdown table: period → focus. Replaces roadmap.svg.
8. CONTACT     Shields row: GitHub, LinkedIn, X, Instagram, portfolio.
               (Portfolio link stays — it's a real site, unlike the 3D page.)
```

Deleted in the wash: all 7 `title-*.svg`, `terminal.svg`, `status-panel.svg`,
`roadmap.svg`, `tech-stack.svg`, `skills.svg`, `badge-3d.svg`, the snake
workflow/branch dependency note, and the mid-page "Launch 3D" CTA.

## 4. Execution phases

1. **Remove the 3D thing (½ hr, do first, commit alone):**
   delete `docs/` (index.html + 3.1M assets), strip all 3 `badge-3d` links
   from README. Verify no other file references `github.io`. This commit is
   clean, reviewable, and reversible via git history. Tag `pre-readme-rewrite`.
   ⚠ Owner confirm: delete `docs/` entirely, or keep it unlinked/archived?
2. **Content freeze (1 hr):** final project list with live links verified by
   actually clicking them. Outcome-line per project. Stack list trimmed to
   tools actually used in shipped work. Anything unverifiable gets cut.
3. **Asset generation script (2-3 hrs):** one Python/Node script in `scripts/`
   that emits the hero SVG (+ any badge SVGs worth keeping) from palette/type
   tokens. No more hand-editing 19 SVGs. Re-running it must be idempotent.
4. **README rewrite (2 hrs):** new structure per §3. Left-aligned, headings as
   markdown, tables for builds/trajectory, shields for stack/contact.
5. **Validation (1 hr):** render check via GitHub preview / `gh` API markdown
   render; check relative asset paths, alt text on every image, dark+light
   widget rendering, mobile width (tables don't explode), every link 200s.
6. **Cleanup & ship (½ hr):** delete orphaned SVGs, update `snake.yml` fate
   (remove workflow if snake dropped), push, confirm profile renders live,
   confirm the old Pages URL behaviour is understood/accepted (404 after deploy).

Total: ~1 focused day. The old plan's 3D work was ~70% of the effort for
~5% of the value — cutting it is the single best decision in this plan.

## 5. Acceptance criteria (how we know it's not lipstick)

- [ ] Zero references to 3D/Pages anywhere in README; `docs/` gone (if §4.1 confirmed).
- [ ] `assets/` contains only files the README actually references (script-checked).
- [ ] A stranger can name Davis's top 3 projects within 10 seconds of landing.
- [ ] Renders clean in light + dark GitHub themes; no broken images; mobile OK.
- [ ] External-service dependencies: ≤1 widget + shields. Everything else in-repo.
- [ ] README length cut visibly (fewer banners, more signal per line).

## 6. Risks / honest limits

- GitHub README is a markdown document. It will never be an "app". Anyone
  selling you interactive README UI is selling you SVG tricks and widget URLs.
- Killing the Pages site breaks any external links to it (check portfolio site
  `ogegadavis.dev` for stray links before deleting `docs/`).
- The `output` branch (snake/stats) becomes orphaned if those widgets drop —
  harmless, but note it; don't leave workflows generating for nobody.
