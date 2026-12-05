# cn-fe-rendering-perf — provider: react

## Tooling order

1. React DevTools Profiler ("Why did this render?") + highlight updates.
2. Browser Performance panel for layout/paint/long tasks.
3. Field: INP/LCP/CLS (lab TBT as INP proxy).

## API mapping (after measure)

| Lever | API |
|-------|-----|
| Colocate | move `useState` down; children as props/slots |
| Defer | `useTransition`, `useDeferredValue` |
| Memo component | `memo` — needs stable props |
| Memo value/fn | `useMemo` / `useCallback` only to feed memo kids or expensive derive |
| Virtualize | `@tanstack/react-virtual` / `react-window` |
| Split | `lazy` + `Suspense`; route-level dynamic import |
| Compiler | React Compiler may auto-memo — still fix ownership; don't fight it with cargo-cult hooks |

## Next.js

- `dynamic(() => import(...))` for heavy client widgets.
- Server Components reduce client JS — don't ship charts to the root layout.
