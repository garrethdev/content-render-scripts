# Ones to watch

Marks the unposted Character 6 pieces most likely to do well, in a true or false
column called `ones_to_watch` on every active content table.

Everything lives in the database (Supabase project `qlcmgxgwpzmiebzxflai`). The
two SQL files here are the copies of what was applied. No keys are needed and
none are stored here.

## Run it

After a new batch is approved or rendered, rescore and reflag:

```sql
select * from refresh_ones_to_watch();
```

It returns one line per content type: how many pieces were scored and how many
were flagged. See the flagged pieces, best first:

```sql
select * from v_ones_to_watch;
```

Every scored piece, flagged or not, is in `content_predictions` with its score
and a plain reason.

## How the score works

The score is how many times the lane's usual views a piece is expected to get,
on a log scale (0.3 is about double, 1.0 is about ten times). It adds up a few
things read from the opening and the first lines of the story:

| What | Weight |
|---|---|
| Mother-in-law or in-laws wrong her | +0.55 |
| An ex wrongs her | +0.35 |
| Her kids are the story | 0 |
| Husband or boyfriend | -0.10 |
| Nobody wrongs her | -0.15 |
| A parent or her own family | -0.20 |
| A friend, coworker or boss | -0.35 |
| A child is in the scene | +0.25 |
| The opening names the in-law or the ex | +0.10 |
| A public scene (wedding, holiday dinner, party, restaurant) | +0.40 |
| The opening is about weight loss (Story Wall and Thursday Story only) | -0.25 |

A piece is flagged when it scores 0.5 or more and sits in the top 20 percent of
its content type. Both numbers can be changed:
`select * from refresh_ones_to_watch(0.30, 0.4);`

## What it is based on

57 Story Wall posts from Nov 26 to Dec 10, 2026, with each account's usual reach
taken out. Mother-in-law stories ran about 10 times the lane's usual views and
ex stories about 3 times. Pieces scoring 0.5 or more had a median of 31,840
views against 1,446 for the rest.

How far to trust it:

- **Story Wall:** proven on this lane. Fitted on posts before Dec 5 and tested
  on later ones, the ranking still held but loosely (rank correlation 0.3), so
  treat a flag as a lean, not a promise.
- **Thursday Story, Trend Format, Rules List:** no posts with view counts yet,
  so their flags are borrowed from Story Wall. Check them again once these
  lanes have two weeks of numbers.
- **Divorce Recovery, Jealousy, Age Statement, Womens Complaints, Camera Roll:**
  the score did not track views in these lanes, so nothing is flagged there.
  The column exists on their tables so the scheduler can sort on it everywhere.

## The scheduler

The Smart Scheduler (n8n) picks a content type by cadence, then takes pieces in
id order. It does not read `ones_to_watch` yet. To make it send flagged pieces
first, its pool query needs `order=ones_to_watch.desc,<id column>` in place of
`order=<id column>`.

## If something goes wrong

- `refresh_ones_to_watch()` undoes all of its own changes and raises an error if
  setting a flag would release a held piece to the scheduler.
- To clear every flag: `select * from refresh_ones_to_watch(0, 99);`
- The flag only marks pieces. Removing the column from a table does not change
  what is ready to post.
