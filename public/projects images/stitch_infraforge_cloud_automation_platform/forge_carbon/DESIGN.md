# Design System Strategy: The Kinetic Obsidian

## 1. Overview & Creative North Star
The design system for this infrastructure platform is governed by a Creative North Star we call **"The Kinetic Obsidian."** 

Standard SaaS platforms are often "breathable" to the point of being vacuous. In the world of high-stakes infrastructure automation, "The Kinetic Obsidian" rejects airy emptiness in favor of **Dense Sophistication**. We treat the UI as a high-precision instrument—like a dark glass cockpit or a custom-milled terminal. 

To break the "template" look, we utilize **intentional asymmetry** (e.g., heavy left-aligned typographic blocks balanced by floating technical modules) and **luminous highlights**. We are not building a website; we are building a command center that feels both heavy and light—the weight of global infrastructure paired with the speed of light-speed deployments.

---

## 2. Colors: Tonal Architecture
We move away from hex-coding specific elements and instead think in **Atomic Tones**.

### The "No-Line" Rule
**Explicit Instruction:** You are prohibited from using 1px solid borders to define major layout sections (Sidebar vs. Main Content). 
*   **The Technique:** Boundaries must be defined through **Background Color Shifts**. 
*   Place a `surface_container_low` (#1c1b1b) card on a `surface` (#131313) background. The change in luminance is your border. This creates a more organic, high-end feel that feels integrated into the screen rather than drawn on top of it.

### Surface Hierarchy & Nesting
Treat the UI as a series of physical layers. 
*   **Base:** `surface` (#131313) or `surface_container_lowest` (#0e0e0e) for the deep background.
*   **Navigation:** Use `surface_container` (#201f1f) for sidebars to give them a grounded feel.
*   **Content Modules:** Use `surface_container_high` (#2a2a2a) to draw the eye to active work areas.

### The "Glass & Gradient" Rule
To elevate the technical aesthetic, floating elements (Modals, Popovers, Tooltips) must use **Glassmorphism**.
*   **Recipe:** Use a semi-transparent version of `surface_container_highest` (#353534) at 80% opacity with a 12px `backdrop-blur`.
*   **Signature Textures:** For primary actions, transition from `primary_container` (#00ff88) to a darker `on_primary_container` (#007139) via a 15-degree linear gradient. This adds a "laser-lit" depth that a flat fill cannot match.

---

## 3. Typography: The Editorial Engineer
We pair the Swiss-inspired precision of **Inter** with the technical soul of **JetBrains Mono**.

*   **The Authority Scale:** Use `display-lg` (3.5rem) sparingly for high-level system health or hero metrics. It should feel like a headline in a high-end architectural magazine.
*   **Technical Readouts:** All system paths, log data, and code snippets must use `JetBrains Mono`. 
*   **Visual Rhythm:** Pair a `headline-sm` title (Inter, Bold) with a `label-sm` technical metadata string (JetBrains Mono, #849585) immediately above it. This "Tag + Title" lockup is our signature typographic signature.

---

## 4. Elevation & Depth: Tonal Layering
Traditional structural lines are replaced by **Ambient Light Simulation**.

*   **The Layering Principle:** Depth is achieved by "stacking." Place a `surface_container_highest` card inside a `surface_container_low` section. The contrast creates a natural "lift."
*   **Ambient Shadows:** For floating menus, use a "Cloud Shadow."
    *   *Spec:* 0px 20px 40px rgba(0, 0, 0, 0.4). The shadow should feel like a soft glow of darkness, not a hard edge.
*   **The "Ghost Border" Fallback:** If a border is required for high-density data tables, use the `outline_variant` (#3b4b3d) at **20% opacity**. It should be felt, not seen.

---

## 5. Components: Precision Primitives

### Buttons: The "Power Cell"
*   **Primary:** `primary_container` (#00ff88) background with `on_primary` (#003919) text. No border. Radius: `md` (0.375rem). 
*   **Secondary:** `secondary_container` (#464747) with a Ghost Border.
*   **Interaction:** On hover, apply a `surface_tint` (#00e479) outer glow (0px 0px 12px).

### Chips: Status Indicators
*   **Running/Active:** Use a pulsing 6px dot of `primary_fixed` (#60ff99) next to `label-md` text.
*   **Failed:** Use `error_container` (#93000a) with a subtle 1px Ghost Border of `error`.

### Inputs: The "Terminal Field"
*   Forgo the 4-sided box. Use a `surface_container_highest` background with a 2px bottom-accent of `primary` (#f1ffef) that triggers only on focus. This mimics a terminal cursor.

### Cards & Lists: The Separation Principle
*   **Forbid dividers.** To separate list items, use **Vertical White Space**.
*   **The "Alternating Tier" technique:** Instead of a line, use an alternating background shift between `surface_container_low` and `surface_container_lowest` for list rows.

### Custom Component: The "Node Stream"
*   A specialized list for infrastructure logs. Use `JetBrains Mono` for all text. The left "gutter" of the list should be a solid `surface_container_highest` vertical bar with timestamp markers in `outline`.

---

## 6. Do's and Don'ts

### Do:
*   **Do** use asymmetrical margins. A wider left margin for titles creates an "editorial" look.
*   **Do** use "High-Contrast Status." In a dark UI, a single pixel of #00ff88 green should stand out like a beacon.
*   **Do** use `title-sm` (1rem) for most UI labels to maintain a compact, professional information density.

### Don't:
*   **Don't** use pure white (#ffffff) for text. Always use `on_surface` (#e5e2e1) to reduce eye strain and maintain the premium dark aesthetic.
*   **Don't** use standard "drop shadows" on cards. If the card doesn't pop via tonal shift, the background color is wrong.
*   **Don't** use rounded corners larger than `xl` (0.75rem). Infrastructure is "hard" and "precise"—excessive roundness (pills) makes the system feel like a consumer toy rather than a professional tool.