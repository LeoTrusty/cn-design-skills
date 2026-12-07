from __future__ import annotations

import re
from urllib.parse import urlparse

_URL_RE = re.compile(r"https?://[^\s\)\]\>\"']+", re.IGNORECASE)


def extract_urls(text: str) -> list[str]:
    return _URL_RE.findall(text or "")


def hostname_from_url(url: str) -> str | None:
    try:
        if "://" not in url:
            url = "https://" + url
        host = urlparse(url).hostname
        return host.lower() if host else None
    except Exception:
        return None


def normalize_domain(host_or_url: str) -> str | None:
    """Lowercase host, strip leading www., drop port (via urlparse)."""
    if not host_or_url:
        return None
    host = hostname_from_url(host_or_url) if "://" in host_or_url or "/" in host_or_url else host_or_url
    if not host:
        # bare domain
        host = host_or_url.strip().lower().split("/")[0].split(":")[0]
    host = host.lower().strip(".")
    if host.startswith("www."):
        host = host[4:]
    return host or None


def domain_matches(candidate: str, listed: str, suffix_rules: bool = True) -> bool:
    c = normalize_domain(candidate)
    l = normalize_domain(listed)
    if not c or not l:
        return False
    if c == l:
        return True
    if suffix_rules and c.endswith("." + l):
        return True
    return False


def domain_in_list(candidate: str, domains: list[str], suffix_rules: bool = True) -> bool:
    return any(domain_matches(candidate, d, suffix_rules) for d in domains)
