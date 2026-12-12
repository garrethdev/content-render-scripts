"""Final text for the 12 Rules List pieces rewritten after the pool hook was flagged.
HIP execution 226857. Each entry: (text, source) where source is HIP pick, HIP runner-up or kept as written."""
import json
H, R, O = "HIP pick", "HIP runner-up", "kept as written"
FINAL = {
 "RL-W02": [("He thinks I wasn't trying before. I was raising two kids on four hours of sleep.", O),
            ("The ones who didn't help have the loudest voices in the end.", R),
            ("I don't owe him the story of how I did it. His girlfriend asked too. I just smiled.", O),
            ("I am 44. I was in the third row wearing a fitted dress. I didn't put the coat over my lap once.", R),
            ("What did your ex say when he first saw you?", R)],
 "RL-W03": [("\"What happened to you\" sounds like something went wrong. Nothing went wrong. I walked every night.", O),
            ("Other parents start talking to you. The same ones who used to look right past me at the fence.", O),
            ("My son heard it and asked me later if I was sick. Kids hear how adults say it, not just what they say.", O),
            ("I'm 43. I wasn't in the car this time. I was right at the fence.", H),
            ("Has anyone said what happened to you like it was a bad thing?", O)],
 "RL-W05": [("Not everyone can imagine you being small unless something is wrong with you.", H),
            ("My husband said \"she's just walking, Mom\" and went back to the game. That was the whole defense.", O),
            ("She didn't ask me. She asked him. That tells me where I stand.", R),
            ("I'm 45. I took the turkey to the table this year, without anyone helping me.", R),
            ("Was there anybody who thought you were sick when you lost weight?", H)],
 "RL-W09": [("People decide you had help or time they didn't. I walked at 5 a.m. before work.", O),
            ("\"Must be nice\" is all about them.", R),
            ("My brother laughed and changed the subject. You can't always count on family picking your side.", R),
            ("I'm 49. At Christmas I sat on the floor with my nieces for an hour and got up without grabbing the couch.", O),
            ("What's the must be nice comment you got?", O)],
 "RL-W12": [("Kids might not say anything, but they will watch your body change.", H),
            ("She asked me \"how did you do it?\" quietly in the car. And I told her the truth. Walking more and sleeping more.", R),
            ("I stopped calling myself names in front of her. She'd been listening the whole time.", O),
            ("I'm 43. We are now sharing jeans. She still takes my good pair.", R),
            ("So, what was the first thing your kids noticed?", H)],
 "RL-W13": [("Some people only care for your body when it's for someone else.", H),
            ("My husband laughed and picked up the ham. I looked around to see who laughed.", R),
            ("My body doesn't belong to anyone at that table.", H),
            ("I'm 46. First time in 10 years wearing my shirt tucked in with jeans at Easter.", H),
            ("Did you ever hear that you shouldn't lose too much?", H)],
 "RL-W14": [("He never really looked at me. Ten years married and he walked right by.", O),
            ("He said \"you look different\" when I named him, as if it was a complaint.", R),
            ("And his girlfriend was right there and said nothing.", R),
            ("I'm 48. I walked out carrying both bags in one hand.", O),
            ("Has anyone you knew walked right past you after?", O)],
 "RL-W15": [("Some people are waiting for you to fail. They'll say it out loud if they think you can't hear.", O),
            ("My mom never disagreed. \"We'll see,\" she replied. I heard that, too.", R),
            ("It's not about proving anyone wrong. It's about keeping my own speed.", R),
            ("I'm 45. Played the whole volleyball game at this year's reunion.", H),
            ("Who in your family is waiting for you to gain it back?", O)],
 "RL-W18": [("People will look at you different and people will look at him different.", R),
            ("My husband laughed it off and went to get another drink. We talked about it in the car for an hour.", O),
            ("They won't see me until I'm small. That's their fault, not mine.", R),
            ("I'm 45 and I danced with him at that party and my dress never went up.", R),
            ("Did anyone think you were someone new?", O)],
 "RL-W19": [("People assume you lost weight for a man. I did it so I could keep up with my kids.", O),
            ("My ex was standing behind her and didn't say a word. He didn't have to.", O),
            ("I used to explain things at the door, but no more.", R),
            ("I'm 46. I opened the door in jeans I couldn't zip two years ago and said \"the kids are ready.\"", O),
            ("Were people thinking that you were doing it for someone?", H)],
 "RL-W21": [("The same office that lectured me every visit now asks me for tips.", O),
            ("The nurse used to sigh when I stepped on the scale. This time she said \"nice\" and wrote it down.", O),
            ("I haven't gone to another doctor, but the way they talk to me has changed. That's saying something.", H),
            ("I'm 49. I sat on the exam table and didn't hold my breath.", O),
            ("Did your doctor treat you differently after?", O)],
 "RL-W22": [("Your kids notice everything you sat out. He'd been counting.", O),
            ("Strangers do not care. Not a single person from the pool looked up.", R),
            ("My husband was on the lounge chair and just gave me a thumbs up. That was enough.", O),
            ("I'm 44. This summer I did a cannonball. My son gave me a 9.", R),
            ("What did your kids notice you sitting out?", O)],
}
drafts = {d["id"]: d for d in json.load(open("drafts.json"))}
out = []
for pid, parts in FINAL.items():
    n = {s: sum(1 for _, x in parts if x == s) for s in (H, R, O)}
    pl = lambda k, w: f"{k} {w}" + ("" if k == 1 else "s")
    summ = ", ".join(b for b in [pl(n[H], "HIP pick"), pl(n[R], "runner-up"), (f"{n[O]} kept as written" if n[O] else "")] if b)
    out.append({"id": pid, "lane": "rules_list_video", "hook": drafts[pid]["hook"],
                "slides": [f"{i}. {parts[i-1][0]}" for i in (1, 2, 3)] + [parts[3][0]],
                "caption": parts[4][0], "meta": "video, rewritten after your pool note",
                "flag": "Rewritten: the hook is a named person's words about her weight loss, and the list follows from it. Through HIP: " + summ + ". Where HIP changed the meaning I used the runner-up or my draft."})
s = json.dumps(out, ensure_ascii=False)
assert "&" not in s and "—" not in s and "–" not in s
json.dump(out, open("final_fixes.json", "w"), indent=1, ensure_ascii=False)
print(len(out))
