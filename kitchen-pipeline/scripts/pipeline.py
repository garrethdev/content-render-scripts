#!/usr/bin/env python3
"""Kitchen ASMR b-roll pipeline.

Everything reads config/pipeline.json. Generation itself (images, Seedance) is
submitted by the orchestrating agent through the Higgsfield connector; this
script builds the prompts, records each run, does post-production, samples
frames for the judge and keeps the knowledge log.

  pipeline.py prompt plate
  pipeline.py prompt image <shot_id> [--wardrobe N]
  pipeline.py prompt video <shot_id>
  pipeline.py post <in.mp4> <out.mp4>
  pipeline.py share <post.mp4> <small.mp4>
  pipeline.py frames <in.mp4> <out_dir> [-n 8]
  pipeline.py record <stage> <shot_id> key=value ...
  pipeline.py learn "<section heading>" <decided|tested|research|assumption> "<text>"
  pipeline.py show
"""
import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, "config", "pipeline.json")
KNOWLEDGE = os.path.join(ROOT, "KNOWLEDGE.md")
RUNS = os.path.join(ROOT, "runs", "runs.jsonl")


def load():
    with open(CONFIG) as f:
        return json.load(f)


def shot(cfg, shot_id):
    for s in cfg["shots"]:
        if s["id"] == shot_id:
            return s
    sys.exit("No shot '%s'. Shots: %s" % (shot_id, ", ".join(s["id"] for s in cfg["shots"])))


def ffmpeg_path():
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        sys.exit("ffmpeg not found. Install imageio-ffmpeg or put ffmpeg on PATH.")


# ---------------------------------------------------------------- prompts

def look_text(cfg):
    look = cfg["look"]
    if look.get("target"):
        return look["target"]
    return " ".join(g + "." for g in look["working_goals"])


def _light(cfg):
    L = cfg["look"]["lighting"]
    return " ".join([L["rule"], L["what_it_looks_like"], L["practicals"], L["imperfection"], cfg["look"]["camera_feel"]["text"]])


def _room(cfg, all_items=False):
    k = cfg["kitchen"]
    wear = k["lived_in_details"]["items"]
    lead = "The kitchen is clean and tidy and really used. Its only signs of use are small: " if all_items else "The kitchen is clean and tidy and really used. Its only signs of use are small, and wherever they fall inside the frame it shows: "
    return k["description"] + " " + " ".join(k["fixed_fixtures"]) + " " + lead + "; ".join(wear) + ". Nothing is dirty, piled up or spilled."


def plate_prompt(cfg):
    """Master plate of the empty kitchen. References: a library kitchen photo for materials, then the Three.js empty room view."""
    im = cfg["image_stage"]
    return "\n".join([
        "The first reference photo shows the materials and style of this kitchen. The second reference image is a rough 3D layout of the whole room. Match the layout exactly: the window, the sink, the range, the hood, the fridge, the island and the pendants sit exactly where it shows them, seen from the same camera. Take no colour, light or surface from the layout. The third and fourth reference photos are real kitchens that people live in. Match how lived-in, used and imperfect they are, and how an ordinary phone photo of a kitchen looks. Copy none of their layout, cabinets or objects. Make a photo of this kitchen with nobody in it, as it looks in the middle of an ordinary day.",
        im["realism_anchor"],
        _room(cfg, all_items=True),
        _light(cfg),
        "Wood grain on the cabinets, veining in the marble, grout lines between the tiles, small scuffs on the steel, a few crumbs on the counter. Fine film grain across the whole frame.",
        look_text(cfg),
    ])


def image_prompt(cfg, shot_id, wardrobe=0):
    """Reference order: face photos (if she is in the shot), the master plate of the kitchen, then the layout frame.
    Follows the bible: flaws designed in, skin with pores, anti-polish, lighting as its own sentence, 3 to 5 named objects."""
    s = shot(cfg, shot_id)
    ch, im, k = cfg["character"], cfg["image_stage"], cfg["kitchen"]
    has_person = s.get("person", "her") != "none"
    plate = "is the master photo of her kitchen. It is the same room: keep every fixture, lamp and object exactly where the master shows it, with the same shapes."
    layout = "The last reference image is a rough 3D layout of this exact shot. Match its camera angle, its framing and where each thing sits. Take no colour, light, surface or figure style from it."
    parts = []
    if has_person:
        parts.append("The first two reference photos show her face. Her face in the new photo matches them exactly: same eyes, brows, nose, mouth, jaw, face width, freckles and skin. The third reference image " + plate + " " + layout + " Make a new photo.")
    else:
        parts.append("The first reference image " + plate + " " + layout + " Make a new photo with no person in it.")
    parts.append(im["realism_anchor"])
    if has_person:
        parts.append("%s She wears a %s." % (ch["description"], ch["wardrobe_options"][wardrobe % len(ch["wardrobe_options"])]))
    parts.append(s["action"])
    if s.get("arc"):
        parts.append("Her face: " + s["arc"].split(".")[0] + ".")
    parts.append(s["framing"] + " Vertical 9:16 frame.")
    parts.append((k["description"] + " " + " ".join(k["fixed_fixtures"]) + " " + s.get("on_the_island", "")).strip())
    if s.get("clutter"):
        parts.append("The kitchen is clean and tidy and really used. In this frame its signs of use are: " + "; ".join(s["clutter"]) + ". Nothing is dirty, piled up or spilled.")
    parts.append(_light(cfg))
    parts.append(im["texture_finish"] if has_person else im["texture_finish_no_person"])
    return "\n".join(parts)


def video_prompt(cfg, shot_id, figure=True, layout=False):
    """The eight bible blocks, in order: skin, anti-polish, lighting, clutter, camera, emotional arc, consistency anchor, exclusions.
    Medias: @Image1 the passing still, @Image2 a library face photo (not for shots without her), @Video1 the Three.js layout clip."""
    s = shot(cfg, shot_id)
    b = cfg["video_stage"]["prompt_blocks"]
    has_person = s.get("person", "her") != "none"
    secs = cfg["output"]["clip_seconds"]
    if layout:
        parts = [(b["scene"] if has_person else b["scene_no_person"]).format(seconds=secs) + " " + s.get("motion", s["action"])]
    else:  # the still is the start frame, no layout clip; @Image1 is then the face photo
        parts = [b["scene_start"].format(seconds=secs) + " " + s.get("motion", s["action"]).replace("@Image1", "the first frame")]
    if has_person:
        parts.append(b["skin"])                                               # 1 skin texture
    parts.append(b["anti_polish"])                                            # 2 anti-polish
    parts.append(b["lighting"] if has_person else b["lighting_no_person"])    # 3 lighting
    if s.get("clutter"):
        if layout:
            parts.append(b["clutter_lead"] + "; ".join(s["clutter"]) + ".")  # 4 clutter
        else:  # naming objects that are not in the still made Seedance add them (a cable and a tablet appeared)
            parts.append("The small lived-in things in the frame stay exactly where the first frame shows them, and nothing new is added.")
    parts.append(s["camera"] + (" " + b["camera_layout"] if layout else ""))  # 5 camera
    if s.get("arc"):
        parts.append(s["arc"])                                                # 6 emotional arc
    parts.append((b["anchor"] if layout else b["anchor_start"]) if has_person else b["anchor_no_person"])  # 7 consistency anchor
    parts.append(b["exclusions"])                                             # 8 exclusions
    return "\n".join(parts)


def video_prompt_v3(cfg, shot_id, video=True):
    """The guide's method in the official Seedance 2.5 prompt structure: asset mapping, one-sentence summary,
    timed action, details that stay the same, sound. Medias: image_references [character reference, kitchen picture],
    video_references [the real clip for the shot]. For a shot with no person: image_references [kitchen picture].
    A shot with v3.hands_only gets no line about her face, eyes or the wider room (those lines grew a face and pulled
    the camera back to the wall), only her hand and the counter top."""
    s = shot(cfg, shot_id)
    v, b = s["v3"], cfg["video_stage"]["v3"]["blocks"]
    has_person = s.get("person", "her") != "none"
    hands = bool(v.get("hands_only"))
    secs = v.get("seconds", cfg["output"]["clip_seconds"])  # a shot may set its own length (the 10 second batch)
    parts = []
    if has_person and hands:
        parts += [b["image1_hands"], b["image2_hands"].format(where=v.get("where", "")).strip()]
        if video:
            parts.append(b["video1_hands"])
    elif has_person:
        parts += [b["image1"], b["image2"].format(where=v.get("where", "")).strip()]
        if video:
            # own_framing: the reference is borrowed for style and performance only; its framing is not wanted
            t = b["video1"].replace("the framing, ", "") if v.get("own_framing") else b["video1"]
            if v.get("style_only"):  # reference shows a different action: take how it is filmed and how a real person holds herself, not what she does
                a, z = t.index("Also take"), t.index("The person,")
                t = t[:a] + "Also take from @Video1 how a real person stands and breathes on camera: the small shifts of weight, the natural blinking and eye movement. What she does with her hands comes only from this text, not from @Video1. " + t[z:]
            if v.get("eyes_down"):  # a glance failed three times (white eyes); the reference shows no face
                t = t.replace("the eye movement and blinking", "the blinking")
            if v.get("blink_in_beats"):
                t = t.replace(": the small shifts of weight, the natural blinking and eye movement", ": the small shifts of weight").replace("the eye movement and blinking, ", "").replace("the blinking, ", "")
            parts.append(t)
    else:
        parts.append(b["image2_no_person"])
        if video:
            parts.append(b["video1_no_person"])
    parts.append(b["summary"].format(seconds=secs, summary=v["summary"]))
    parts.append(v["beats"])
    parts.append(v["framing"])
    parts.append(b["camera"])
    parts.append(v.get("lighting") or (b["lighting"] if (has_person and not hands) else b["lighting_no_person"]))  # a shot from another angle names its own light direction
    if has_person and not hands:
        parts.append(b["skin"])
    parts.append(b["anti_polish"] + ("" if hands else " " + b["background"]))
    if has_person:
        parts.append(b["anchor_hands"] if hands else b["anchor"] + ("" if v.get("blink_in_beats") else " " + b.get("alive", "")))  # blink_in_beats: the beats hold the only blink line
    parts.append(b["sound"])
    return "\n".join(parts)


# ---------------------------------------------------------------- post

def post(cfg, src, dst):
    p, out = cfg["post"], cfg["output"]
    W, H = out["final_size"]
    E = __import__("os").environ  # per-shot reframe override for the finish (PIPELINE_ZOOM, PIPELINE_OX, PIPELINE_OY)
    z = float(E.get("PIPELINE_ZOOM", p["reframe"]["zoom"]))
    sw, sh = int(round(W * z / 2) * 2), int(round(H * z / 2) * 2)
    ox = float(E.get("PIPELINE_OX", p["reframe"]["offset_x"])) * W
    oy = float(E.get("PIPELINE_OY", p["reframe"]["offset_y"])) * H
    a, per = p["drift"]["amplitude_px"], p["drift"]["period_s"]
    margin_x, margin_y = (sw - W) / 2.0, (sh - H) / 2.0
    if abs(ox) + a > margin_x or abs(oy) + a > margin_y:  # a is 0 when the camera is fixed
        sys.exit("Reframe offset plus drift is larger than the zoom margin. Raise zoom or lower the offset.")
    x = "%.2f+%.2f+%d*sin(2*PI*t/%.2f)" % (margin_x, ox, a, per)
    y = "%.2f+%.2f+%d*cos(2*PI*t/%.2f)" % (margin_y, oy, a, per * 1.37)
    vf = []
    g = p.get("grade")
    vf += [
        "scale=%d:%d:flags=lanczos" % (sw, sh),
        "crop=%d:%d:x='%s':y='%s'" % (W, H, x, y),
    ]
    cc = p.get("capcut_realism")
    if cc and cc.get("on"):  # the guide author's CapCut realism settings, translated; replaces our tone curve and warm grade
        f = cc["ffmpeg"]
        vf.append("eq=saturation=%.3f" % f["saturation"])
        vf.append("colorchannelmixer=rr=%.3f:gg=%.3f:bb=%.3f" % (f["red_gain"], f["green_gain"], f["blue_gain"]))
        vf.append("curves=all='%s'" % f["curve"])  # net tone curve, always the last tone step
    else:
        vf.append("curves=all='0/%.3f 1/%.3f'" % (p["tone"]["black_lift"], p["tone"]["white_ceiling"]))
        if g:
            vf.append("colorchannelmixer=rr=%.3f:bb=%.3f" % (g["warm_red_gain"], g["warm_blue_gain"]))
    if p.get("chroma_shift_px"):
        c = int(p["chroma_shift_px"])
        vf.append("rgbashift=rh=%d:bh=%d" % (c, -c))
    if p["soften"]["unsharp_amount"]:
        vf.append("unsharp=5:5:%.2f:5:5:0" % p["soften"]["unsharp_amount"])
    if p.get("vignette", {}).get("angle"):  # None = off
        vf.append("vignette=angle=%s" % p["vignette"]["angle"])
    flags = "t+u" if p["grain"]["temporal"] else "u"
    vf.append("noise=alls=%d:allf=%s" % (p["grain"]["strength"], flags))
    vf.append("fps=%d" % out["fps"])
    vf.append("format=%s" % p["encode"]["pix_fmt"])
    cmd = [ffmpeg_path(), "-y", "-loglevel", "error", "-ss", str(__import__("os").environ.get("PIPELINE_TRIM", p.get("trim_start_seconds", 0))), "-i", src, "-vf", ",".join(vf)]
    cmd += ["-an"] if not out["audio"] else ["-c:a", "aac"]
    cmd += ["-c:v", "libx264", "-crf", str(p["encode"]["crf"]), "-preset", p["encode"]["preset"], "-movflags", "+faststart", dst]
    os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
    subprocess.run(cmd, check=True)
    print("post ->", dst)
    return ",".join(vf)


def share(cfg, src, dst):
    """Upload-strength copy: small enough to send, and the version to judge grain on."""
    sc = cfg["post"]["share_copy"]
    rate = ["-crf", str(sc["crf"])] if sc.get("crf") is not None else ["-b:v", sc["bitrate"]]  # crf keeps grain in fast-moving frames
    cmd = [ffmpeg_path(), "-y", "-loglevel", "error", "-i", src, "-c:v", "libx264"] + rate + [
           "-maxrate", sc["maxrate"], "-bufsize", sc["bufsize"], "-preset", "slow"] + (["-tune", sc["tune"]] if sc.get("tune") else []) + ["-g", "240", "-x264-params", "scenecut=0", "-pix_fmt", "yuv420p",  # one keyframe: no starved keyframe at the end
           "-an", "-movflags", "+faststart", dst]
    subprocess.run(cmd, check=True)
    print("share ->", dst, "%.1f MB" % (os.path.getsize(dst) / 1e6))


# ---------------------------------------------------------------- frames

def frames(src, out_dir, n=8):
    import cv2
    from PIL import Image
    os.makedirs(out_dir, exist_ok=True)
    cap = cv2.VideoCapture(src)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 0
    w, h = int(cap.get(3)), int(cap.get(4))
    idxs = [int(round(i * (total - 1) / max(n - 1, 1))) for i in range(n)]
    paths = []
    for k, idx in enumerate(idxs):
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, fr = cap.read()
        if not ok:
            continue
        path = os.path.join(out_dir, "f%02d.jpg" % k)
        cv2.imwrite(path, fr, [cv2.IMWRITE_JPEG_QUALITY, 92])
        paths.append(path)
    cap.release()
    th = 640
    ims = [Image.open(p) for p in paths]
    ims = [im.resize((int(im.width * th / im.height), th)) for im in ims]
    cols = 4
    rows = (len(ims) + cols - 1) // cols
    cw = ims[0].width if ims else 0
    sheet = Image.new("RGB", (cols * cw + (cols - 1) * 6, rows * th + (rows - 1) * 6), "white")
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * (cw + 6), (i // cols) * (th + 6)))
    sheet_path = os.path.join(out_dir, "sheet.jpg")
    sheet.save(sheet_path, quality=88)
    print("%s: %dx%d, %.2f fps, %d frames, %.2fs" % (os.path.basename(src), w, h, fps, total, total / fps if fps else 0))
    print("frames ->", out_dir, "| sheet ->", sheet_path)
    return {"width": w, "height": h, "fps": fps, "frames": total, "sheet": sheet_path}


# ---------------------------------------------------------------- records

def record(stage, shot_id, pairs):
    os.makedirs(os.path.dirname(RUNS), exist_ok=True)
    row = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "stage": stage, "shot": shot_id,
           "config_version": load()["version"]}
    for p in pairs:
        k, _, v = p.partition("=")
        row[k] = v
    with open(RUNS, "a") as f:
        f.write(json.dumps(row) + "\n")
    print("recorded", row)


def learn(section, status, text):
    if status not in ("decided", "tested", "research", "assumption"):
        sys.exit("status must be decided, tested, research or assumption")
    line = "- %s (%s): %s" % (status, datetime.date.today().isoformat(), text)
    with open(KNOWLEDGE) as f:
        lines = f.read().split("\n")
    head = "## " + section
    starts = [i for i, l in enumerate(lines) if l.strip().lower().startswith(head.lower())]
    if not starts:
        lines += ["", head, "", line]
    else:
        i = starts[0] + 1
        while i < len(lines) and not lines[i].startswith("## "):
            i += 1
        while i > 0 and lines[i - 1].strip() == "":
            i -= 1
        lines.insert(i, line)
    with open(KNOWLEDGE, "w") as f:
        f.write("\n".join(lines))
    print("logged under", head)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("prompt"); pr.add_argument("kind", choices=["image", "video", "video3", "plate"]); pr.add_argument("shot_id", nargs="?", default=""); pr.add_argument("--wardrobe", type=int, default=0); pr.add_argument("--no-layout", action="store_true"); pr.add_argument("--with-layout", action="store_true"); pr.add_argument("--no-video", action="store_true")
    po = sub.add_parser("post"); po.add_argument("src"); po.add_argument("dst")
    shp = sub.add_parser("share"); shp.add_argument("src"); shp.add_argument("dst")
    fr = sub.add_parser("frames"); fr.add_argument("src"); fr.add_argument("out_dir"); fr.add_argument("-n", type=int, default=None)
    rc = sub.add_parser("record"); rc.add_argument("stage"); rc.add_argument("shot_id"); rc.add_argument("pairs", nargs="*")
    ln = sub.add_parser("learn"); ln.add_argument("section"); ln.add_argument("status"); ln.add_argument("text")
    sub.add_parser("show")
    a = ap.parse_args()
    cfg = load()
    if a.cmd == "prompt":
        print(plate_prompt(cfg) if a.kind == "plate" else image_prompt(cfg, a.shot_id, a.wardrobe) if a.kind == "image" else video_prompt_v3(cfg, a.shot_id, video=not a.no_video) if a.kind == "video3" else video_prompt(cfg, a.shot_id, layout=a.with_layout))
    elif a.cmd == "post":
        post(cfg, a.src, a.dst)
    elif a.cmd == "share":
        share(cfg, a.src, a.dst)
    elif a.cmd == "frames":
        frames(a.src, a.out_dir, a.n or cfg["judge"]["frames_sampled"])
    elif a.cmd == "record":
        record(a.stage, a.shot_id, a.pairs)
    elif a.cmd == "learn":
        learn(a.section, a.status, a.text)
    elif a.cmd == "show":
        for key in ("look", "image_stage", "scene_stage", "video_stage", "post", "judge"):
            print("%-12s %s" % (key, cfg[key].get("status", "")))
        print("shots       ", ", ".join(s["id"] for s in cfg["shots"]))


if __name__ == "__main__":
    main()
