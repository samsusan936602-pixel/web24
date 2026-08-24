# Payment Marks Design QA

- Source visual truth: user-provided footer payment-strip reference (`codex-clipboard-0a3decbc-6e36-4050-89fc-caa61b149749.png`), 353 × 48 px.
- Implementation screenshots:
  - `output/playwright/footer-payment-marks-fixed.png`, 1280 × 760 px.
  - `output/playwright/footer-payment-marks-fixed-mobile.png`, 390 × 844 px.
- CSS viewports: 1280 × 760 and 390 × 844; device scale factor 1.
- State: homepage footer, dark theme, cookie consent dismissed for the mobile capture.

## Full-view comparison evidence

The reference uses a compact, low-contrast row with a small uppercase label followed by flat payment-brand marks. The revised footer follows the same hierarchy and treatment. It remains right-aligned on desktop and wraps to a centered row on mobile without horizontal overflow.

## Focused-region comparison evidence

The focused footer captures show five recognizable brand silhouettes—Visa, Mastercard, American Express, PayPal, and Apple Pay—on one baseline. Unlike the prior capture, the marks no longer use inconsistent generic credit-card frames.

## Required fidelity surfaces

- Fonts and typography: the 10 px uppercase label, semibold weight, and wide tracking match the reference's quiet utility-label hierarchy.
- Spacing and layout rhythm: label-to-mark spacing and inter-logo spacing are even; desktop and mobile rows remain balanced.
- Colors and visual tokens: muted steel-gray marks preserve the site's palette and the reference's low-contrast footer treatment.
- Image quality and asset fidelity: scalable Simple Icons brand glyphs remain sharp and use authentic logo silhouettes; no handmade SVG or CSS approximation is used.
- Copy and content: `ACCEPTED PAYMENTS` and all five required methods are present and accessible by name.

## Comparison history

1. Earlier P2 finding: boxed Font Awesome credit-card icons made Visa, American Express, and PayPal visually heavy while Apple Pay appeared undersized.
2. Fix: replaced the boxed card set with flat Simple Icons brand marks, normalized them to an 18 px visual height, and constrained width for consistent rhythm.
3. Post-fix evidence: both implementation captures show a consistent baseline, recognizable silhouettes, and no responsive overflow.

## Verification

- Primary interaction checked: cookie consent dismissed so the footer row could be inspected unobstructed.
- Browser console: development-only Next.js font/dev-overlay messages were observed; no payment-mark runtime error was present.
- Automated component tests: passed.
- Product data validation: passed.
- Production webpack build: passed.

final result: passed
