-- Ones to watch: scoring (read-only functions).
--
-- What this is: a simple, repeatable score for how well an unposted
-- Character 6 piece is likely to do, learned from the 57 Story Wall posts
-- that went out between Nov 26 and Dec 10, 2026 (views on Instagram, with
-- the account's own level taken out).
--
-- What the history showed (log10 of views against the lane's usual):
--   who wrongs her     mother-in-law +0.55, ex +0.35, husband -0.10,
--                      nobody -0.15, parent or family -0.20, friend or coworker -0.35
--   a child is in the scene            +0.25
--   a public scene (wedding, dinner)   +0.40
--   the opening names the in-law or ex +0.10
--   the opening is about weight loss   -0.25 (story lanes only)
-- Check on the same posts, leaving each one out in turn: rank correlation
-- 0.5; the top quarter by score had a median of 20,900 views against 727
-- for the rest. Fitted on early posts and tested on later ones: 0.3.
-- So it is a lean, not a promise. Only Story Wall had enough reach to learn
-- from; the other lanes borrow its pattern.
--
-- No model call and no outside service: plain text rules, so it cannot go down.

create or replace function public.ones_to_watch_score(p_ct text, p_opening text, p_body text, p_who text)
returns table(score numeric, antagonist text, child boolean, names_them boolean, public_scene boolean, weight_opener boolean, reason text)
language sql
immutable
set search_path = public
as $fn$
with t as (
  select lower(left(btrim(coalesce(p_opening, '')), case when p_ct = 'thursday_story_video' then 120 else 300 end)) as op,
         lower(left(btrim(coalesce(p_opening, '')) || ' ' || coalesce(p_body, ''), 260)) as first,
         lower(nullif(btrim(coalesce(p_who, '')), '')) as who
), a as (
  select t.op, t.first,
    case
      when t.first ~ 'mother[- ]in[- ]law|\ymil\y|husband''?s (mom|mother)|his (mom|mother)|sister[- ]in[- ]law|in[- ]laws?' then 'mil'
      when t.first ~ '\yex\y|ex[- ]husband|my ex|divorc|he left|left me for|cheat|mistress|his new (wife|girlfriend)|ex[- ]wife' then 'ex'
      when t.first ~ '\ymy (kids?|son|daughter|children|teenager|\d+[- ]year[- ]old)\y|\ymy \d+ ?yo\y' then 'kids'
      when t.first ~ '\ymy (mom|mother|dad|father|grandm\w+|grandmother|aunt)\y' then 'mom'
      when t.first ~ '\ymy husband\y|\yhubby\y|\ymy man\y|boyfriend' then 'husband'
      when t.first ~ 'friend|bestie|coworker|co-worker|boss|sister|bridesmaid|neighbor' then 'friend'
      else 'none'
    end as rx,
    case t.who
      when 'mother-in-law' then 'mil' when 'sister-in-law' then 'mil' when 'in-laws' then 'mil'
      when 'ex-husband' then 'ex' when 'ex' then 'ex'
      when 'husband' then 'husband' when 'boyfriend' then 'husband'
      when 'mother' then 'mom' when 'father' then 'mom' when 'family' then 'mom' when 'grandmother' then 'mom'
      when 'friend' then 'friend' when 'coworker' then 'friend' when 'sister' then 'friend' when 'boss' then 'friend'
      when 'kids' then 'kids' when 'daughter' then 'kids' when 'son' then 'kids'
      when 'none' then 'none'
    end as wm
  from t
), f as (
  select
    case when a.wm is null then a.rx
         when a.wm = 'none' then (case when a.rx in ('mil', 'ex', 'kids') then a.rx else 'none' end)
         else a.wm end as ant,
    (a.first ~ '\ymy (son|daughter|kids?|baby|children|toddler|newborn)\y|second baby|\ypregnan') as child,
    (a.op ~ 'mother[- ]in[- ]law|\ymy ex\y|ex[- ]husband|\ymil\y') as names_them,
    (a.first ~ 'wedding|thanksgiving|christmas|dinner|party|restaurant|steakhouse|church|funeral|reunion|birthday|shower|in front of') as public_scene,
    (p_ct in ('story_wall_video', 'thursday_story_video') and a.op ~ '\ylost\y|pounds|lbs|nsv|non scale|weight|size|scale') as weight_opener
  from a
)
select
  round((case f.ant when 'mil' then 0.55 when 'ex' then 0.35 when 'kids' then 0 when 'husband' then -0.10
                    when 'none' then -0.15 when 'mom' then -0.20 when 'friend' then -0.35 else 0 end
       + case when f.child then 0.25 else 0 end
       + case when f.names_them then 0.10 else 0 end
       + case when f.public_scene then 0.40 else 0 end
       - case when f.weight_opener then 0.25 else 0 end)::numeric, 2) as score,
  f.ant, f.child, f.names_them, f.public_scene, f.weight_opener,
  concat_ws('; ',
    case f.ant when 'mil' then 'Mother-in-law story' when 'ex' then 'Ex story' when 'kids' then 'Story about her kids'
               when 'husband' then 'Husband story' when 'mom' then 'Parent or family story'
               when 'friend' then 'Friend or coworker story' else 'Nobody wrongs her' end,
    case when f.child then 'a child is in the scene' end,
    case when f.public_scene then 'public scene' end,
    case when f.names_them then 'opening names them' end,
    case when f.weight_opener then 'opens on weight loss' end) as reason
from f
$fn$;

comment on function public.ones_to_watch_score(text, text, text, text) is
  'Ones to watch: scores one piece of Character 6 copy from who wrongs her, a child in the scene, a public scene and the opening. Learned from Story Wall posts Nov 26 to Dec 10, 2026.';

-- Every piece in the nine active Character 6 lanes, posted or not, with its score.
create or replace function public.ones_to_watch_scored()
returns table(content_type text, content_id text, batch text, scheduler_ready boolean, posting_status text, eligible boolean,
              score numeric, antagonist text, child boolean, names_them boolean, public_scene boolean, weight_opener boolean, reason text)
language sql
stable
set search_path = public
as $fn$
with txt as (
            select 'story_wall_video'::text ct, w.content_id id, w.story_id, w.hook_text opening, w.story_text body, w.batch, w.scheduler_ready sr, w.posting_status ps, w.geelark_profile gp, w.gatekeep_status gk, w.quality_status qs from story_wall_posts w
  union all select 'thursday_story_video', t.content_id, t.story_id, t.on_screen_text, t.pinned_comment, t.batch, t.scheduler_ready, t.posting_status, t.geelark_profile, t.gatekeep_status, t.quality_status from thursday_story_video t
  union all select 'trend_format_video', t.content_id, t.story_id, t.hook_text, t.text, t.batch, t.scheduler_ready, t.posting_status, t.geelark_profile, t.gatekeep_status, t.quality_status from trend_format_video t
  union all select 'rules_list_video', r.content_id, (r.story_ids[1])::bigint, r.hook_text, r.on_screen_text, r.batch, r.scheduler_ready, r.posting_status, r.geelark_profile, r.gatekeep_status, r.quality_status from rules_list_video r
  union all select 'divorce_recovery', d.carousel_id, null, d.hook_text, concat_ws(' | ', d.slide_1, d.slide_2, d.slide_3, d.slide_4), d.batch, d.scheduler_ready, d.posting_status, d.geelark_profile, d.gatekeep_status, d.quality_status from divorce_recovery_carousel d
  union all select 'jealousy_carousel', j.carousel_id, null, j.hook_text, concat_ws(' | ', j.slide_1, j.slide_2, j.slide_3, j.slide_4), j.batch, j.scheduler_ready, j.posting_status, j.geelark_profile, j.gatekeep_status, j.quality_status from jealousy_carousels j
  union all select 'age_statement_video', s.content_id, null, concat_ws(' ', s.age_line, s.hook_text), s.habits_text, s.batch, s.scheduler_ready, s.posting_status, s.geelark_profile, s.gatekeep_status, s.quality_status from age_statement_video s
  union all select 'womens_complaints', c.carousel_id, c.story_id, c.hook_text, concat_ws(' | ', c.slide_1, c.slide_2, c.slide_3, c.slide_4), c.batch, c.scheduler_ready, c.posting_status, c.geelark_profile, c.gatekeep_status, c.quality_status from womens_complaints_carousel c
  union all select 'camera_roll_story', c.carousel_id, null, c.hook_text, concat_ws(' | ', c.slide_1, c.slide_2, c.slide_3, c.slide_4), c.batch, c.scheduler_ready, c.posting_status, c.geelark_profile, c.gatekeep_status, c.quality_status from camera_roll_story_carousel c
)
select x.ct, x.id, x.batch, coalesce(x.sr, false), x.ps,
       (x.ps is null and x.gp is null and (x.qs is null or x.qs <> 'poor')
        and (x.gk = 'approved' or (x.gk is null and x.batch like 'rmx-%'))) as eligible,
       s.score, s.antagonist, s.child, s.names_them, s.public_scene, s.weight_opener, s.reason
from txt x
left join story_bank sb on sb.id = x.story_id
cross join lateral public.ones_to_watch_score(x.ct, x.opening, x.body, sb.who_hurt_her) s
where x.id is not null
$fn$;

comment on function public.ones_to_watch_scored() is
  'Ones to watch: every piece in the active Character 6 lanes with its score. eligible = unposted, unassigned, not poor, and approved (or a remix still waiting for review).';
