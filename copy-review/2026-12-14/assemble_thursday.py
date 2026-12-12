import json
run1={r['id']:r for r in json.load(open('runs/run1.json'))}
drafts={x['id']:x for x in json.load(open('drafts_thursday.json'))}
T={
"TS-N01":("i'm telling my best friend that my husband gave his golf friend's wife my number because she was starting a group on a diet, and he told her i \"really needed\" it. she texts me on tuesday morning with a photo of a scale and a smiley face. i am at my desk eating a muffin. i text her back \"thank you\" and put my phone face down. that night he asks me if she has reached out yet. we split in the spring. i never joined her group. i started riding my old bike to the farmers market on saturdays, and to work twice a week. that year, i lose 30 pounds. last month, she texts me back asking what i'm up to, because she wants to try it.",
  "that night he asks me", "(rest of story below)", "third HIP pass; dropped a stray 'On Facebook' opener"),
"TS-N02":(run1['TS-N02']['text_humanized'].replace("saying her name is still up","saying my name is still up"),
  "That evening I asked him", "(end of story pinned)", "HIP pick; fixed one pronoun (her name to my name)"),
"TS-N03":("i was telling my best friend about how my husband had booked us a table for four for our anniversary, and then invited his brother and his brother's gf and he didn't tell me. he said we'd have more fun. my husband's brother talked the entire time, showing us photos of his gf's marathon. my husband said \"you know, maybe you two could train together.\" everybody was looking at me. i ordered dessert anyway. we broke up in february. the first thing i did was sign up for a spin class at 6am, because it was the only time of day nobody was asking me. and then i kept going. i lost 35 pounds that year. last month his brother's gf asked if i wanted to run a half-marathon with her.",
  "i ordered dessert anyway", "(rest of story below)", "second HIP pass runner-up; fixed 'telling us photos' to 'showing us photos'"),
"TS-N04":(run1['TS-N04']['text_humanized'], "After the marriage ended", "(end of story pinned)", "HIP pick"),
"TS-N05":("me telling my bestie that my husband had gone to his work dinner, missing my daughter's piano recital. that night he sent me a picture of himself and the woman he was with at the dinner and captioned the picture \"dream team.\" our daughter saw it before me. she was 11 years old. she asked me if she played badly. i sat on the end of her bed until she fell asleep. we split that summer. i started taking her to the park after school and walking laps while she practiced her scooter tricks. i joined a cycling class on sundays and lost 30 lbs in the year following. at her recital this spring, he sat three rows behind us and clapped the loudest.",
  "i sat on the end of her bed", "(rest of story below)", "third HIP pass"),
"TS-N06":("My husband told our friends at a barbecue that he rates women out of 10 on the beach. One of my husband's friends asked him what he would give me. He said a 4, but a 7 in a dark room. They all laughed and he was handed another beer. I went inside and washed the same bowl for 10 minutes. I did not say anything on the way home. We split up that winter. I started going to a water aerobics class at the Y because that was the only way you could exercise without people seeing your legs. Then I would lap swim. It took two years and I lost 45 pounds. This summer I ran into him at the lake and he asked if I wanted a drink.",
  "I went inside and washed", "(end of story pinned)", "third HIP pass"),
"TS-N07":(drafts['TS-N07']['text'], "i finished folding them", "(rest of story below)", "HIP kept the original in all four tries (every rewrite changed who said the warden line)"),
"TS-N08":(run1['TS-N08']['text_humanized'], "I did not call him", "(end of story pinned)", "HIP pick"),
"TS-N09":("I let my best friend know that my husband asked me to wait in the car while he went to his 20 year high school reunion. He said he'd only be an hour and that i wouldn't know anyone anyway. I sat in my car for almost 3 hours in the heat. I could see the gym doors from where I parked. When he got out, he smelled like perfume and told me it was boring. We split that spring. I started walking the trail by my house every morning and went to a strength class twice a week. I lost 40 pounds in the next 2 years. His 30 year reunion was last month, and he asked me if I wanted to be his date.",
  "We split that spring", "(rest of story below)", "third HIP pass runner-up; restored 'i wouldn't know anyone'"),
"TS-N10":(run1['TS-N10']['text_humanized'], "I asked \"Where do you go", "(end of story pinned)", "HIP pick"),
}
caps=["the rest is pinned in the comments","part 2 is in the comments","the rest of the story is in the comments","what happened next is pinned below","part 2 is pinned in the comments","the full story is in the comments","the rest is in the comments","send this to your bestie. part 2 in the comments","part 2 is in the comments","the rest is pinned in the comments"]
out=[]
for i,(k,(txt,cut,tail,note)) in enumerate(T.items()):
    txt=txt.lower()
    c=cut.lower(); pos=txt.find(c); assert pos>0,(k,cut)
    on=txt[:pos].strip(); com=txt[pos:].strip()
    for s in (txt,):
        assert '—' not in s and '–' not in s and ' & ' not in s, k
    out.append({"id":k,"lane":"thursday_story","text":txt,"on_screen":on+"\n"+tail,"comment":com,"caption":caps[i],"original":drafts[k]['text'],"meta":"Character 6 eyes-and-nose format","flag":note})
json.dump(out,open('final_thursday.json','w'),indent=1)
for o in out: print(o['id'],'|',o['on_screen'][-160:].replace('\n',' / '),'\n   >>',o['comment'][:70])
