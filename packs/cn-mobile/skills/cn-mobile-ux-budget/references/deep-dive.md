# UX budget — deep dive

## Mapping miss → lever

| Miss | First levers |
|------|----------------|
| Cold start | Defer SDK init; cut sync disk/network on main; shrink first screen work |
| Scroll jank | Virtualize; simplify cells; move decode off UI thread |
| Binary bloat | Split assets; drop unused ABIs/locales; remove dead SDKs |
| Memory | Bound caches; downscale images; fix nav leaks |
