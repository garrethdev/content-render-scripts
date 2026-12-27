# Whose Side carousel

Six cards in the Divorce Recovery card look: a photo with white text boxes.

- Card 1: cover photo of her.
- Cards 2 to 4: her "before" photos. One or two per deck are swapped for a nature or food photo, so a deck is not only pictures of her.
- Cards 5 and 6: her now, from the older real-looking set (story-basis After). Card 6 is full length.

Run:

    python render_whose_side.py --decks decks.json --photos photos.json --extras extras.json --out out/ --upload

- `decks.json`: content_id and the six card lines per deck.
- `photos.json`: Character 6 rows of `carousel_images`.
- `extras.json`: the photos with no person in them, each tagged nature or food.

Still to do: read decks and photos from the database and write results back to `whose_side_carousel`, like the other renderers. Today those come in as files.
Needs RENDER_UPLOAD_TOKEN in the environment for `--upload`. No secrets in this folder.
