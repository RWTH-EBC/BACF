# w3id.org/bacf

Permanent identifiers for **BACF – Building Automation Control Functions**, an ontology of building
automation control functions (RWTH Aachen University, E.ON Energy Research Center, EBC).

- Namespace: `https://w3id.org/bacf#`
- Documentation and files: https://rwth-ebc.github.io/BACF/
- Source: https://github.com/RWTH-EBC/BACF

## Maintainers

- Max Berktold – GitHub: @MaxBerktoldRWTH

## Submitting (for us, not part of the PR)

1. Deploy Pages and check that the targets respond, e.g.
   `curl -I https://rwth-ebc.github.io/BACF/bacf.ttl` (200, `content-type: text/turtle`) and
   https://rwth-ebc.github.io/BACF/.
2. Fork https://github.com/perma-id/w3id.org, add the folder `bacf/` with `.htaccess` and this README
   (without this section), open a PR.
3. After the merge: `curl -IL -H "Accept: text/turtle" https://w3id.org/bacf` must end at `bacf.ttl`.
