# {Project name} architecture

## Follow one request

{Trace one user action from its entry point through the owning modules to the observable result.}
{Name the authoritative state and show where authorization, validation, and recovery happen.}

## Boundaries

| Area | Owns | Entry point | Invariant | Check |
| --- | --- | --- | --- | --- |
| {Area} | {State or responsibility} | {Path and symbol} | {What must stay true} | {Named test} |

## Dependencies

{Which dependencies may cross these boundaries, and which must stay behind an interface?}
{Link the decision that explains any unusual constraint.}

Use the [guide index](docs/README.md) for commands and local conventions.
