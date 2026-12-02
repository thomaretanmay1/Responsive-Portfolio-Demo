# Responsive layout checks

## Method
Automated Chrome for Testing / Chromium mobile emulation using Playwright. This used browser viewport and touch emulation, not a manually operated Chrome DevTools panel and not physical phones.

## Results
| Viewport | Layout | Result |
|---|---|---|
| 375 × 667 | Single-column project cards | Passed |
| 390 × 844 | Single-column project cards | Passed |
| 1366 × 768 | Three project cards side by side | Passed |

For all three sizes:
- Document width matched viewport width; no horizontal overflow.
- Contact fields stayed within the viewport.
- All embedded images loaded.
- DM Sans loaded from Google Fonts.
- Navigation to the Projects section worked.
- A valid demo form submission displayed its status message.
- No uncaught JavaScript errors occurred.

Screenshots and raw layout measurements are included in this folder.

## Mobile refinements
- Grid children can shrink without forcing horizontal overflow.
- Hero buttons stack at widths of 400px or below.
- Form text stays at 16px for mobile readability.
- Buttons and navigation links have a minimum 44px height.
- Hero artwork is capped at 300px on phones.
- Long email addresses can wrap.

## Scope
This is a responsive layout check, not a full accessibility or cross-browser audit. The contact form is still a demonstration and does not send or save messages.
