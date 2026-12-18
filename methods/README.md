# Specialist guidance

Start with the [project recipes](../templates/docs/recipes.md) and [delivery policy](../templates/docs/policy.md).
Load a guide below only when the task triggers that boundary.
Adopt only the relevant parts and record the actual local commands, ownership, and boundaries in the project's guide index.
A link to a guide grants no new permissions.

| When | Guide |
| --- | --- |
| Keep code boundaries clear as the project grows | [Engineering](engineering.md) |
| Change queries, isolation, schema, or data | [SQL](sql.md) |
| Verify a running workflow or compare a reference | [Runtime verification](verification.md) |
| Change a hot path or cross an unsafe boundary | [Performance and safety](performance.md) |
| Choose the smallest reliable safeguard | [Trust layers](trust-layers.md) |
| Choose a test for a failure mode | [Testing by defect class](testing-by-defect-class.md) |
| Explore concurrency or state transitions | [Formal methods](formal-methods.md) |
| Exercise failure and recovery | [Failure injection](failure-injection.md) |
| Protect review, CI, and merges | [Delivery](delivery.md) |
| Add agent permissions or tools | [Threat model](threat-model.md) |
| Coordinate several workers | [Parallel work](parallel.md) |
| Challenge a proposed change or rule | [Review prompts](review-prompts.md) |

For an existing v0 or v1 installation, keep its adopted controls during [upgrade](../UPGRADE.md).
The [original check specifications](https://github.com/avidianity/factory/tree/v0.10.0/checks) and [fleet guides](https://github.com/avidianity/factory/tree/v0.10.0/fleet) remain available at the v0 tag.
