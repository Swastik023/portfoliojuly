# Design System Strategy: Technical Brutalism & The Kinetic Void

## 1. Overview & Creative North Star
**The Creative North Star: "The Kinetic Void"**

This design system is engineered to feel like a high-performance engine idling in the dark. We are moving away from the "SaaS-standard" look of boxes-inside-boxes. Instead, we treat the UI as a digital command center—an expansive, deep-space environment where data density meets high-end editorial precision. 

The aesthetic is **Technical Brutalism**: it is unapologetically functional, secure, and precise. We achieve a premium feel not through decoration, but through the mastery of negative space, razor-sharp typography, and intentional asymmetry. The layout should feel "assembled" rather than "pasted," using overlapping layers and shifts in tonal depth to guide the eye through complex document hierarchies.

---

## 2. Colors & Surface Architecture
Our palette leverages the tension between the absolute void of our background and the radioactive energy of our neon accents.

### The "No-Line" Rule
Standard 1px borders are prohibited for structural sectioning. To define a sidebar or a header, use a background shift from `surface` (#0e0e0e) to `surface-container-low` (#131313). Boundaries are felt through value shifts, not drawn with lines.

### Surface Hierarchy & Nesting
Depth is achieved through **Tonal Layering**. Use the surface-container tiers to create a sense of "physical" stacking:
- **Level 0 (Base):** `surface` (#0e0e0e) – The infinite canvas.
- **Level 1 (Sections):** `surface-container-low` (#131313) – Large layout blocks (Sidebars, Feed backgrounds).
- **Level 2 (Containers):** `surface-container` (#1a1919) – Standard document cards or folder blocks.
- **Level 3 (Interactive):** `surface-container-high` (#201f1f) – Hover states and active terminal windows.

### The "Glass & Gradient" Rule
To elevate the "Technical" vibe, floating panels (like Hash Comparison Modals) must utilize **Glassmorphism**. Use `surface-container` at 70% opacity with a `backdrop-blur` of 20px. 
**Signature CTA Texture:** For primary actions, use a linear gradient from `primary` (#a4ffb9) to `primary-container` (#00fd87) at a 135-degree angle. This adds "soul" and a sense of liquid energy to the button.

---

## 3. Typography
We utilize a dual-font system to balance human readability with machine-like precision.

- **The Voice (Space Grotesk):** Used for `display` and `headline` levels. Its quirky, technical geometry reinforces the "Enterprise Security" brand. Use `display-lg` for dashboard metrics to make them feel like architectural statements.
- **The Engine (Inter):** Used for `title`, `body`, and `label` levels. Inter provides the necessary neutrality for long document lists. 
- **The Data (Monospace - System Fallback):** All terminal feeds, hashes, and version IDs must be set in a monospace font. This is non-negotiable for the "High-Performance" aesthetic.

**Editorial Tip:** Use `label-sm` in all-caps with 0.1em letter-spacing for metadata to give it an "official" document stamp feel.

---

## 4. Elevation & Depth
In this design system, shadows are atmospheric, not structural.

- **The Layering Principle:** Rather than shadows, place a `surface-container-lowest` (#000000) card inside a `surface-container-low` (#131313) parent to create "inset" depth.
- **Ambient Shadows:** For floating elements (Tooltips, Modals), use a wide, soft shadow: `box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4)`. The shadow should feel like a soft glow of darkness, not a hard drop.
- **The Ghost Border:** If high-density data requires a container boundary, use a "Ghost Border": `outline-variant` (#494847) at 20% opacity. It should be barely visible—a suggestion of a container.

---

## 5. Components

### Terminal Feeds & Hash Cards
- **Terminal:** Use `surface-container-lowest` for the background. Text uses `primary` for success messages and `tertiary` (#7ee6ff) for system info. No rounded corners on the bottom—keep them sharp.
- **Hash Comparison Cards:** Use a two-column layout with a 1px `outline-variant` (20% opacity) "Ghost Border" between them. Use `monospace` font for the hashes. Highlight differences using `error_container` (#9f0519) for deletions and `primary_container` (#00fd87) for additions.

### Buttons
- **Primary:** Gradient background (`primary` to `primary-container`), black text (`on_primary_fixed`). Corner radius: `DEFAULT` (0.25rem).
- **Secondary:** Ghost style. No background, `outline` color for text, and a `Ghost Border` that becomes 100% opaque on hover.
- **Tertiary:** Purely text-based using `primary-dim`. Use for "Cancel" or "Secondary Logs."

### Inputs & Folder Trees
- **Input Fields:** `surface-container-low` background. On focus, the bottom border "activates" with a 2px `primary` line. Do not use a full perimeter focus ring.
- **Folder Trees:** Forbid divider lines. Use indentation (1.5rem per level) and a subtle `surface-secondary-container` highlight on hover. Folder icons should use `secondary` (#72fbbd) to distinguish from file types.

### Lists & Tables
- **Rule:** Forbid 1px horizontal dividers. 
- **Execution:** Use `8px` of vertical whitespace between rows. Every second row should use a `surface-container-low` background to create a "zebra-stripe" that feels like a unified texture rather than a series of separated rows.

---

## 6. Do's and Don'ts

### Do:
- **Embrace Density:** In a technical system, "whitespace" doesn't always mean empty space. It means organized, breathable data.
- **Use Monospace for Numbers:** Any numerical value (file size, date, version) should use monospace for alignment and "data" feel.
- **Overprint Typography:** Allow `display` type to be slightly tighter in tracking to feel like a bold, secure header.

### Don't:
- **Don't Use Pure White:** Use `on_surface` (#ffffff) sparingly. For secondary text, always drop to `on_surface_variant` (#adaaaa) to maintain the dark-room atmosphere.
- **Don't Use Large Radii:** Avoid `xl` or `full` rounded corners for functional components. Keep the aesthetic "hard-edged" with `sm` or `md` radii to maintain a professional, military-grade feel.
- **Don't Use Glows Excessively:** A neon green accent is powerful. If everything glows, nothing is important. Use the neon green `primary` only for successful states or primary calls to action.