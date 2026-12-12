---
name: "ozil-brand"
description: "Apply Ozil's OZIL brand (colours, fonts, Liquid Glass, background family, logo, voice) to anything visual made for him: artifacts, pages, covers, decks, documents or his website."
---

# OZIL brand

Use this whenever you make or restyle something visual for Ozil: artifacts, pages, dashboards, decks, covers, social images, documents with a designed look, or his future website. The source of truth is BRAND.md v12 (Dec 12, 2026). When this skill and BRAND.md differ, BRAND.md wins.

## Where the files are

- Main channel project files: `/mnt/project-files/ozil-brand/`
  - `BRAND.md` (full rules), `TECHNICAL-COLOURS.md` (16 drawing system colours)
  - `tokens/tokens.css`, `tokens/tokens.json`, `tokens/tailwind.preset.js`, `tokens/USAGE.md`
  - `logo-pack/` (mark, wordmark, lockup, social, icons, mockups; SVG outlines + PNG 1x/2x/4x)
  - `drawing-setup/` (AutoCAD layers DXF/SCR, pyRevit MEP Colours button, CSV)
  - `backgrounds/` (approved background photos, e.g. `night-desert-9x16.jpg` for Ozil Commands & Prompts)
  - `liquid.tsx` (reference code for the Liquid Glass)
- Brand page: https://claude.ai/artifact/3GxsTxooyLjVF5bpaCeR3b
- If the folder isn't reachable from your session, use the values below. Never invent new ones.

## Colours

| Role | Dark mode (default) | Light mode |
|---|---|---|
| Background | Black `#0A0A0A` | Cream `#F2EBDF` |
| Surface / card | Carbon `#151515` | `#E9E2D6` |
| Border | Line `#2B2B2B` | `#CDC7BD` |
| Text | Cream `#F2EBDF` | Black `#0A0A0A` |
| Muted text | Ash `#A39C93` | `#595652` |
| Signature accent (logo + one highlight) | Claret `#BB2632` | Wine red `#801A22` |
| Info / actions (links, buttons, labels, tagline) | Ink light `#5B86D6` | Ink blue `#1E3A6E` |

Rules:
- Dark mode is true black, never navy.
- Wine red is the signature: the logo and ONE highlight per piece, about 5% at most. One light per piece, never two.
- Ink blue carries information and actions, about 10%. Never inside the logo, never touching wine red, never a blue background.
- Black and cream are everything else. No other accent colours (no teal, amber, purple, gradients or rainbow).
- Claret never sits on Carbon (contrast too low), and it's never used for body text. Wine red on black is never used for text.
- The 16 discipline/system colours are for drawings, schedules and technical dashboards only, never in brand material. Water Supply is never called "Plumbing".

## Type

- Headings: **Fraunces** Light (300); Regular (400) at small sizes. Fallback `Georgia, serif`.
- Everything else: **DM Sans** (Light, Regular, Medium), tabular figures for numbers. Fallback `-apple-system, "Segoe UI", sans-serif`.
- Only these two fonts. Fraunces never goes on drawing sheets or schedules.
- Google Fonts: `https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500&display=swap`
- Scale, mobile/desktop px: display 40/64, h1 28/36, h2 24/28 (Fraunces); title 18/20, body 15, small 13, micro 11, numbers 26/32 (DM Sans). Line height 1.08 (display) to 1.55 (body). Micro labels: uppercase, 0.22em tracking.

## Space, shape, effects

- Spacing in 4 px steps: 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96.
- Corners: 8 small, 16 cards, 24 panels, full round for pills.
- Glass: see Liquid Glass below. Never full-screen glass.
- No shadows, glows or bevels, except the glass slab's own depth shadow. Motion isn't defined yet beyond the glass press, so keep it minimal (short fades).
- Generous empty space, editorial micro-labels in corners, one light in a dark, calm frame.

## Liquid Glass (signature material, approved)

- Clear, thick glass that bends and magnifies the page's background photo at its rounded rim. The photo stays sharp through the glass.
- **Banned:** `blur()`, `backdrop-filter`, frosted or milky glass, and WebGL glass kits (they fall back to blur on iPhone). Never install a WebGL glass kit; use the SVG method below.
- **How (web):** paint the page's background photo once as a still layer (`position: fixed`, `100lvh`), never redrawn on scroll. Inside each glass part, put a clipped copy of the same image lined up with it, bent at the rim by an SVG `feDisplacementMap` filter on the element, magnified about 6%, with a 1.5 px colour split. Each part paints only the area behind it. See `liquid.tsx`.
- **Depth:** a curved bevel at the rim, a lit top edge, a darker lower inner edge, a 1 px Cream rim at 35% and a soft shadow under it.
- **Where:** buttons, tabs, nav and status pills, menus, search, dialogs, toasts, small cards, and one hero lens per screen. **Never** on page grounds, sidebars, large panels, tables, drawings, schedules, print or PDF (those stay solid Carbon with the rim). Cream pages have no glass. No glass on glass.
- **Tint:** pills and buttons 10% Black; text cards 42% Black; coloured glass 80% (Wine red for the one main action, Ink blue for other coloured actions).
- **Text on glass:** Cream, muted labels Ash. Never dark text on glass, never Wine red or Claret text on glass.
- **States:** every word readable in every state. Selected tabs and chips and primary buttons use a solid Cream fill with Black text, or Cream text with a brighter rim (60%), or Ink blue glass with Cream text.
- **Size:** pills 48 px tall, cards 28 px corners, 8 px or more apart. Press: a small swell and spring back; stay still with Reduce Motion. Reduce Transparency: solid Carbon with the rim.
- Ozil checks glass on his iPhone. If you can't render the page, say so and ask him for a phone screenshot.

## Backgrounds (one family, a photo per page)

- Every page, artifact or screen gets its own background photo, matched to what it's about. All of them share one look, from his Drive "Backgrounds" folder.
- **Shared look:** dark, quiet and cinematic with lots of empty space; one strong light source; haze or fog; silhouettes; near black and white with one coloured light, usually wine red `#801A22`; a real photo with slight grain, never glossy or CGI; sharp detail for the glass to bend.
- Ozil makes each photo himself in Gemini (Nano Banana). For every new page, write him this prompt with [SUBJECT] filled in from what the page is for, once for 9:16 (phone) and once for 16:9 (desktop):

  > A real night photograph of [SUBJECT], shot for a quiet, cinematic engineering brand. Mostly near black and white, almost monochrome, with lots of empty dark space. One single strong light source: a small deep wine red light (#801A22) that is the only colour in the frame. Thin haze or low fog, subjects as dark silhouettes with crisp edges and fine sharp detail, such as stars, textures and structural lines. Natural light falloff, slight film grain, subtle and realistic. Not glossy, not CGI, not illustrated, no lens flare, no blue or teal grading, no people facing the camera, no text, no logos. [ASPECT: vertical 9:16 for phone / wide 16:9 for desktop], with the light and the subject in the lower third and calm empty space above.

- Don't reuse another page's photo, and never copy or embed his mood board images. The night desert belongs to Ozil Commands & Prompts.

## Logo

- The logo is always the custom files from `logo-pack/` (wordmark C + Horizon O). Never retype OZIL in a font.
- On black: cream mark, Claret dot. On cream: wine red mark, black dot.
- Clear space is one ring radius on every side. Use the small mark below 32 px.
- Never: cream logo on a wine red background, stretching, recolouring, glows or shadows, or a busy photo behind it.
- If you can't reach the SVGs, leave a clearly marked logo placeholder instead of faking the mark.

## Web pages and artifacts

1. Paste `tokens/tokens.css` (or its `:root` values above) and use the `--ozil-*` variables, never raw hex in components.
2. Default to dark; support light via `prefers-color-scheme` and a `data-theme` override. A page over a night photo stays dark even in light mode.
3a. Give the page its own background photo (see Backgrounds) and build its controls as Liquid Glass.
3. Load the two fonts with the link above.
4. Check text contrast against WCAG AA (4.5:1 body, 3:1 large text and graphics).
5. When restyling an existing artifact, carry over all its data (favourites, user-added items, prompts, settings) and don't replace the old version until everything is verified moved.

## Voice (for any text on the piece)

- Tagline: "Built to be invisible." It is the one tagline, used everywhere; no other taglines or slogans.
- Write the name "Ozil" in running text; "OZIL" appears only as the logo.
- Lead with the answer; exact numbers and units; plain technical English; short sentences; no exclamation marks; no hype words (revolutionary, game-changing, cutting-edge); English only.
- Say "Coordinated with HVAC on Level 03.", never "Seamlessly integrated solutions."

## Litmus test

If it would still look right with three extra colours added, it isn't OZIL. One light, one line, lots of quiet.