# cn-fe-observability — provider: react

- Prefer `web-vitals` library for field metrics; report with route name from router.
- Next.js: `useReportWebVitals` or equivalent analytics hook; never block render on send.
- Upload sourcemaps in CI to the error backend; exclude `*.map` from public CDN listing.
