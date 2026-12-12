-- Ones to watch: the flag column, the predictions table, the refresh job and a view.
--
-- ones_to_watch (true or false) sits on every active Character 6 lane table,
-- next to scheduler_ready, so the scheduler can sort on it and anyone can
-- filter on it. Nothing reads it yet: until the Smart Scheduler's pool query
-- orders by it, the scheduler still takes pieces in id order.
--
-- Run it again any time (after a new batch is approved or rendered):
--   select * from refresh_ones_to_watch();

alter table public.story_wall_posts            add column if not exists ones_to_watch boolean not null default false;
alter table public.thursday_story_video        add column if not exists ones_to_watch boolean not null default false;
alter table public.trend_format_video          add column if not exists ones_to_watch boolean not null default false;
alter table public.rules_list_video            add column if not exists ones_to_watch boolean not null default false;
alter table public.divorce_recovery_carousel   add column if not exists ones_to_watch boolean not null default false;
alter table public.jealousy_carousels          add column if not exists ones_to_watch boolean not null default false;
alter table public.age_statement_video         add column if not exists ones_to_watch boolean not null default false;
alter table public.womens_complaints_carousel  add column if not exists ones_to_watch boolean not null default false;
alter table public.camera_roll_story_carousel  add column if not exists ones_to_watch boolean not null default false;

comment on column public.story_wall_posts.ones_to_watch is 'Predicted top performer. Set by refresh_ones_to_watch(); see content_predictions for the score and the reason.';

create table if not exists public.content_predictions (
  content_type   text not null,
  content_id     text not null,
  score          numeric not null,
  lane_rank      integer not null,
  lane_size      integer not null,
  ones_to_watch  boolean not null default false,
  basis          text not null,
  reason         text,
  antagonist     text,
  child          boolean,
  names_them     boolean,
  public_scene   boolean,
  weight_opener  boolean,
  batch          text,
  scheduler_ready boolean,
  model_version  text not null,
  scored_at      timestamptz not null default now(),
  primary key (content_type, content_id)
);
comment on table public.content_predictions is
  'Ones to watch: one row per scored piece. score is log10 of expected views against the lane''s usual (0.3 is about double, 1.0 about ten times). Written by refresh_ones_to_watch().';
alter table public.content_predictions enable row level security;
grant select on public.content_predictions to mcp_readonly;

create or replace function public.refresh_ones_to_watch(p_share numeric default 0.20, p_min_score numeric default 0.50)
returns table(lane text, pieces integer, flagged integer, how_sure text)
language plpgsql
set search_path = public
as $fn$
declare
  r record;
  ready_before bigint;
  ready_after bigint;
begin
  drop table if exists _otw;
  create temp table _otw on commit drop as
    select s.*,
           (row_number() over (partition by s.content_type order by s.score desc, s.scheduler_ready desc, s.content_id))::int as rk,
           (count(*) over (partition by s.content_type))::int as n,
           case
             when s.content_type = 'story_wall_video' then 'Proven on this lane'
             when s.content_type in ('thursday_story_video', 'trend_format_video', 'rules_list_video') then 'Borrowed from Story Wall, this lane has no history yet'
             else 'Pattern did not hold in this lane, not flagged'
           end as lane_basis
    from public.ones_to_watch_scored() s
    where s.eligible;

  alter table _otw add column flag boolean;
  update _otw o set flag = (o.score >= p_min_score
                            and o.rk <= ceil(p_share * o.n)
                            and o.content_type in ('story_wall_video', 'thursday_story_video', 'trend_format_video', 'rules_list_video'));

  insert into public.content_predictions as p
    (content_type, content_id, score, lane_rank, lane_size, ones_to_watch, basis, reason, antagonist, child, names_them, public_scene, weight_opener, batch, scheduler_ready, model_version, scored_at)
  select o.content_type, o.content_id, o.score, o.rk, o.n, o.flag, o.lane_basis, o.reason, o.antagonist, o.child, o.names_them, o.public_scene, o.weight_opener, o.batch, o.scheduler_ready, 'story-wall-2026-12-12', now()
  from _otw o
  on conflict (content_type, content_id) do update set
    score = excluded.score, lane_rank = excluded.lane_rank, lane_size = excluded.lane_size, ones_to_watch = excluded.ones_to_watch,
    basis = excluded.basis, reason = excluded.reason, antagonist = excluded.antagonist, child = excluded.child, names_them = excluded.names_them,
    public_scene = excluded.public_scene, weight_opener = excluded.weight_opener, batch = excluded.batch, scheduler_ready = excluded.scheduler_ready,
    model_version = excluded.model_version, scored_at = excluded.scored_at;

  -- Lane tables: touch only rows whose flag changes. The lane tables release a
  -- piece to the scheduler on any update that finds it complete, so this
  -- checks that the number of released pieces did not move, and undoes
  -- everything if it did.
  for r in
    select c.content_type, c.source_table, c.source_id_column
    from public.content_type_registry c
    where c.content_type in ('story_wall_video', 'thursday_story_video', 'trend_format_video', 'rules_list_video', 'divorce_recovery',
                             'jealousy_carousel', 'age_statement_video', 'womens_complaints', 'camera_roll_story')
  loop
    execute format('select count(*) from public.%I where scheduler_ready', r.source_table) into ready_before;
    execute format(
      'update public.%I t set ones_to_watch = o.flag from _otw o where o.content_type = %L and t.%I = o.content_id and t.ones_to_watch is distinct from o.flag',
      r.source_table, r.content_type, r.source_id_column);
    execute format(
      'update public.%I t set ones_to_watch = false where t.ones_to_watch and t.posting_status is null and not exists (select 1 from _otw o where o.content_type = %L and o.content_id = t.%I)',
      r.source_table, r.content_type, r.source_id_column);
    execute format('select count(*) from public.%I where scheduler_ready', r.source_table) into ready_after;
    if ready_after <> ready_before then
      raise exception 'ones to watch: flagging % would have released % held piece(s) to the scheduler; nothing was changed', r.source_table, ready_after - ready_before;
    end if;
  end loop;

  return query
    select o.content_type, count(*)::int, (count(*) filter (where o.flag))::int, min(o.lane_basis)
    from _otw o group by o.content_type order by o.content_type;
end
$fn$;

comment on function public.refresh_ones_to_watch(numeric, numeric) is
  'Ones to watch: rescores every unposted Character 6 piece and sets ones_to_watch on the top share of each story lane (default top 20 percent with a score of 0.5 or more). Safe to run again.';

create or replace view public.v_ones_to_watch
with (security_invoker = true) as
select p.content_type, p.content_id, p.lane_rank, p.lane_size, p.score, p.reason, p.basis, p.batch,
       p.scheduler_ready as ready_to_post, p.scored_at
from public.content_predictions p
where p.ones_to_watch
order by p.score desc, p.content_type, p.lane_rank;

comment on view public.v_ones_to_watch is 'The pieces flagged as ones to watch, best first.';
grant select on public.v_ones_to_watch to mcp_readonly;

revoke all on public.content_predictions from anon, authenticated;
revoke all on public.v_ones_to_watch from anon, authenticated;
revoke execute on function public.refresh_ones_to_watch(numeric, numeric) from public, anon, authenticated;
grant execute on function public.refresh_ones_to_watch(numeric, numeric) to service_role;
