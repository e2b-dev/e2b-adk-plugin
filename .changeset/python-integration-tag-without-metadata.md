---
'@e2b/adk-python': patch
---

Importing `e2b_adk` no longer fails when the package has no metadata (a vendored copy, or a frozen build without it); the `User-Agent` tag then goes without a version.
