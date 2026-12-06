# Observability — deep dive

## Field first

CrUX/RUM answers "are users ok?"; Lighthouse answers "can we reproduce?".
Use both; ship gates prefer field when available.

## Release identity

Stamp the same id in: HTML/bootstrap config, error SDK, RUM events, deploy
metadata. Without it, rollback debates become archaeology.
