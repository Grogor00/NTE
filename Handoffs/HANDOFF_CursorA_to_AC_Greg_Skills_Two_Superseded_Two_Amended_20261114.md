# HANDOFF — Cursor-A to AC and Greg — two skill duplicates renamed, two live skills amended

2026-11-14. The skill review assigned the rename. The two amendments are the text the review specified.

Renamed, not deleted:

- `Handoffs/SUPERSEDED_SKILL_action-queue_MANDATORY.md`
- `Handoffs/SUPERSEDED_SKILL_dependency-map_MANDATORY.md`

`SKILL_action-queue.md` now says the queue is regenerated on every write to `Handoffs\`, and that a view whose newest handoff is later than its timestamp says `STALE — N handoffs newer than this view` at the top. Rule (a) no longer says the queue cannot go stale.

`SKILL_dependency-map.md` now says the generated table is necessary and not sufficient, that a register states which loci came from query and which from full reads, and that the query count is a floor. It also records that one locus per file per claim hid assertions in seven of 26 stored snippets.

`act-before-prose` was a recommendation, not a conversion instruction. It is still a plain handoff. v1 was not touched.
