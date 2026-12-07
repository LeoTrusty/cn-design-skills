---
name: cn-ai-dev-brownfield-align
description: >
  Align docs and specs to existing implementation: mine Flows/Surfaces from code
  across client/app (Web/Mobile/Desktop/mini-program) and BE (routes, route-state,
  modals/sheets, permissions, deep links, APIs, jobs, webhooks, migrations).
  List drift; forbid fantasy PRDs.
---

# Brownfield align

Evidence-first: **code shows current behavior; docs must catch up or be marked wrong.**

## When

- Docs/PRD/Map disagree with code  
- Large / multi-repo beachhead mapping  
- Suspected ignored modal, permission, job, or webhook path  
- Contract wiki ≠ OpenAPI/Proto ≠ running handlers  

## Mine order

### 应用端 Client（Web / Mobile / 桌面 / 小程序…）

1. Routes / screens / windows → `route`  
2. In-screen / in-window state machines / wizards → `route-state`  
3. Modal / drawer / **overlay** opens on journey → `modal`/`overlay` + `opened-from`  
4. **Navigable / deep-linkable sheets or secondary destinations** → `sheet-dest` (≠ overlay)  
5. Permission prompts + deny paths → `permission`  
6. Deep link / push / protocol-launch cold-start entries → `deep-link` / `push-entry`  
7. Lifecycle restore that re-enters Flow → `lifecycle`  
8. Offline read/write paths if "must not lose" → `offline`/`outbox`  

### Backend (parallel on same Flow)

1. Public HTTP/RPC ops → `api`/`rpc` (**link** contract SoT; do not paste fields)  
2. Consumers / publishers → `event`  
3. **Every other writer**: cron `job`, `admin`, `webhook`, `cli`, import → same Flow  
4. Active schema/data moves → `migration` (+ coexistence note)  
5. Build **Contract Matrix** row stubs: UI/step ↔ payload ↔ schema ↔ persistence ↔ rule ↔ test evidence（无证据 ≠ verified）  

Do **not** infer bounded context from folder names alone.

## Required output

1. Anchors per surface (file / op / topic / migration)  
2. Drift rows: `doc claim | code reality | action`  
3. Second-path checklist: job/admin/webhook scanned? (yes/no/N/A)  
4. Map/Status patches for **touched** beachhead Flows only  
5. `UNVERIFIABLE` where not executed  

## Options

| Option | Use when | Avoid when |
|--------|----------|------------|
| **Beachhead-only** (default) | Huge systems | Claiming full-product map |
| **Contract-SoT audit** | OpenAPI/Proto exists | Inventing second wiki catalog |
| **Client entry audit** | App/桌面/小程序 with deep link/push/protocol | Skipping deny/offline states |

## Anti-patterns

- Route sitemap as the only Map  
- FE Map without BE surfaces on same Flow (or explicit `N/A · client-only`)  
- Skipping job/admin writers during dual-write/migration eras  
- Fantasy PRD ignoring implementation  
- Copying `cn-backend`/`cn-mobile` design matrices into this skill  

## Distill notes

- ECC contract-first / change-impact; arcforge entry-point maps + migration laws; BMAD UX state matrices; cn-mobile navigation/lifecycle **link-out**  
- Web: contract-testing / OpenAPI drift articles — KEEP "SoT + verify both sides against same artifact"  
