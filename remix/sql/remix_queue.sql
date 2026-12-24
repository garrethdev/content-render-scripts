-- Drafts made by the weekly remix job. Nothing here is posted; a row only moves on after review.
create table if not exists public.remix_queue (
  id bigint generated always as identity primary key,
  week_end date not null,
  remix_id text not null,               -- e.g. RMX-2026-12-12-03
  remix_type text not null check (remix_type in ('account_retry','improve','hook','story')),
  source_carousel_id text not null,
  source_content_type text,
  target_content_type text,
  target_account text,                  -- suggested account, empty until scheduling
  pick_reason text,
  source_metrics jsonb,                 -- views, fb_views, skip_rate, avg_watch_s, hook_idx, watch_idx, reach_x, judge_score
  draft jsonb not null,                 -- lane fields, e.g. story_body and caption, or slide_1..9
  draft_humanized jsonb,                -- HIP output per field, with runner-up and note
  status text not null default 'pending_review' check (status in ('pending_review','approved','rejected','loaded')),
  review_note text,
  created_at timestamptz not null default now(),
  reviewed_at timestamptz,
  unique (week_end, source_carousel_id)
);
alter table public.remix_queue enable row level security;
