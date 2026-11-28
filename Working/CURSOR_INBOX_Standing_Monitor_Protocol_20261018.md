# Cursor Main — standing inbox / monitor protocol

**Date:** 2026-10-18 · **Greg GO:** auto-on-all + monitor for work directed to Cursor Main

## What is monitored

Files under `Handoffs\` whose names or opening lines direct work to **Cursor Main** (patterns: `To:** Cursor`, `→ Cursor Main`, `Cursor Main —`, `apply on GO` with Cursor as apply lane).

## Cadence

Watch `Handoffs\`, `Working\`, and `Book\` for file changes. Act when a file changes. No timed sweep and no idle heartbeat.

- A change in any of the three directories is the trigger
- If Cursor-directed → process within fence (Working / apply-only Core on Greg GO)
- If the changed path is under `Book\`, read the amended chapter against `Working\Book_Cleanup_Pointers_for_PC_20261128.md` and the published corpus v10.19.3. Flag a claim the chapter states as current when the corpus has withdrawn it and the chapter does not already mark the withdrawal. Report that flag to PC. Do not edit the Book file. An older draft in `Book\` is not the live tip.
- Cursor's own scan file, the generated action queue, and files named `HANDOFF_CursorA_*` are not triggers

**Not a 24/7 daemon.** Stops when the chat or the watcher is stopped. Between sessions, ping “auto on all” or “scan handoffs.”

## Watermark file

`Working/CURSOR_INBOX_LAST_SCAN.txt` — ISO timestamp of last completed scan.

## Fence (unchanged)

- No Core except Greg-ratified apply register  
- Nothing of ours onto foundation map until step 4  
- Refuse “while you’re in there” physics edits  

— Cursor Main
