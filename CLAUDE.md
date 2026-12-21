# orbit-tui

Orbit's terminal frontend: a Textual app (`orbit_tui`) over Orbit's protocol, split out of the
Orbit repository on 2026-12-21 at Orbit commit 73c75009. It depends on Orbit, expected in the
checkout beside this one (`../orbit`), for `orbit.protocol`, `orbit.client`, `orbit.wording`,
`orbit.execution`, `orbit.tracing`, and, for `orbit-tui chat`'s in-process mode, `orbit.cli`'s
backend helpers.

The presentation rules are plain functions in `orbit_tui.view`, which imports neither Textual nor
the widgets; the widgets in `orbit_tui` lay out what they return. Orbit's conventions apply here
as there: its skills are in `../orbit/src/orbit/agent/external/skills/`.

`.orbit/config.toml` lists the checks every change must pass. Run everything through uv. The
shared test helpers in `tests/` (those not named for the TUI) are copies of Orbit's.
