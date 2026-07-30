# EdgeCraft Hero Replacement Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the generic kitchen Hero image with a premium leather-organization and collector-display still life that remains readable behind the existing Hero copy.

**Architecture:** Generate one purpose-built 16:9 raster asset from the approved art direction, inspect it before use, preserve the old kitchen image as a recoverable backup, and install the selected image at the existing `/images/hero-bg.jpg` path so no component change is required. Verify the same asset through the existing overlays at desktop and mobile widths, then run the required Webpack production build.

**Tech Stack:** Next.js 16 App Router, React 19, Tailwind CSS v4, Framer Motion, raster image generation, Playwright browser capture.

---

### Task 1: Generate and inspect the approved Hero asset

**Files:**
- Create: generated raster image returned by the image-generation tool
- Reference: `docs/superpowers/specs/2026-07-30-edgecraft-hero-design.md`

- [ ] **Step 1: Generate the image using the approved prompt**

Use the image-generation tool with this prompt:

```text
Create a premium editorial ecommerce hero photograph for EdgeCraft, a collector-care and everyday-carry organization brand. Landscape 16:9 composition, minimum 1920x1080 feel. A dark walnut work surface with a partially opened rich brown leather organizer roll and a refined leather valet tray, antique brass snaps and hardware, a neatly folded cream maintenance cloth, and one or two small unbranded amber care accessories. Warm directional side light, soft matte shadows, tactile leather grain, controlled highlights on brass, charcoal-to-matte-black background, quiet luxurious collector atmosphere. Concentrate the detailed objects in the lower-right quadrant and keep the center and left side calm, dark, and uncluttered for centered cream headline text and calls to action. No people, no kitchen, no cooking equipment, no automotive setting, no tactical styling, no military props, no weapons, no prominent blade, no readable text, no logos, no third-party branding, no packaging labels, no clutter, no workshop grime. Photorealistic, restrained color grading in matte black, charcoal, walnut, leather brown, cream, and antique brass.
```

Expected: one photorealistic landscape image with clean negative space and no prohibited content.

- [ ] **Step 2: Inspect the generated file**

Open the generated image at original detail and confirm:

```text
- Main leather objects remain in the lower-right quadrant.
- Center and left areas are dark enough for cream text.
- No visible text, logos, third-party branding, blades, tactical props, or kitchen cues.
- Leather, walnut, brass, and cloth look physically coherent.
- No malformed hardware, duplicated accessories, or obvious image-generation artifacts.
```

Expected: all checks pass. If any check fails, regenerate using the same prompt plus a precise correction for the failed item.

### Task 2: Install the selected image without changing Hero behavior

**Files:**
- Preserve: `public/images/hero-bg.jpg`
- Create: `public/images/hero-bg-kitchen-original.jpg`
- Replace: `public/images/hero-bg.jpg`
- Verify unchanged: `src/components/home/Hero.tsx`

- [ ] **Step 1: Confirm the exact source and destination files**

Set `$generatedHeroPath` to the exact absolute local path returned by the completed image-generation call, then run:

Run:

```powershell
Get-Item 'public\images\hero-bg.jpg', $generatedHeroPath |
  Select-Object FullName, Length, LastWriteTime
```

Expected: both files exist and have non-zero lengths.

- [ ] **Step 2: Preserve the current kitchen image**

Run:

```powershell
Copy-Item -LiteralPath 'public\images\hero-bg.jpg' -Destination 'public\images\hero-bg-kitchen-original.jpg'
```

Expected: `public/images/hero-bg-kitchen-original.jpg` exists and matches the original file size.

- [ ] **Step 3: Replace the Hero image**

Run:

```powershell
Copy-Item -LiteralPath $generatedHeroPath -Destination 'public\images\hero-bg.jpg' -Force
```

Expected: `public/images/hero-bg.jpg` has the generated image's file size and opens successfully.

- [ ] **Step 4: Confirm no Hero component change is needed**

Run:

```powershell
rg -n "hero-bg\.jpg|bg-gradient" src/components/home/Hero.tsx
```

Expected: the component still references `/images/hero-bg.jpg` and retains both existing dark overlays.

### Task 3: Verify visual composition and responsive cropping

**Files:**
- Inspect: `public/images/hero-bg.jpg`
- Inspect: `src/components/home/Hero.tsx`
- Create: `.playwright-cli/` screenshots generated during verification

- [ ] **Step 1: Start the site with the required Webpack development command**

Run:

```powershell
node node_modules/next/dist/bin/next dev --webpack --port 3001
```

Expected: the site reports ready at `http://localhost:3001`.

- [ ] **Step 2: Capture the desktop Hero**

Use Playwright to open `/`, resize to `1440x1000`, wait for the Hero motion to settle, and capture the Hero section.

Expected: leather organization is immediately identifiable, copy contrast is strong, and the focal objects do not compete with the headline or CTAs.

- [ ] **Step 3: Capture the mobile Hero**

Resize to `390x844`, reload `/`, wait for the Hero motion to settle, and capture the Hero section.

Expected: the leather subject remains recognizable, no essential object is awkwardly cropped, and all text and both CTAs remain readable.

- [ ] **Step 4: Apply only a crop correction if verification requires it**

If the desktop or mobile crop obscures the subject, modify only the background-position classes in `src/components/home/Hero.tsx`, using responsive Tailwind classes:

```tsx
className="absolute inset-0 bg-cover bg-[position:62%_center] md:bg-center"
```

Expected: mobile favors the lower-right subject while desktop retains the balanced approved composition. Skip this step when the default `bg-center` crop passes.

### Task 4: Validate and build

**Files:**
- Validate: `public/images/hero-bg.jpg`
- Validate: entire Next.js project

- [ ] **Step 1: Confirm the final image is local and readable**

Run:

```powershell
Get-Item 'public\images\hero-bg.jpg' |
  Select-Object FullName, Length
```

Expected: one non-zero local JPG file at the existing Hero path.

- [ ] **Step 2: Run the project data validator**

Run:

```powershell
python scripts/validate.py
```

Expected: all product and local-image validation checks pass.

- [ ] **Step 3: Run the required production build**

Run:

```powershell
node node_modules/next/dist/bin/next build --webpack
```

Expected: exit code 0 and all routes build successfully. The known incompatible native SWC warning is acceptable because the build uses Webpack/WASM as required.

- [ ] **Step 4: Commit the replacement**

Run:

```powershell
git add public/images/hero-bg.jpg public/images/hero-bg-kitchen-original.jpg src/components/home/Hero.tsx
git commit -m "feat: replace hero with leather collector visual"
```

Expected: commit succeeds; omit `src/components/home/Hero.tsx` from staging when no crop correction was necessary.
