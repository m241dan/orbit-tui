---
type: concept
title: The storage halt in the TUI
description: The modal and the red line above the prompt while a failed write to the store halts the session, trying again, and what quitting prints.
covers:
  - src/orbit_tui/storage_halt.py
  - src/orbit_tui/view/storage.py
---

# The storage halt in the TUI

A failed write to orbit's store halts the session (see
[Storage failures](../storage/storage-failures.md)).

The app shows the halt in a modal titled "Session stopped: storage failed" with the whole
explanation: `enter` is "Try again", which stays open until the halt lifts, then closes, or shows
the explanation again if a write still fails; `j`/`k` (or the arrow keys) scroll it and `esc`
closes it. While the session is halted, a line in red above the prompt says "Session stopped:
event log failed; see the transcript" (or "session record failed" or "review count failed",
whichever write failed), until the halt lifts. The line names only those three writes; when
another write failed, such as the turns' usage or the merge holds, it says "Session stopped:
storage failed; see the transcript".

Closed, the modal opens again, with the refusal's explanation, whenever a command is refused with
`storage_failed`, such as `ctrl+r`; a session opened while halted opens it too. Quitting while the
session is halted prints the explanation to the terminal (stderr) once the app has closed.
