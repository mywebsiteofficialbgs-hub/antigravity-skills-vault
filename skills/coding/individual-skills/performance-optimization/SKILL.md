---
name: performance-optimization
description: Systematic profiling and performance optimization across frontend rendering, Core Web Vitals, API latency, backend execution, database query tuning, and bundle size reduction.
---

# Performance Optimization Skill

## Purpose
Identify performance bottlenecks across the full stack and execute targeted, evidence-based optimizations. Improves page load speed, responsiveness, API throughput, and reduces resource consumption without sacrificing code maintainability.

## Activation Triggers
- Slow page load times, poor Core Web Vitals (LCP, INP, CLS), or laggy UI interactions.
- User requests: "optimize performance", "speed up this page", "reduce API latency", "decrease bundle size".
- High CPU/memory consumption or database slow query log spikes.

## Step-by-Step Procedure

1. **Establish Baseline Metrics (Measure First)**:
   - Frontend metrics: Largest Contentful Paint (LCP), Interaction to Next Paint (INP), Cumulative Layout Shift (CLS), First Contentful Paint (FCP), Total Blocking Time (TBT).
   - Backend metrics: p50, p95, p99 API response latencies, throughput (RPS), database connection utilization.
   - Bundle metrics: Total JavaScript/CSS transfer size, chunk distribution, vendor dependencies.

2. **Frontend & Rendering Optimizations**:
   - **LCP Optimization**: Preload hero image (`<link rel="preload" as="image">`), convert images to modern formats (AVIF/WebP), apply `fetchpriority="high"`, eliminate render-blocking stylesheets/scripts.
   - **INP / Responsiveness**: Break long tasks into microtasks (`scheduler.yield()` or `setTimeout`), optimize event handlers, remove heavy calculations from main thread to Web Workers.
   - **CLS Elimination**: Specify explicit `width` and `height` (or `aspect-ratio`) on all images and embeds; reserve skeleton containers for async content.
   - **Component Rendering**: Memoize expensive computations (`useMemo`), avoid passing unstable inline arrow functions to memoized children, virtualize long lists (`react-window`, `tanstack-virtual`).

3. **Bundle Size & Code Splitting**:
   - Analyze bundle chunks (`npx vite-bundle-visualizer` or `@next/bundle-analyzer`).
   - Implement dynamic route-based and component-based lazy loading (`React.lazy()`, `next/dynamic`).
   - Eliminate heavy, monolithic libraries in favor of lightweight alternatives (e.g. `date-fns` or native `Intl` instead of `moment.js`; `lucide-react` tree-shaken icons).

4. **API & Network Latency Reduction**:
   - Enable compression (Brotli / Gzip) for HTTP payloads.
   - Implement HTTP caching headers (`Cache-Control: public, max-age=31536000, immutable` for static assets; `stale-while-revalidate` for APIs).
   - Implement batching or GraphQL/tRPC endpoints to eliminate client waterfall requests.

5. **Database Query Tuning**:
   - Inspect slow queries with `EXPLAIN (ANALYZE, BUFFERS)` to detect sequential scans or high buffer reads.
   - Eliminate N+1 query patterns by using eager loading, batch joins, or DataLoader.
   - Add targeted composite indexes matching query filter and sort orders.
   - Limit returned fields (`SELECT col1, col2` instead of `SELECT *`).

6. **Post-Optimization Verification**:
   - Re-measure metrics under identical test conditions.
   - Quantify exact percentage improvement (e.g., LCP improved from 3.8s to 1.1s, bundle reduced by 42%).

## Required Checks
- [ ] Optimization is verified with comparative before/after measurements.
- [ ] No regression in UI functionality or visual layout.
- [ ] All existing automated tests continue to pass.

## Expected Output
A Performance Optimization Report containing:
- Before vs After Metrics Comparison Table.
- Specific Bottlenecks Identified.
- Code & Query Changes Applied.
- Measured Impact (Time saved, bytes eliminated, queries reduced).

## Common Failure Cases
- Premature optimization: rewriting working, clean code without profiling or evidence.
- Over-memoizing trivial calculations, adding overhead that exceeds the computational cost of re-rendering.
- Breaking SEO or accessibility while trying to optimize load metrics.

## Security Considerations
- Ensure caching headers do not cache personalized user data on shared edge CDNs (`Cache-Control: private` vs `public`).
