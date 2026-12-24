-- One row per weekly remix pick with the source post's copy and, for a hook reuse, a fresh unused story.
create or replace function public.remix_sources(p_week_end date default (now() at time zone 'America/New_York')::date)
returns table(pick jsonb, source_copy jsonb, fresh_story jsonb)
language sql stable as $$
with c as (
  select * from public.remix_candidates(p_week_end)
), hooks as (
  select carousel_id, row_number() over (order by pick_rank) as n from c where remix_type = 'hook'
), fresh as (
  select sb.id, sb.title, sb.text, sb.best_line, sb.who_hurt_her, sb.theme, sb.judge_score,
         row_number() over (order by sb.judge_score desc nulls last, sb.id) as n
  from story_bank sb
  where sb.status = 'new' and coalesce(sb.judge_score, 0) >= 8 and length(coalesce(sb.text, '')) between 300 and 4000
    and not exists (select 1 from story_wall_posts w where w.story_id = sb.id)
    and not exists (select 1 from story_uses u where u.story_id = sb.id)
    and not exists (select 1 from remix_queue q where (q.draft->>'story_bank_id') = sb.id::text)
  limit 20
)
select to_jsonb(c.*),
  coalesce(
    (select jsonb_build_object('hook_text', w.hook_text, 'story_text', w.story_text, 'caption', w.caption, 'story_id', w.story_id)
       from story_wall_posts w where w.content_id = c.carousel_id limit 1),
    (select jsonb_strip_nulls(jsonb_build_object('hook_text', d.hook_text, 'slide_1', d.slide_1, 'slide_2', d.slide_2, 'slide_3', d.slide_3,
        'slide_4', d.slide_4, 'slide_5', d.slide_5, 'slide_6', d.slide_6, 'slide_7', d.slide_7, 'slide_8', d.slide_8, 'slide_9', d.slide_9,
        'sender_name', d.sender_name, 'his_text', d.his_text, 'caption', d.caption))
       from divorce_recovery_carousel d where d.content_id = c.carousel_id or d.carousel_id = c.carousel_id limit 1),
    (select jsonb_build_object('age_line', a.age_line, 'hook_text', a.hook_text, 'habits_text', a.habits_text, 'caption', a.caption)
       from age_statement_video a where a.content_id = c.carousel_id limit 1),
    (select jsonb_build_object('on_screen_text', t.on_screen_text, 'end_card', t.end_card, 'pinned_comment', t.pinned_comment, 'caption', t.caption)
       from thursday_story_video t where t.content_id = c.carousel_id limit 1),
    (select jsonb_build_object('caption', u.caption) from unified_posts u where u.content_id = c.carousel_id and u.caption is not null limit 1)
  ),
  (select jsonb_build_object('id', f.id, 'title', f.title, 'text', left(f.text, 3000), 'best_line', f.best_line, 'who_hurt_her', f.who_hurt_her, 'judge_score', f.judge_score)
     from hooks h join fresh f on f.n = h.n where h.carousel_id = c.carousel_id)
from c order by c.pick_rank
$$;
