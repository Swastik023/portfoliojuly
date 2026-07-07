# Design System Documentation: The Kinetic Command Center

## 1. Overview & Creative North Star
This design system is engineered for the high-velocity world of social media management. We are moving away from the "standard SaaS dashboard" aesthetic—characterized by flat grey boxes and rigid grids—and moving toward a **"Hyper-Focus Terminal"** philosophy. 

**Creative North Star: The Kinetic Command Center**
The interface should feel like a high-end mission control—authoritative, precise, and alive. We achieve this through "Organic Brutalism": using a rigid, high-tech foundation (monospaced elements and neon accents) softened by sophisticated layered surfaces, glassmorphism, and intentional asymmetry. The layout shouldn't just sit there; it should feel like it is vibrating with real-time data.

---

## 2. Colors
Our palette is anchored in deep blacks (`#0a0a0a`) and high-energy greens (`#00ff88`). The goal is high contrast without eye strain, utilizing Material Design layering conventions to define space.

### The "No-Line" Rule
**Explicit Instruction:** Designers are prohibited from using 1px solid borders for sectioning or layout containment. Structural boundaries must be defined solely through background color shifts. 
*   Use `surface-container-low` for your primary workspace.
*   Use `surface-container` for secondary sidebars.
*   Use `surface-container-high` for interactive elements.
Boundaries are felt through tonal transitions, not drawn with lines.

### Surface Hierarchy & Nesting
Treat the UI as a series of physical layers. 
*   **The Base:** `background` (#131313).
*   **The Stage:** `surface-container-low` (#1c1b1b) for the main content area.
*   **The Instrument:** `surface-container-highest` (#353534) for floating cards or active panels.
Nesting should always move from darker to lighter as elements become more "important" or "active."

### The Glass & Gradient Rule
To prevent a "flat" feel, use **Glassmorphism** for floating overlays (modals, dropdowns, tooltips). Use `surface` colors at 70% opacity with a `20px` backdrop-blur. 
*   **CTAs:** Use a linear gradient from `primary` (#f1ffef) to `primary_container` (#00ff88) at a 135-degree angle to give buttons a "lithographic" soul.

---

## 3. Typography
We use a dual-typeface system to balance technical precision with editorial authority.

*   **Display & Headlines:** `Space Grotesk`. This typeface brings a high-tech, slightly architectural feel to the dashboard. Use `display-lg` for data-heavy hero numbers and `headline-md` for section titles.
*   **Functional Body & Labels:** `Inter`. The workhorse. Use `body-md` for standard text and `label-sm` for metadata. 
*   **The Log Layer:** For system logs and post IDs, use a monospaced font (e.g., JetBrains Mono) to reinforce the "Terminal" aesthetic.

**Intentional Scale:** Use extreme scale differences. A `display-lg` metric next to a `label-sm` timestamp creates an editorial look that feels curated rather than templated.

---

## 4. Elevation & Depth
In this system, elevation is a product of light and tone, not just drop shadows.

*   **The Layering Principle:** Stacking tiers is mandatory. A `surface-container-lowest` card placed on a `surface-container-low` section creates a natural "sunken" effect for data entries, while a `surface-container-high` element on a `surface` background creates a "lifted" effect.
*   **Ambient Shadows:** For floating elements, shadows must be ultra-diffused. 
    *   *Blur:* 32px to 64px.
    *   *Opacity:* 4% to 8%.
    *   *Color:* Use a tint of `on-surface` (#e5e2e1) to simulate ambient light reflection rather than a muddy grey shadow.
*   **The Ghost Border:** If accessibility requires a border, use the `outline-variant` token at 15% opacity. It should be "felt, not seen."

---

## 5. Components

### Buttons
*   **Primary:** Gradient of `primary` to `primary_container`. Bold, high-contrast, black text (`on-primary`). 
*   **Secondary:** Ghost style. No background, `outline-variant` ghost border, `primary` text.
*   **States:** On hover, primary buttons should "glow"—apply a subtle outer shadow using the `primary_fixed_dim` color.

### Data-Rich Cards
*   **Style:** No borders. Use `surface-container-low`.
*   **Spacing:** Aggressive internal padding (24px).
*   **Interaction:** On hover, shift the background to `surface-container-high`. Do not use "lift" animations; use color transitions for a more high-tech feel.

### Status Indicators & Chips
*   **Platform Specifics:** Use `secondary` (#93ccff) for LinkedIn, and custom brand colors for X and Instagram.
*   **Vibrancy:** Status indicators (Online, Scheduled, Error) should use `primary_fixed` or `error` with a small `2px` outer glow to simulate an LED hardware light.

### Input Fields
*   **The Terminal Input:** Dark backgrounds (`surface-container-lowest`). Use a 2px bottom-border only of `primary_container` when focused to mimic a command-line interface. Forbid the "four-sided box" input look.

### Terminal Log Component
*   A dedicated component for post history and system logs. 
*   **Background:** `surface-container-lowest`. 
*   **Text:** `body-sm` in Monospace. 
*   **Syntax Highlighting:** Use `primary` for timestamps and `secondary` for platform handles.

---

## 6. Do's and Don'ts

### Do
*   **Do** use extreme vertical whitespace to separate content groups instead of lines.
*   **Do** use `Space Grotesk` for numbers—it makes data look like a premium asset.
*   **Do** lean into asymmetry. A sidebar can be narrower than expected if it creates a more dynamic "F-pattern" for the eye.
*   **Do** use the `roundedness.md` (0.375rem) for most containers to maintain a "technical but approachable" feel.

### Don't
*   **Don't** use pure `#000000`. Use `surface_container_lowest` (#0e0e0e) for the deepest blacks to maintain texture.
*   **Don't** use standard 100% opaque borders. They clutter the UI and break the "Terminal" immersion.
*   **Don't** use "Default" shadows. If you can clearly see where the shadow starts, it’s too heavy.
*   **Don't** crowd the data. If a card feels full, increase the page height rather than shrinking the text.