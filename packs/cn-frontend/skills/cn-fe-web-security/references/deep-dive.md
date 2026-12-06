# Web security — deep dive

## Sink inventory (Trusted Types)

Risky sinks include `innerHTML`, `document.write`, `eval`, script URL assignment,
and similar. Prefer framework text bindings; if HTML is required, pass through a
sanitizer that outputs TrustedHTML under policy.

## Headers vs app logic

CSP/COOP/CORP reduce blast radius; they do not replace input validation or
authorization. Design both.
