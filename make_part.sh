#!/bin/bash
# Usage: make_part.sh <story_dir> <1|2> "<Next card text>"   -> <story_dir>/p<N>/final.mp4
set -e
ENGINE_DIR=$(cd "$(dirname "$0")" && pwd); export ENGINE_DIR
S=$(cd "$1" && pwd); P=$2; export NEXT_EP="$3"
cd "$S/p$P"
export PYTHONPATH="$S/p$P:$S:$ENGINE_DIR"
case "${MODE:-full}" in
  contact) python3 "$S/p$P.py" contact; echo "$S/p$P/contact.jpg"; exit 0;;
esac
rm -rf scenes; python3 "$S/p$P.py" scenes > render.log 2>&1
grep -qi traceback render.log && { cat render.log; exit 1; }
python3 "$ENGINE_DIR/mix.py" "$S/p$P.py"
ls scenes/*.mp4 | sort | sed "s/.*/file '&'/" > concat.txt
ffmpeg -y -v error -f concat -safe 0 -i concat.txt -c copy v.mp4
ffmpeg -y -v error -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4
