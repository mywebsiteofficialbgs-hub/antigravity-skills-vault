---
name: frontend-development
description: Best practices for implementing modern frontend UI components, responsive layouts, state management, accessibility, Core Web Vitals optimization, and framework-specific patterns (React, Next.js, Vue, Svelte).
---

# Frontend Development Skill

## Purpose
Guide the creation and evolution of robust, accessible, high-performance, and responsive user interfaces. Enforces modern component architecture, state management discipline, and seamless UX.

## Activation Triggers
- Developing new UI components, views, or pages.
- Requests: "build frontend component for X", "implement page Y", "add interactive UI for Z", "refactor React state".
- Improving component reusability and UI styling.

## Step-by-Step Procedure

1. **Component Architecture & Hierarchy Planning**:
   - Decompose interface into atomic/modular components: Presentational (pure, props-driven) vs Container (stateful, data-fetching).
   - Place components in idiomatic project directories (`src/components/ui/`, `src/components/features/`, `src/pages/`, `app/`).
   - Define strict TypeScript interfaces for component props and state.

2. **Data Fetching & State Management**:
   - Keep state as local as possible. Lift state only when multiple distant components require it.
   - For server state: use dedicated caching libraries (TanStack Query, SWR, or Next.js server components) instead of manual `useEffect` + `useState`.
   - Prevent unnecessary re-renders: use proper key props in lists, memoize expensive calculations (`useMemo`), and avoid inline object/function instantiations in high-frequency renders.

3. **Responsive Layout & Visual Implementation**:
   - Follow mobile-first design principles.
   - Use flexible CSS layouts (CSS Grid, Flexbox) and responsive utility breakpoints (`sm:`, `md:`, `lg:`, `xl:`).
   - Ensure tap targets are at least 44x44px on touch devices.
   - Prevent layout shifts (CLS) by reserving space for dynamic content, images, and fonts with aspect-ratio or min-height.

4. **Accessibility (WCAG 2.1 AA) Implementation**:
   - Use semantic HTML tags (`<main>`, `<nav>`, `<article>`, `<section>`, `<header>`, `<footer>`, `<button>`, `<a>`). Never use clickable `<div>`s without `role="button"` and keyboard event handlers.
   - Ensure all form inputs have associated `<label>` elements or `aria-label`.
   - Ensure color contrast ratios meet at least 4.5:1 for normal text and 3:1 for large text.
   - Support keyboard navigation (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`) and visible focus indicators.

5. **Loading, Empty, and Error States**:
   - Implement graceful skeleton loaders or progress indicators for async states.
   - Design explicit empty states with clear calls-to-action (CTA).
   - Catch rendering exceptions with React Error Boundaries.

6. **Component Verification**:
   - Run type checks (`npx tsc --noEmit`).
   - Run linter (`npm run lint`).
   - Verify responsive behavior across simulated viewport widths.

## Required Checks
- [ ] No `any` types in component props.
- [ ] Zero console warnings or React key errors in lists.
- [ ] Accessible by keyboard alone.
- [ ] Clean type check and build output.

## Expected Output
- High-quality, production-ready component code with TypeScript interfaces.
- Clear usage examples demonstrating props and event handlers.
- Verification evidence confirming clean compilation and zero lint errors.

## Common Failure Cases
- Using `useEffect` for derived state calculations that can be computed during render.
- Forgetting to handle loading or error states, leading to blank screens or unhandled promise rejections.
- Hardcoding fixed pixel widths that break on smaller mobile screens.

## Security Considerations
- Sanitize HTML before rendering: never use `dangerouslySetInnerHTML` without DOMPurify.
- Prevent clickjacking: enforce frame-busting or CSP headers.
- Never store sensitive authentication tokens in unencrypted `localStorage` (prefer HTTP-only cookies).
