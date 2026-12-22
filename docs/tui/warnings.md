---
type: concept
title: Warnings while the TUI runs
description: How orbit-tui chat keeps orbit's and OpenTelemetry's warnings off the screen, notes each kind once in the transcript, and prints them after it closes.
covers:
  - src/orbit_tui/warning_capture.py
---

# Warnings while the TUI runs

`orbit serve` logs warnings, from orbit and OpenTelemetry alike (an unreachable collector, say, or
a span file that can't be written), to stderr. `orbit-tui chat` keeps them off the screen while the TUI
runs, showing each kind (the same logger and message) once per run as a transcript note (`⚠
Telemetry: …` for telemetry's), and prints every one to stderr, in order, after it closes, followed
by the dropped spans' warning. Orbit's unexpected errors are printed after it closes with their
tracebacks; those the conversation already shows aren't noted again, while the rest, such as a
failure flagging a workspace served or not as orbit cleans up after another, are noted like any
warning.

With a log pipeline (`otlp` or `file`, and `content_logs` on), orbit's own warnings and errors are
also sent as `orbit.log` log records, by `orbit serve` and `orbit-tui chat` alike, while still showing
where they do above; OpenTelemetry's never are (see [Content logs](../telemetry/content-logs.md)).
