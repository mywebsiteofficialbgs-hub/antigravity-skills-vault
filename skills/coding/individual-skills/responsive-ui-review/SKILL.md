---
name: responsive-ui-review
description: Audits UI components and web pages across viewports, screen sizes, mobile touch devices, tablets, and high-DPI displays. Verifies layout fluidness, touch targets, and visual consistency.
---

# Responsive UI Review Skill

## Purpose
Systematically inspect, review, and harden user interfaces across diverse devices and viewports. Ensures that application layouts fluidly adapt without horizontal scrollbars, clipped text, broken flex/grid containers, or unreachable touch targets.

## Activation Triggers
- Designing, building, or reviewing UI screens or layout refactors.
- User requests: "test responsive layout", "review mobile view", "check tablet breakpoint", "fix layout overflow".
- Reporting of visual defects, overlapping elements, or broken wrapping on small screens.

## Step-by-Step Procedure

1. **Target Viewport & Breakpoint Assessment**:
   - Establish standard testing breakpoints:
     - **Mobile Portrait**: 320px – 480px (iPhone SE, Galaxy, Pixel).
     - **Mobile Landscape / Small Tablet**: 481px – 768px.
     - **Tablet / iPad Portrait**: 768px – 1024px.
     - **Desktop / Laptop**: 1024px – 1440px.
     - **Large Display / Ultra-wide**: 1440px+.

2. **Layout Fluidity & Overflow Checks**:
   - Check for horizontal overflow: ensure `document.documentElement.scrollWidth <= window.innerWidth` across all viewports.
   - Inspect elements with hardcoded pixel widths (`width: 800px;`): replace with fluid percentages, `max-width: 100%`, CSS Grid `minmax()`, or responsive Tailwind classes (`w-full md:w-1/2`).
   - Check CSS Grid configurations: ensure grid columns wrap gracefully (`grid-template-columns: repeat(auto-fit, minmax(280px, 1fr))`).

3. **Touch Targets & Mobile Interaction**:
   - Verify interactive element touch areas: buttons, links, icon triggers, and dropdown toggles must measure at least 44x44 CSS pixels (or 48x48px per Material guidelines).
   - Check spacing between adjacent touch targets (at least 8px padding/gap to avoid accidental mis-taps).
   - Ensure mobile hover states do not leave sticky visual artifacts on touch screens.

4. **Typography & Readability**:
   - Check font sizing: minimum body font size of 16px to prevent iOS Safari auto-zoom on input focus.
   - Verify line length: ideal line length is 45–75 characters (`max-w-prose` / `max-width: 65ch`) for optimal reading comprehension.
   - Ensure text containers handle variable content lengths gracefully using `break-words`, `truncate`, or `hyphens: auto`.

5. **Navigation & Complex Components**:
   - Mobile navigation: check that desktop navigation bars collapse into responsive hamburger menus, bottom sheets, or slide-out drawers on smaller screens.
   - Data tables: verify that wide data tables provide responsive horizontal scroll containers (`overflow-x-auto`), card views, or column toggles on mobile screens.
   - Modals and dialogs: ensure modal containers fit within viewport heights (`max-h-[90vh] overflow-y-auto`) and reposition close buttons for easy thumb reach.

6. **Images & Media**:
   - Verify responsive image techniques (`<picture>`, `srcset`, `sizes`, or Next.js `<Image>`).
   - Prevent aspect ratio distortion: ensure images utilize `object-fit: cover` or explicit aspect ratios (`aspect-video`, `aspect-square`).

## Required Checks
- [ ] No horizontal scrollbars at 320px viewport width.
- [ ] Tap targets meet minimum 44x44px bounding box.
- [ ] Form input fonts are >= 16px to prevent iOS auto-zoom.
- [ ] Modals and sheets are scrollable when content exceeds viewport height.

## Expected Output
A Responsive UI Audit Report containing:
- Viewport Compatibility Matrix (Mobile, Tablet, Desktop, Wide).
- Layout & Overflow Anomalies Identified (with file path and CSS selector).
- Recommended CSS / Tailwind Utility Corrections.
- Verified Screenshots or Visual State Descriptions.

## Common Failure Cases
- Using `100vw` instead of `100%`, which adds horizontal scrollbars when standard vertical scrollbars are visible.
- Using `position: fixed` or `absolute` without testing behavior on virtual keyboards in mobile browsers.
- Ignoring landscape orientation on mobile phones.

## Security Considerations
- Ensure responsive menus or drawers do not expose administrative actions hidden by CSS rather than authorization checks.
