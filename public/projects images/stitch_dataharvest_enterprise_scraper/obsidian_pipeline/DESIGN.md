# Design System Specification: High-Density Observability

## 1. Overview & Creative North Star
### The Kinetic Terminal
The Creative North Star for this design system is **"The Kinetic Terminal."** In the high-stakes world of enterprise data pipeline monitoring, users aren't just viewing dashboards—they are piloting a mission-critical engine. This system moves away from the "boxy" nature of traditional enterprise SaaS, opting instead for a sophisticated, editorial-inspired layout that balances extreme information density with visual breathing room.

The design breaks the standard grid-template look by utilizing **intentional asymmetry** and **tonal layering**. We treat the UI as a series of depth-charged surfaces, where the data itself provides the light source, and the interface remains a quiet, high-performance background.

---

## 2. Colors & Surface Architecture
This system utilizes a deep-space palette to ensure that the primary accent—the "DataHarvest Green"—functions as a beacon for critical information.

### The "No-Line" Rule
To achieve a high-end editorial feel, designers are **strictly prohibited** from using 1px solid borders for general sectioning. Physical boundaries must be defined through background color shifts or subtle tonal transitions. 
- Use `surface_container_low` (#1c1b1b) for large layout sections.
- Use `surface_container_highest` (#353534) for interactive elements sitting within those sections.

### Surface Hierarchy & Nesting
Depth is achieved through "Tonal Stacking."
1.  **Foundation:** `surface` (#131313) is the base canvas.
2.  **Navigation/Sidebar:** `surface_container_lowest` (#0e0e0e) creates a recessed, anchored feel.
3.  **Active Workspace:** `surface_container` (#201f1f) provides the main stage.
4.  **Floating Panels/Modals:** `surface_bright` (#3a3939) with a 20% opacity `primary_container` (#00ff88) glow.

### The "Glass & Gradient" Rule
CTAs and high-priority status indicators must utilize subtle gradients rather than flat fills.
- **Primary Action:** Transition from `primary_container` (#00ff88) to `primary_fixed_dim` (#00e479) at a 135-degree angle.
- **Glassmorphism:** For floating overlays, use `surface_variant` at 60% opacity with a `24px` backdrop-blur to allow the data-rich background to bleed through.

---

## 3. Typography
The typography is a dialogue between **Space Grotesk** (Editorial/Headline) and **Inter** (Functional UI), with **JetBrains Mono** reserved for the "Truth"—the data.

- **Display & Headlines (Space Grotesk):** Used for high-level metrics and page titles. The wide apertures and technical character of Space Grotesk convey a "future-forward" authority.
- **UI Labels & Body (Inter):** Engineered for legibility at small sizes. Used for all controls, descriptions, and tooltips.
- **Data & Logs (JetBrains Mono/Monospace):** This is non-negotiable for data tables, pipeline logs, and code editors. The monospace nature ensures that columns of numbers align perfectly, allowing the eye to scan for anomalies.

---

## 4. Elevation & Depth
We eschew traditional shadows in favor of **Ambient Tonal Layering**.

- **The Layering Principle:** Instead of a drop shadow, place a `surface_container_high` card on top of a `surface_container_low` background. The slight shift in hex value creates a "soft lift" that is cleaner and more professional than a blurry shadow.
- **The "Ghost Border" Fallback:** If a container requires a border for accessibility (e.g., input fields), use `outline_variant` (#3b4b3d) at **20% opacity**. It should be felt, not seen.
- **Glow States:** For active "Mission Critical" status, use a 4px blur of `surface_tint` (#00e479) at 10% opacity to simulate a CRT-style luminescence.

---

## 5. Components

### Buttons
- **Primary:** Gradient fill (`primary_container` to `primary_fixed_dim`), text color `on_primary` (#003919). No border.
- **Secondary:** Transparent background with a "Ghost Border." Text color `primary_fixed`.
- **Tertiary:** Ghost button. Only text color `on_surface_variant`, shifting to `primary` on hover.

### Data Tables (The "Log" View)
- **Dividers:** Forbidden. Use 8px of vertical padding and `surface_container_lowest` zebra-striping for row separation.
- **Type:** All cell data must use `body-sm` in JetBrains Mono.
- **Status Cells:** Use a 4px "pill" indicator of the status color (e.g., `error` #ffb4ab) next to the text.

### Inputs & Fields
- **Background:** `surface_container_highest` (#353534).
- **Active State:** 1px `primary_fixed` bottom-border only. This maintains the "Editorial" look while providing a clear focus state.

### Chips
- **Status Chips:** High-density, small `label-sm` text. Use `secondary_container` backgrounds with `on_secondary_container` text. Avoid bright colors unless the chip represents a warning.

---

## 6. Do's and Don'ts

### Do
- **Do** prioritize JetBrains Mono for any string of text that contains numbers or code.
- **Do** use `surface_container` tiers to group related items instead of drawing boxes.
- **Do** allow for generous margins (24px - 32px) between major functional blocks, even in high-density views. This prevents "data fatigue."
- **Do** use the `0.25rem` (4px) DEFAULT roundedness for a "precise, technical" feel.

### Don't
- **Don't** use 100% white (#ffffff). Use `on_surface` (#e5e2e1) to reduce eye strain in dark environments.
- **Don't** use standard 1px borders to separate list items. Use white space or tonal shifts.
- **Don't** use drop shadows with "Black" color. Always tint your shadows with a hint of the background color for a natural, atmospheric effect.
- **Don't** use the Primary Green (#00ff88) for non-critical elements. It is a "Status: Healthy" signal and must be protected to maintain its meaning.