---
name: correction
description: Prevent a repeated mistake with a demonstrated safeguard.
---

# Correction

1. Find the affected unit and previous occurrences.
   Read the project's recipes and decisions.
2. Reproduce the problem and identify the invariant that failed.
   If it happened only once, fix the specific failure unless the risk warrants a broader safeguard.
3. Prefer an interface that prevents the mistake, then a constraint, static check, test, or runtime assertion.
   Work within the owner's approved scope.
4. Show a broken case that fails and a valid case that passes.
   Include the closest valid input that might trigger a false alarm.
5. Update the unit and its check in the same change.
   Record remaining gaps and link the evidence.
   Reduce redundant guidance once the safeguard works.
