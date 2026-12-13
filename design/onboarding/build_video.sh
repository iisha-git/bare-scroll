#!/bin/sh
# Builds the walkthrough from the frames that capture.py wrote into ./frames.
# Frames first:  python3 capture.py frames 0 1794
set -e
cd "$(dirname "$0")"
FFMPEG="${FFMPEG:-ffmpeg}"
mkdir -p video
$FFMPEG -y -hide_banner -loglevel error -framerate 30 -i frames/f%05d.png \
  -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -movflags +faststart \
  video/bare-scroll-walkthrough.mp4
$FFMPEG -y -hide_banner -loglevel error -framerate 30 -i frames/f%05d.png \
  -vf scale=810:1800:flags=lanczos \
  -c:v libx264 -crf 22 -preset veryfast -pix_fmt yuv420p -movflags +faststart \
  video/bare-scroll-walkthrough-810.mp4
ls -la video
