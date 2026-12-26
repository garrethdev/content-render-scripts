# Whose Side carousel

Six cards in the Divorce Recovery card look: her photos with white text boxes.
Cards 1 to 4 use her "before" photos, cards 5 and 6 her "now" photos.

First working version, used for batch ws-v2-1226 (15 decks, table `whose_side_carousel`).
It still reads its decks and photo pools from workspace snapshot files and reuses
`renderers/divorce_recovery/render_divorce_recovery.py` for picking photos and drawing text.
To do: read rows from the table and write results back, like the other renderers.
Needs RENDER_UPLOAD_TOKEN in the environment. No secrets in this folder.
