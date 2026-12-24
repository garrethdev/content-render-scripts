"""Render, upload and mark one week's remix batch with the existing lane renderers.

  python3 renderers/weekly_remix/render_remix.py --batch rmx-20261212 \
      --thursday-renderer ~/content-render-scripts/renderers/thursday_story_video/render_thursday_story.py

Lanes, each run only if the batch has rows waiting in it:
- Story Wall: renderers/story_wall_video/render_story_wall.py --batch <batch>
- Divorce Recovery: renderers/divorce_recovery/render_divorce_recovery.py --batch <batch> --upload
- Thursday Story: renderers/dec14_batch/render_dec14.py --lane thursday, pointed at <batch>

Rows are only rendered and uploaded here. The usual gatekeep pass approves them, and the
scheduler trigger marks each one ready after that. Retries that reuse a live video are
already rendered, so they are skipped.
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RENDERERS = os.path.dirname(HERE)
sys.path.insert(0, os.path.dirname(RENDERERS))
from common import env  # noqa: E402


def run(cmd):
    print("\n$ " + " ".join(cmd), flush=True)
    return subprocess.call(cmd)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch", required=True, help="remix batch, e.g. rmx-20261212")
    ap.add_argument("--lane", action="append", choices=["story_wall", "divorce_recovery", "thursday"],
                    help="only these lanes (default: all three)")
    ap.add_argument("--env-file", default=os.path.expanduser("~/pm-dashboard/.env.local"))
    ap.add_argument("--thursday-renderer", help="path to render_thursday_story.py on this Mac")
    ap.add_argument("--dry-run", action="store_true", help="render only, no upload, no row changes")
    ap.add_argument("--fixtures", help="offline test of the Thursday lane (see renderers/dec14_batch)")
    a = ap.parse_args()
    lanes = a.lane or ["story_wall", "divorce_recovery", "thursday"]
    py = sys.executable
    # Run from a worktree, the repo's own git-ignored .env is not here, so hand every lane the
    # --env-file and the .env of the folder this was started from (the main checkout).
    env.load_env(os.path.expanduser(a.env_file), os.path.join(os.getcwd(), ".env"))
    env_args = ["--env-file", a.env_file] if os.path.exists(os.path.expanduser(a.env_file)) else []
    bad = []

    if "story_wall" in lanes:
        cmd = [py, os.path.join(RENDERERS, "story_wall_video", "render_story_wall.py"), "--batch", a.batch] + env_args
        if a.dry_run:
            cmd.append("--dry-run")
        if run(cmd):
            bad.append("story_wall")

    if "divorce_recovery" in lanes:
        cmd = [py, os.path.join(RENDERERS, "divorce_recovery", "render_divorce_recovery.py"), "--batch", a.batch]
        if not a.dry_run:
            cmd.append("--upload")
        if run(cmd):
            bad.append("divorce_recovery")

    if "thursday" in lanes:
        # render_dec14.py reads its Thursday rows by a fixed batch name; point it at this batch.
        cmd = [py, "-c",
               "import runpy,sys; sys.argv=sys.argv[1:]; "
               "m=runpy.run_path(sys.argv[0], run_name='remix'); "
               f"m['LANES']['thursday']['batch']={a.batch!r}; m['main']()",
               os.path.join(RENDERERS, "dec14_batch", "render_dec14.py"),
               "--lane", "thursday", "--out", os.path.join(HERE, "out", a.batch)] + env_args
        if a.thursday_renderer:
            cmd += ["--thursday-renderer", os.path.expanduser(a.thursday_renderer)]
        if a.dry_run:
            cmd.append("--dry-run")
        if a.fixtures:
            cmd += ["--fixtures", a.fixtures]
        if run(cmd):
            bad.append("thursday")

    print("\nremix batch " + a.batch + ": " + ("all lanes finished" if not bad else "failed in " + ", ".join(bad)))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
