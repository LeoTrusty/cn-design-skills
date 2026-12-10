# Config overlay — generic

Three project layers (do not merge names):

1. **Install-state** — setup-written runtime (`_runtime/`, scripts, config.toml)
2. **Overlay** — team/user custom that must survive updates (`custom/*.toml` or domain files)
3. **Artifacts** — owned by `cn-sw-artifact-truth`

Merge order: shipped defaults ← team overlay ← user overlay.  
Resolve via one script; skills do not hand-merge.  
Declare WHAT (A–D) + WHEN (global / lifecycle seams / table rows); seams ≠ host Stop hooks.  
Forbidden: silent weakening of security/gate/checker keys (including seam payloads).  
Keys are compatibility promises — expose only what varies and is consumed.
