import json
run1={r['id']:r for r in json.load(open('runs/run1.json'))}
drafts={x['id']:x for x in json.load(open('drafts_trend.json'))}
redo={
 "TF-N01":"He was eleven years married, and had forgotten it four times. He sent a card, this year, two years after the divorce, forty pounds lighter. \"He sent a card,\" my daughter said. \"Is somebody dead?\" I placed the card in the drawer next to the menus we got last night. An actual card. In the mail. With a stamp.",
 "TF-N19":"My ex-sister-in-law did this for every single holiday for the past 15 years. She told me this year \"Oh, just salad?\" And I said \"No, I'm going back for stuffing, want some?\" And she didn't know what to do with that. I went back for the stuffing. It was good stuffing."}
choice={"TF-N06":"runner","TF-N13":"runner","TF-N14":"runner","TF-N23":"runner","TF-N03":"orig","TF-N05":"orig","TF-N01":"redo","TF-N19":"redo"}
fixes={"TF-N14":[("where I'd of to have","where i had to have")],"TF-N22":[("for 14.","for $14.")],"TF-N23":[("It was like he was doing","it was like i was doing")]}
notes={"TF-N03":"HIP kept the original in all three tries (every rewrite changed who talks to the kids)","TF-N05":"HIP kept the original in all three tries (every rewrite changed what the ring does)",
 "TF-N06":"HIP runner-up used: the top pick dropped the steering wheel","TF-N13":"HIP runner-up used: the top pick garbled the socks ending","TF-N14":"HIP runner-up used, one grammar slip fixed (where i had to have)","TF-N23":"HIP runner-up used, one pronoun fixed (he to i)","TF-N22":"HIP pick, put the $ back on $14","TF-N01":"second HIP pass: the first pass changed forty pounds to ten"}
out=[]
for k,x in drafts.items():
    c=choice.get(k,"pick"); r=run1[k]
    body={"pick":r['text_humanized'],"runner":r['text_runner_up'],"orig":r['text'],"redo":redo.get(k)}[c]
    for a,b in fixes.get(k,[]):
        assert a in body,(k,a); body=body.replace(a,b)
    if x['case']=='lowercase': body=body.lower()
    text=x['hook']+" "+body.strip()
    assert '—' not in text and '–' not in text and ' & ' not in text
    out.append({"id":k,"lane":"trend_format_video","hook":x['hook'],"text":text,"original":x['text'],"caption":x['caption'],"meta":x['shape'].replace('_',' ')+", "+x['case'],"flag":notes.get(k,"")})
json.dump(out,open('final_trend.json','w'),indent=1)
for o in out: print(o['id'], o['text'][:150])
