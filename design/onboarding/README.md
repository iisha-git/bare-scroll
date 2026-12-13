# Bare Scroll onboarding: sixteen screens and the walkthrough

Everything here comes from one file. `anim_gen.py` writes `anim.html`, which holds
all sixteen screens in a single stage, with every element addressable, driven by
`renderAt(t)`. The stills and the video are both rendered from that page, so copy
and layout live in one place.

## What each part is

- `anim_gen.py` the generator. Copy, layout, timing and the animation rules.
- `anim.html` what it produces. Committed so you can open it in a browser
  without running anything. Drag the scrollbar of time with
  `renderAt(23.5)` in the console.
- `frames.py` renders the sixteen stills into `screens/`, 1080x2400, each
  sampled at the middle of its hold so nothing is caught mid-move.
- `capture.py` renders the video frames into `frames/` at 30fps.
- `build_video.sh` the ffmpeg commands that turn `frames/` into the two mp4s.
- `screens/` the sixteen stills, 1080x2400, named in flow order.
- `video/bare-scroll-walkthrough.mp4` 1080x2400, 59.8s, and
  `video/bare-scroll-walkthrough-810.mp4` the 810x1800 encode used on the page.
- `inter-latin.woff2` the font. `anim.html` loads it by relative path, so it
  has to sit beside it.

Needs python3 with `websocket-client`, Chrome, and ffmpeg. If Chrome is not on
the path as `google-chrome`, set `CHROME=/path/to/chrome`.

## Regenerating

    python3 anim_gen.py                 # writes anim.html
    python3 frames.py                   # writes screens/*.png
    python3 capture.py frames 0 1794    # writes frames/f00000.png ... (about 3 minutes)
    ./build_video.sh                    # writes video/*.mp4

`capture.py` also takes explicit times, which is the fast way to look at one
moment: `python3 capture.py times 12.5 13.0 13.5`.

## Timing

`S` near the top of `anim_gen.py` holds the sixteen screen start times in
seconds, `END` the end. Thirty frames a second, 1794 frames, 59.8 seconds.

The arc is set by `W`, a per screen weight on transition speed: screens 01 to 04
run heavy and slow, 05 and 06 release and speed up. Screens 03 and 04 hold
longest. On 05 the year grid collapsing into the life grid is a snap, not a fade.
Headings travel between screens through the `TX` table, which pairs the previous
and next slot for each element; where the slot is identical the heading rolls in
place instead.

## Where the copy lives

`LINE06` is the screen 06 headline, one string, no typed line breaks. The rest of
the copy is in the `headblock()` call for each screen, and the button label and
the line under it are the `LAB` and `ALT` arrays.

## Open copy questions

1. Screen 06 lead. The second sentence, "Those are the ones that come back,
   starting tonight.", was cut because the new headline already makes that
   promise. Restoring it is one edit to the 06 lead and a rebuild.
2. Screen 16. The line under the button, "Five more minutes, once", is a product
   promise nobody has agreed to yet. It is in the design; the question is whether
   the app actually gives one grace period.
3. Screen 07 lead. The last two sentences, "Reels is one of them. You get back
   what you close.", were added late. If the framing of the permission block
   changes, that pair is the most cuttable copy in it.

The four permission screens (08 to 11) are counters, "Permission 1 of 4" through
"4 of 4". Screen 07 sits before them and carries no counter.
