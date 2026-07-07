# Design System Strategy: The Kinetic Vault

## 1. Overview & Creative North Star
The Creative North Star for this design system is **"The Kinetic Vault."** 

This system is designed to feel like a high-performance engine encased in a secure, obsidian-like shell. We are moving away from the "SaaS-standard" look of gray boxes and thin lines. Instead, we treat the UI as a digital instrument—precise, authoritative, and fast. We break the traditional grid through **intentional tonal layering** and **asymmetric information density**, where complex API metrics are anchored by expansive, high-contrast typography. The goal is to make the user feel like a high-tier architect of data, not just an administrator.

## 2. Colors: The Depth of Obsidian
Our palette is rooted in absolute depth. We utilize a monochromatic foundation of near-blacks, punctuated by the high-voltage "Emerald" of the primary tokens.

### The "No-Line" Rule
To achieve a premium, editorial feel, **1px solid borders are prohibited for sectioning.** Boundaries must be defined through background shifts. For example, a `surface-container-low` (#131313) sidebar should sit directly against a `surface` (#0e0e0e) main panel. The eye should perceive the edge through the change in value, not a drawn line.

### Surface Hierarchy & Nesting
Treat the UI as a series of stacked, physical plates:
*   **Base:** `surface-container-lowest` (#000000) for the deepest backgrounds.
*   **Panels:** `surface-container-low` (#131313) for primary workspace areas.
*   **Interactives:** `surface-container-highest` (#262626) for cards or hovered states.
This "nested" depth creates a sophisticated environment where data feels embedded rather than floating.

### The "Glass & Gradient" Rule
Floating elements (modals, dropdowns) must use a **Glassmorphic effect**. Utilize `surface-container-low` at 80% opacity with a 20px backdrop blur. For primary CTAs, use a signature gradient from `primary` (#a4ffb9) to `primary-container` (#00fd87) at a 135-degree angle. This provides a "glow" that flat colors cannot replicate.

## 3. Typography: Technical Editorial
We pair the industrial precision of **Space Grotesk** with the neutral clarity of **Inter**.

*   **Display & Headlines (Space Grotesk):** Used for large metrics and section headers. Tighten tracking by -2% for a "machined" look. This font conveys the "High-Performance" aspect of the platform.
*   **Body & Titles (Inter):** Used for functional data and labels. We rely on `title-md` for data headers to ensure maximum legibility against dark backgrounds.
*   **Technical Data (JetBrains Mono):** While not in the primary scale, all API keys, endpoints, and JSON snippets must use JetBrains Mono to reinforce the developer-centric nature of the platform.

The hierarchy is driven by contrast: use `on-surface-variant` (#adaaaa) for secondary metadata to let the `primary` emerald status numbers pop with authority.

## 4. Elevation & Depth: Tonal Layering
We reject drop-shadow-heavy designs. We define hierarchy through light and material properties.

*   **The Layering Principle:** Instead of a shadow, lift a card by moving from `surface-container-low` to `surface-container-high`. The "lift" is perceived by the eye as a change in material density.
*   **Ambient Shadows:** For high-level modals, use a "Shadow-Glow." A very large (60px) blur with 4% opacity using the `primary` token color. This mimics the light emitted from an emerald-green monitor in a dark room.
*   **The "Ghost Border" Fallback:** If a container requires definition (e.g., in a complex data table), use a "Ghost Border": `outline-variant` (#494847) at 15% opacity. It should be felt, not seen.

## 5. Components: The Instrument Cluster

### Buttons
*   **Primary:** Emerald gradient background, `on-primary` (#006532) text. No border.
*   **Secondary:** Ghost-style. `outline` (#777575) at 20% opacity with `on-surface` text.
*   **Tertiary:** Pure text using `primary` color, with a 2px bottom-glow on hover.

### Integration Badges
*   **JSON:** Background `tertiary-container` (#2498f5), text `on-tertiary` (#002442). Use a slight inner-glow.
*   **XML:** Background `error-container` (mapped to orange #ff9800), text `on-error`. 
*   *Note:* Badges should have a `md` (0.375rem) corner radius to feel like physical chips.

### Cards & Lists
**Forbid the use of divider lines.** Separate list items using 8px of vertical space and a 2% background shift on hover. This keeps the "Kinetic" flow of data uninterrupted.

### Status Indicators (The Pulse)
Healthy APIs should not just be green dots. Use a `primary` (#a4ffb9) circle with a 4px soft outer glow (using CSS `filter: drop-shadow`). For Failures, use `error` (#ff716c) with a sharp, static appearance to signal urgency.

### Input Fields
Use `surface-container-highest` (#262626) with a bottom-only `primary` border that animates from 0% to 100% width on focus. This mimics a terminal prompt.

## 6. Do's and Don'ts

### Do:
*   **Do** use "Micro-interactions": A subtle 2px vertical lift on card hover.
*   **Do** use `on-surface-variant` for all non-essential labels to maintain a high-contrast ratio for critical data.
*   **Do** lean into asymmetry. A large metric on the left balanced by a dense data table on the right creates a professional, "dashboard" feel.

### Don't:
*   **Don't** use pure white (#ffffff) for large blocks of text. Use `secondary` (#e5e2e1) to reduce eye strain in the dark environment.
*   **Don't** use standard 8px rounded corners. Stick to the `md` (0.375rem) or `sm` (0.125rem) scale to maintain a sharp, technical edge.
*   **Don't** use separators between table rows. Let the alignment of the monospaced data create the grid.