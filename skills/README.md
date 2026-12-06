# Shared skills: realistic AI video of Character 6

Three Claude Code skills and the small set of pipeline files they run on.

- `kitchen-clip`: makes the kitchen clips of Character 6. Start here for the Story Wall base videos.
- `realistic-ai-video`: the general method (character picture, real video reference, prompt structure, lighting, judging, grain finish). `kitchen-clip` reads it first.
- `recreate-short`: recreates a real short with her; holds the "name the light source first" steps.

## Install

1. Copy each folder in `skills/` into `~/.claude/skills/` on your machine.
2. Copy `kitchen-pipeline/` to `~/asmr-kitchen-pipeline` (the skills use that exact path).
3. Connect Higgsfield in Claude. The character picture and the kitchen picture are in `kitchen-pipeline/refs/character-6/charref_try_2.png` and `kitchen-pipeline/plates/main_v4_try_2.png`; the config also names their Higgsfield job ids, which belong to Garreth's account, so upload the two pictures to your own account and use those ids.
4. In Claude Code type `/kitchen-clip` and say which shot you want.

## Not in this repo

- The V3 course pages and PDFs the method was built from (paid material). Ask Garreth for them; `guide-notes.md` holds our own notes on them.
- The reference videos, earlier takes and judge reviews (several GB). The skill finds a new real reference for each new shot.
- The lighting rule book the team reads is the "AI Realism Guide" Claude Doc on the dashboard Resources page.
