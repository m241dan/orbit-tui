# The TUI

- [The conversation](conversation.md): one timeline per tab, how its entries render, and moving
  through it.
- [Tool calls and requests to orbit](tool-calls.md): how a call and its result read as one line.
- [The working row and turn rules](turn-endings.md): what runs right now, and the rule ending every
  turn.
- [The detail pane](detail-pane.md): a tool call's or request's full content, and copying it.
- [The prompt](prompt.md): whom the prompt talks to and what happens to the text it sends.
- [The task list follows the running task](task-list.md): following, holding and letting go of the
  task list.
- [Hiding the sidebar](sidebar.md): giving the conversation the full width.
- [Connecting](connecting.md): `orbit-tui chat --connect`, what it verifies, and how it reconnects
  when the connection drops.
- [Finding the server](finding-the-server.md): how `orbit-tui chat` finds the `orbit serve` running
  on its state directory, and `--local`.
- [The workspace picker](workspace-picker.md): picking, adding and removing the workspaces an
  `orbit serve` serves, and the batches it lists.
- [The explorer](explorer.md): browsing the server host's directories from the workspace picker,
  and adding a workspace by path or URL.
- [The session picker](session-picker.md): picking, starting, switching, renaming and deleting
  sessions.
- [The conversation's tabs](tabs.md): which tab shows each role's, trigger's and agent's work.
- [What a task's row shows](task-rows.md): a task row's status icon, tags and details line, and
  narrowing the list to one lane.
- [The task editor](task-editor.md): its seven fields, their defaults, and when saving is refused.
- [The agents pane](agents-pane.md): the agents running now, what each is doing and has cost, and
  cancelling one's work.
- [The usage panel](usage-panel.md): the Session and Week usage limits the right column shows.
- [The batch view](batch-view.md): the batches in the workspace picker, starting one from a file,
  and one batch's repositories.
- [Keys](keys.md): every key the app answers to, and the pickers' keys.
- [The command line](commands.md): every orbit command, orbit overview and orbit batch included, and its common flags.
- [The storage halt in the TUI](storage-halt.md): the modal and the red line while a failed write
  halts the session.
- [Warnings while the TUI runs](warnings.md): where orbit's and OpenTelemetry's warnings go while
  the TUI has the screen.
- [The TUI's spans](tui-spans.md): the `orbit.tui.action` span of each thing the user does that
  sends commands, and the telemetry a chat traces it with.
- [The frontend's code](frontend.md): how the view's decisions, models and rules stay apart from
  Textual, and the widgets that show them.
