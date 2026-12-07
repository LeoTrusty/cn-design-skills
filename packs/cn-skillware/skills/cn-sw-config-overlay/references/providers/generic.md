# Config overlay — generic

Three project layers (do not merge names):

1. **Install-state** — setup-written runtime (`_runtime/`, scripts, config.toml)
2. **Overlay** — team/user custom that must survive updates (`custom/*.toml`)
3. **Artifacts** — owned by `cn-sw-artifact-truth`

Merge order: shipped defaults ← team overlay ← user overlay.  
Resolve via one script; skills do not hand-merge.  
Forbidden: silent weakening of security/gate/checker keys without allowlist.  
Keys are compatibility promises — expose only what varies and is consumed.
