# Design System Specification: The Kinetic Engine

## 1. Overview & Creative North Star
The visual identity of this platform is rooted in **"Deterministic Precision."** We are moving away from the standard, soft-edged SaaS aesthetic toward a high-performance, editorial-grade interface that feels like a high-tech instrument. 

The Creative North Star for this design system is **"The Kinetic Engine."** Much like a high-end mechanical watch or a command-line interface, every pixel must feel functional, intentional, and part of a larger, moving system. We break the "template" look by utilizing rigid, grid-aligned typography, intentional asymmetry in data visualization, and a deep-space tonal palette. We do not use borders to separate ideas; we use the weight of the dark space itself and the vibrant energy of our primary green to guide the user’s eye.

---

## 2. Colors & Surface Logic
Our color strategy is built on a "Substratum" model. Instead of a flat canvas, we treat the UI as a series of physical layers that recede or emerge based on their importance.

### The Palette
- **The Void (Base):** `surface` (#131313) is our foundation. It is the infinite background.
- **The Signal:** `primary_container` (#00ff88) is our high-energy green. It is used exclusively for active states, critical data points, and primary actions. Use this with restraint to maintain its "vibrant" impact.
- **The Neutral Tones:** `secondary` and `tertiary` tokens provide sophisticated, muted scales that ensure the green "Signal" remains the hero.

### The "No-Line" Rule
**Explicit Instruction:** Designers are prohibited from using 1px solid borders for sectioning or containment. 
Boundaries must be defined solely through:
1.  **Background Color Shifts:** A `surface_container_low` section sitting on a `surface` background.
2.  **Tonal Transitions:** Using the gradient between `primary` and `primary_container` for interactive elements.

### Surface Hierarchy & Nesting
Hierarchy is achieved by "stacking" surfaces. 
- **Global Background:** `surface` (#131313).
- **Navigation/Sidebars:** `surface_container_low`.
- **Primary Data Cards:** `surface_container`.
- **Active/Hovered Elements:** `surface_container_high`.
- **Floating Overlays:** `surface_container_highest` with a backdrop blur.

### Signature Textures
To add "soul" to the high-tech aesthetic, use subtle linear gradients (0% opacity to 10% opacity of `primary_container`) across large data containers. This prevents the dark theme from feeling "dead" and adds a sense of luminescence.

---

## 3. Typography
We use **Inter** as our sole typeface, treated with an industrial, grid-locked sensibility.

- **Display & Headlines:** Use `display-lg` and `headline-md` for high-impact data totals. Tracking should be tightened (-2%) for a more authoritative, "compacted" look.
- **Body:** `body-md` is our workhorse. Ensure a generous line height (1.5) to maintain readability against the high-contrast dark background.
- **Data & Logs:** For execution logs and raw metrics, utilize a monospace variant of Inter (or a system monospace fallback). This reinforces the "deterministic" nature of the BI platform.
- **Labeling:** Use `label-md` and `label-sm` in ALL CAPS with increased letter spacing (+5%) for secondary metadata to create a distinct visual separation from actionable body text.

---

## 4. Elevation & Depth
Depth in this system is a product of light and layering, not structural lines.

### The Layering Principle
Achieve lift by placing a `surface_container_lowest` card on a `surface_container_low` section. This "recessed" look is perfect for data-dense logs. For "raised" elements, move up the tier (e.g., `surface_container_high`).

### Ambient Shadows
Shadows are rarely used. When a floating modal is required, use an extra-diffused shadow:
- **Blur:** 40px - 60px.
- **Opacity:** 6% of `on_surface`.
- **Color:** Tinted with a hint of `primary` to suggest the green light is casting a glow.

### The "Ghost Border" Fallback
If a border is required for accessibility (e.g., in a complex data table), use a **Ghost Border**: `outline_variant` at 15% opacity. Never use 100% opaque borders.

### Glassmorphism
For sophisticated navigation elements or tooltips, use `surface_container_low` with a 12px backdrop blur and 80% opacity. This makes the UI feel integrated and premium, as if the data is being viewed through polished obsidian.

---

## 5. Components

### Buttons
- **Primary:** `primary_container` background with `on_primary_container` text. Apply a subtle outer glow (bloom) using the `primary_fixed` color at low opacity.
- **Secondary:** `secondary_container` with a "Ghost Border."
- **Tertiary/Ghost:** No background. `primary` text color. Hover state shifts the background to `surface_container_high`.

### Data-Dense Cards
Forbid divider lines. Use `surface_container` as the card base. Separate the "Header" from the "Content" using a 24px vertical spacing gap or a subtle shift to `surface_container_low` for the header background.

### Execution Logs
Use a monospace font. Background: `surface_container_lowest`. Text: `on_surface_variant`. Key highlights (success/error) must use `primary_fixed` or `error` tokens.

### Sophisticated Navigation
Navigation items should not have boxes. Use a vertical "Signal" bar (2px wide) using the `primary_container` token to the left of the active nav item. 

### Input Fields
- **Resting:** `surface_container_high` with a subtle `outline_variant` ghost border.
- **Focus:** The ghost border transitions to a 1px `primary_container` glow.
- **Error:** Utilize the `error` token (#ffb4ab) for both text and a subtle under-glow.

---

## 6. Do's and Don'ts

### Do
- **Do** use whitespace as a structural element. In high-density BI, "breathing room" is what makes data readable.
- **Do** use the `primary_container` (#00ff88) for "Success" and "Active" states; it is the heartbeat of the system.
- **Do** align everything to a strict 8px grid to maintain the "High-Tech" professional feel.

### Don't
- **Don't** use standard "Drop Shadows." They feel dated. Use tonal layering.
- **Don't** use dividers or lines to separate list items. Use background-color alternating or simple vertical padding.
- **Don't** use pure white (#ffffff) for text. Use `on_surface` (#e5e2e1) to reduce eye strain in the dark environment.
- **Don't** round corners excessively. Stick to `sm` (0.125rem) or `md` (0.375rem) for a sharp, professional edge. Save `full` only for pills/chips.