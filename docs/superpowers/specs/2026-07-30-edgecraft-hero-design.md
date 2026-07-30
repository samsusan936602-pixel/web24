# EdgeCraft Hero Visual Design

## Goal

Replace the current kitchen photograph with a premium editorial still life that immediately communicates leather organization, collector display, and careful ownership.

## Visual Direction

- Scene: a dark walnut work surface with a partially opened brown leather organizer roll and a leather valet tray.
- Supporting details: antique-brass hardware, a folded maintenance cloth, and one or two restrained care accessories.
- Lighting: warm directional side light with matte shadows and controlled highlights on leather grain and metal.
- Composition: visual weight concentrated in the lower-right area, with calm dark negative space through the center and left so the existing centered Hero copy remains readable.
- Palette: Matte Black, Charcoal, Walnut, Leather Brown, Cream, and Antique Brass, matching the existing EdgeCraft design system.
- Mood: considered, collectible, tactile, quiet, and premium.

## Compliance Boundaries

- No tactical styling, self-defense cues, military props, or weapons-focused presentation.
- No prominent blade or threatening object.
- No kitchen, cooking, automotive, or generic home-lifestyle setting.
- No visible third-party branding, logos, labels, or readable packaging.
- Avoid clutter and workshop grime; the scene should feel curated rather than industrial.

## Asset Requirements

- Output: high-quality landscape raster image suitable for a full-width Hero.
- Preferred aspect ratio: 16:9.
- Minimum target size: 1920 × 1080.
- Final project path: `public/images/hero-bg.jpg`.
- The image must remain legible under the existing dark vertical and horizontal overlays.
- The crop must work from mobile portrait through wide desktop without placing the main leather objects behind the headline.

## Implementation Scope

- Replace only the Hero background asset.
- Preserve the current Hero component structure, headline, buttons, animation, overlays, and responsive behavior unless visual verification reveals a crop-specific adjustment is required.
- Inspect the rendered homepage at desktop and mobile widths after replacement.

## Acceptance Criteria

1. The first impression clearly suggests premium leather organization and collector care.
2. Hero copy retains strong contrast and remains readable at mobile and desktop widths.
3. The focal objects remain visible without competing with the CTA area.
4. The image contains no prohibited positioning or third-party branding.
5. The site completes the required Webpack production build.
