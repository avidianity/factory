# Optional skills

Factory works with plain requests.
These entry points are available when the owner wants a skill.

| Skill | Request |
| --- | --- |
| [bootstrap](bootstrap/SKILL.md) | Set up this project from Factory. |
| [upgrade](upgrade/SKILL.md) | Upgrade this project to the requested Factory revision. |
| [correction](correction/SKILL.md) | Find the cause of this repeated mistake and prove a safeguard. |

Run the first two from Factory.
If a project adopts the correction skill, point it to the local recipes.
Verify the installed agent's instructions for skill discovery before configuring it.
Keep one source and verify the entry point from each supported agent.

For additional skills, inspect the source, permissions, dependencies, and exact revision before installation.
Record the reviewed revision or content hash and the request that invokes it.
Keep the project's existing lock and ownership rules.
The [v0 catalog](https://github.com/avidianity/factory/blob/v0.10.0/skills/README.md) documents earlier integrations with Matt Pocock's skills and Lauren Tan's pstack.
