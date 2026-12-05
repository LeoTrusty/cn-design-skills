# cn-fe-view-composition — provider: react

- Shell: route `layout` + children/`Outlet`.
- Islands: folder per feature with hooks + components; lazy via `React.lazy`.
- Slots: `children` / render props; avoid Context solely to skip one prop.
- DS: package of primitives; ban `useQuery` inside Button.
- Server Components (Next): keep data on server where possible; mark client
  islands explicitly (`"use client"`) at interaction boundaries.
