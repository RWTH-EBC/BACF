# 0005 Publishing via GitHub Pages and w3id

Date: 2026-12-21 · Status: accepted

**Decision.** GitHub Pages with source "GitHub Actions" (`.github/workflows/pages.yml`). The site is
generated (`publish/build_site.py`), never committed: bundle in Turtle / JSON-LD / RDF/XML / N-Triples,
pyLODE HTML, modules, one frozen folder per tag `v<x.y.z>`. w3id redirects by `Accept` header to these
files (`publish/w3id/.htaccess`), because Pages cannot do content negotiation.

**Order.** First deploy and check the Pages URLs, then submit the w3id PR.

**Release.** Set `owl:versionInfo` / `owl:versionIRI` in `ontology/index.ttl`, CHANGELOG entry, tag.
