#!/bin/zsh
# finish_her10.sh <shot> <source clip name without .mp4>   e.g. finish_her10.sh her10_slice_tomato take_3
# The 10 second batch keeps the full length (no start trim).
cd /Users/garreth/asmr-kitchen-pipeline
mkdir -p post_v4/$1
set -e
PIPELINE_TRIM=0 python3 scripts/pipeline.py post videos_v4/$1/$2.mp4 post_v4/$1/$2_post.mp4
python3 scripts/pipeline.py share post_v4/$1/$2_post.mp4 post_v4/$1/$2_share.mp4
python3 -c "
import subprocess,imageio_ffmpeg,sys
for f in ['post_v4/$1/$2_post.mp4','post_v4/$1/$2_share.mp4']:
    r=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-i',f],capture_output=True,text=True).stderr
    print(f,[l.strip()[:60] for l in r.splitlines() if 'Duration' in l])"
