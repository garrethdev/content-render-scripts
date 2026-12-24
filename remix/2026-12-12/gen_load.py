import json
d={x['id']:x for x in json.load(open('final.json'))}
q=lambda s: "NULL" if s is None else "$q$"+s+"$q$"
B="rmx-20261212"
NOTE="Remix approved by Garreth on the review page 2026-12-12 (%s, remix of %s)."
out=["begin;"]
# Story Walls with new copy: render needed
sw=[("RMX-A1","SW-184",4,"Mazzy Star - Quiet, The Winter Harbor",10630),
    ("RMX-B4","SW-185",6,"Adrián Berenguer - Little Things",None),
    ("RMX-D1","SW-186",7,"Mazzy Star - Fade Into You",None),
    ("RMX-D2","SW-187",28,"ALOHI STYLE - Cozy at Home",None)]
for rid,cid,clip,music,sid in sw:
    f=d[rid]['fields']
    out.append(f"insert into story_wall_posts (content_id,batch,character,pillar,story_id,story_text,hook_text,clip_no,caption,music,gatekeep_notes,scheduler_ready) values ({q(cid)},'{B}','Character 6','story_wall_video',{sid or 'NULL'},{q(f['story_text'])},{q(f['hook_text'])},{clip},{q(f['caption'])},{q(music)},{q(NOTE%(rid,d[rid]['source'])+' Not rendered yet.')},false);")
# Story Wall retry: same video, new caption
f=d['RMX-C1']['fields']
out.append(f"""insert into story_wall_posts (content_id,batch,character,pillar,story_id,story_text,hook_text,clip_no,shirt_color,shade_pct,video_url,render_status,rendered_at,caption,music,gatekeep_status,gatekeep_notes,gatekeep_reviewed_at,scheduler_ready,rendition,rendition_of)
select 'SW-188','{B}',character,pillar,story_id,story_text,hook_text,clip_no,shirt_color,shade_pct,video_url,render_status,rendered_at,{q(f['caption'])},music,'approved',{q(NOTE%('RMX-C1','SW-067')+' Account retry: same video, new caption. Post on an account other than the original (Profile 9).')},now(),false,'account_retry','SW-067' from story_wall_posts where content_id='SW-067';""")
# Divorce Recovery new decks
drc=[("RMX-A3","DRC-0235","Dionne Warwick - Walk On By","10:14 PM",73874),
     ("RMX-A4","DRC-0236","The Weeknd - Save Your Tears","9:37 PM",4438)]
for rid,cid,music,t,sid in drc:
    f=d[rid]['fields']
    slides=[{"n":1,"role":"hook","text":f['slide_1']},
            {"n":2,"role":"his_text","time":t,"her_line":f['slide_2'],"his_text":f['his_text'],"sender_name":f['sender_name']}]
    for k in range(3,8):
        slides.append({"n":k,"role":"story","text":f[f'slide_{k}'],"photo":"after" if k>=6 else "before"})
    slides[-1]["caption"]=f['caption']
    deck={"slides":slides,"caption":f['caption'],"story_id":sid,"slide_count":7,"source":"weekly remix "+rid,"remix_of":d[rid]['source']}
    cols="carousel_id,pillar,character,deck,hook_text,slide_1,slide_2,slide_3,slide_4,slide_5,slide_6,slide_7,slide_count,sender_name,message_time,his_text,caption,music,status,render_status,batch,gatekeep_notes,scheduler_ready"
    vals=[q(cid),"'divorce_recovery'","'Character 6'",q(json.dumps(deck,ensure_ascii=False))+"::jsonb",q(f['hook_text'])]+[q(f[f'slide_{k}']) for k in range(1,8)]+["7",q(f['sender_name']),q(t),q(f['his_text']),q(f['caption']),q(music),"'scripted'","'pending'",f"'{B}'",q(NOTE%(rid,d[rid]['source'])+' Not rendered yet.'),"false"]
    out.append(f"insert into divorce_recovery_carousel ({cols}) values ({','.join(vals)});")
    out.append(f"insert into story_uses (story_id,lane,status,deck_ref,note,used_at) values ({sid},'divorce_recovery','used',{q(cid)},'weekly remix hook reuse',now());")
out.append(f"insert into story_uses (story_id,lane,status,deck_ref,note,used_at) values (10630,'story_wall_video','used','SW-184','weekly remix hook reuse',now());")
# Divorce Recovery retry
f=d['RMX-C3']['fields']
out.append(f"""insert into divorce_recovery_carousel (carousel_id,pillar,character,deck,hook_text,slide_1,slide_2,slide_3,slide_4,slide_5,slide_6,slide_7,slide_8,slide_9,slide_count,sender_name,message_time,his_text,slide_1_url,slide_2_url,slide_3_url,slide_4_url,slide_5_url,slide_6_url,slide_7_url,slide_8_url,slide_9_url,source_images,caption,music,status,render_status,rendered_at,batch,gatekeep_status,gatekeep_notes,gatekeep_reviewed_at,scheduler_ready)
select 'DRC-0237',pillar,character,deck,hook_text,slide_1,slide_2,slide_3,slide_4,slide_5,slide_6,slide_7,slide_8,slide_9,slide_count,sender_name,message_time,his_text,slide_1_url,slide_2_url,slide_3_url,slide_4_url,slide_5_url,slide_6_url,slide_7_url,slide_8_url,slide_9_url,source_images,{q(f['caption'])},music,status,render_status,rendered_at,'{B}','approved',{q(NOTE%('RMX-C3','DRC-0225')+' Account retry: same slides, new caption. Post on an account other than the original (Profile 9).')},now(),false from divorce_recovery_carousel where carousel_id='DRC-0225';""")
# Age Statement retry
f=d['RMX-C2']['fields']
out.append(f"""insert into age_statement_video (content_id,batch,character,pillar,age,age_line,hook_text,habits,habits_text,caption,judge_total,judge_passed,judge_scores,clip_id,clip_key,video_url,render_status,rendered_at,music,gatekeep_status,gatekeep_notes,gatekeep_reviewed_at,scheduler_ready)
select 'AS-222507-2R','{B}',character,pillar,age,age_line,hook_text,habits,habits_text,{q(f['caption'])},judge_total,judge_passed,judge_scores,clip_id,clip_key,video_url,render_status,rendered_at,music,'approved',{q(NOTE%('RMX-C2','AS-222507-2')+' Account retry: same video, new caption. Post on an account other than the original (Profile 64).')},now(),false from age_statement_video where content_id='AS-222507-2';""")
# Thursday Story
ts=[("RMX-B1","TS-R01","glasses","Gregory Alan Isakov - Amsterdam"),
    ("RMX-B2","TS-R02","teal","Cordelia - Little Life"),
    ("RMX-B5","TS-R03","glasses","Beyoncé - BREAK MY SOUL")]
for rid,cid,clip,music in ts:
    f=d[rid]['fields']
    assert f['on_screen_text'].startswith("i'm telling my best friend")
    on=f['on_screen_text']+"\n"+f['end_card']
    out.append(f"insert into thursday_story_video (content_id,batch,character,pillar,clip,on_screen_text,end_card,pinned_comment,caption,music,humanize_note,scheduler_ready) values ({q(cid)},'{B}','Character 6','thursday_story_video',{q(clip)},{q(on)},'(the ending is pinned)',{q(f['pinned_comment'])},{q(f['caption'])},{q(music)},{q(NOTE%(rid,d[rid]['source'])+' Not rendered yet.')},false);")
# remix_queue: record the 12 as approved, loaded
m={"RMX-A1":"SW-184","RMX-B4":"SW-185","RMX-D1":"SW-186","RMX-D2":"SW-187","RMX-C1":"SW-188","RMX-A3":"DRC-0235","RMX-A4":"DRC-0236","RMX-C3":"DRC-0237","RMX-C2":"AS-222507-2R","RMX-B1":"TS-R01","RMX-B2":"TS-R02","RMX-B5":"TS-R03"}
T={"a":"hook","b":"story","c":"account_retry","d":"improve"}
for rid,x in d.items():
    out.append(f"insert into remix_queue (week_end,remix_id,remix_type,source_carousel_id,target_content_type,draft,status,review_note,reviewed_at) values ('2026-12-12',{q(rid)},'{T[x['rtype']]}',{q(x['source'])},{q(x['lane'])},{q(json.dumps(x['fields'],ensure_ascii=False))}::jsonb,'loaded',{q('Approved by Garreth 2026-12-12, loaded as '+m[rid])},now()) on conflict (week_end,source_carousel_id) do update set status='loaded', draft=excluded.draft, review_note=excluded.review_note, reviewed_at=now();")
out.append("commit;")
s="\n".join(out)
assert '—' not in s and '–' not in s
open('load/load_remix_20261212.sql','w').write(s)
print(len(out), len(s))
