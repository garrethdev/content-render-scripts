-- Weekly remix picker for Peptide Miracles (spec: remix_rules.md).
-- Looks at IG posts from the 7 days before p_week_end (America/New_York) and returns 10 to 15 sources.
-- remix_type: account_retry (c), improve (d), hook (a), story (b). Each source is used once.
create or replace function public.remix_candidates(p_week_end date default (now() at time zone 'America/New_York')::date)
returns table(pick_rank int, remix_type text, carousel_id text, content_type text, account text,
              views bigint, fb_views bigint, skip_rate numeric, avg_watch_s numeric,
              hook_idx numeric, watch_idx numeric, reach_x numeric, judge_score int, reason text)
language sql stable as $$
with win as (
  select (p_week_end - 7)::timestamp at time zone 'America/New_York' as t0,
         p_week_end::timestamp at time zone 'America/New_York' as t1
), ct as (
  select distinct on (content_id) content_id, content_type from unified_posts
  where content_type is not null order by content_id, posting_date desc
), ig as (
  select distinct on (p.carousel_id) p.carousel_id, p.account, p.views, p.skip_rate, p.avg_watch_ms, p.judge_score,
         coalesce(ct.content_type, split_part(p.carousel_id, '-', 1)) as content_type
  from post_performance p cross join win
  left join ct on ct.content_id = p.carousel_id
  where p.posted_at >= win.t0 and p.posted_at < win.t1 and p.carousel_id is not null
    and p.skip_rate > 0 and p.avg_watch_ms > 0
  order by p.carousel_id, p.views desc
), ig_ok as (
  -- retired lanes never come back
  select * from ig where content_type not in ('kitchen_quote_video','viral_theories','journey_3slide','comparison_carousel','KQV','VTS','J3')
), med as (
  select content_type,
         percentile_cont(0.5) within group (order by skip_rate) as skip_med,
         percentile_cont(0.5) within group (order by avg_watch_ms) as watch_med
  from ig_ok group by content_type
), fb as (
  select f.carousel_id, max(f.views) as fb_views from fb_post_performance f cross join win
  where f.posted_at >= win.t0 and f.posted_at < win.t1 group by f.carousel_id
), acct as (
  select username, max(median_28d) as median_28d from v_account_health_v3 where platform ilike 'instagram%' group by username
), s as (
  select i.*, coalesce(fb.fb_views, 0) as fb_views,
    round((m.skip_med / i.skip_rate)::numeric, 2) as hook_idx,
    round((i.avg_watch_ms / nullif(m.watch_med, 0))::numeric, 2) as watch_idx,
    round((i.views / greatest(coalesce(a.median_28d, 1), 1))::numeric, 2) as reach_x
  from ig_ok i join med m using (content_type)
  left join fb on fb.carousel_id = i.carousel_id
  left join acct a on a.username = i.account
), pc as (  -- c: good piece, weak reach. Strong hook and watch on IG, or big on FB, but no lift on IG.
  select s.*, 'account_retry'::text as typ, row_number() over (order by fb_views desc, hook_idx desc) as rn from s
  where reach_x <= 1.5 and ((hook_idx >= 1.25 and watch_idx >= 1.0) or fb_views >= 5000)
  order by fb_views desc, hook_idx desc limit 4
), pd as (  -- d: big views but watch time not much above the lane, so there is room to improve
  select s.*, 'improve'::text, row_number() over (order by watch_idx) from s
  where views >= 5000 and watch_idx < 1.5 and carousel_id not in (select carousel_id from pc)
  order by watch_idx limit 3
), pa as (  -- a: people stopped scrolling, reuse the hook on new copy
  select s.*, 'hook'::text, row_number() over (order by hook_idx desc) from s
  where hook_idx >= 1.6 and views >= 1000
    and carousel_id not like '%.%'  -- a rendition (.01) is already a reused hook
    and carousel_id not in (select carousel_id from pc union all select carousel_id from pd)
  order by hook_idx desc limit 3
), pb as (  -- b: people watched to the end, retell the story in another format
  select s.*, 'story'::text, row_number() over (order by watch_idx desc) from s
  where watch_idx >= 1.8 and views >= 1000
    and carousel_id not in (select carousel_id from pc union all select carousel_id from pd union all select carousel_id from pa)
  order by watch_idx desc limit 4
), picked as (
  select * from pc union all select * from pd union all select * from pa union all select * from pb
), fill as (  -- if under 10, relax one step: best remaining by hook times watch, at 500 views or more
  select s.*, case when hook_idx >= watch_idx then 'hook' else 'story' end, row_number() over (order by hook_idx * watch_idx desc) from s
  where views >= 500 and hook_idx >= 1.2 and watch_idx >= 1.2
    and carousel_id not in (select carousel_id from picked)
  order by hook_idx * watch_idx desc
  limit greatest(0, 10 - (select count(*) from picked))
), allp as (
  select *, false as relaxed from picked union all select *, true from fill
)
select (row_number() over (order by case typ when 'account_retry' then 1 when 'improve' then 2 when 'hook' then 3 else 4 end, relaxed, rn))::int,
  typ, carousel_id, content_type, account, views, fb_views, skip_rate, round(avg_watch_ms / 1000.0, 1),
  hook_idx, watch_idx, reach_x, judge_score,
  case typ
    when 'account_retry' then case when fb_views >= 5000 then 'did ' || fb_views || ' views on FB but only ' || views || ' on IG, retry on a fresh account'
                                   else 'hook and watch time beat the lane median but reach stayed at the account baseline, retry on a fresh account' end
    when 'improve' then 'big views, but watch time only ' || watch_idx || 'x the lane median, fix the slow part and repost'
    when 'hook' then 'skip rate ' || skip_rate || '% against a lane median ' || round((skip_rate * hook_idx)::numeric, 1) || '%, reuse the hook on new copy'
    else 'watch time ' || watch_idx || 'x the lane median, retell the story in another format' end
  || case when relaxed then ' (filled in under relaxed rules)' else '' end
from allp
order by 1
limit 15
$$;
