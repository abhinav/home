# Drawing a scene with Cairo

Translate the plan into calls to `frame(seconds)`.
Each call draws the entire image for that instant on a fresh Cairo surface.
Sampling frame 48 directly then gives the same picture as playing frames 0
through 48.
This makes it cheap to check a cue or move it without playing the preceding
scenes.

Use the supplied art direction to choose the canvas, coordinates, paths, layer
order and lettering.
If those choices are open, sketch a representative frame for the brief.
Decide how a viewer will recognize each recurring element, see what acted on
what and tell how far the action has progressed.
Carry the same cues through the scene.
For example, keep a moving part's silhouette as it turns, or let a mark appear
where two parts touch.
Choose cues that fit this brief and stay readable at the size the audience
will see.

Construct a silhouette as a Cairo path, then fill it, stroke it or use it as a
clip before painting an image.
For a moving part, draw it around a local origin.
Use `ctx.save()`, translate to its current position, rotate or scale, draw,
then `ctx.restore()` before drawing the next layer.

Put the plan's cues in seconds.
For a shot starting at `start`, pass `seconds - start` to its drawing
function.
A discrete event can switch a label or layer at a cue.
For continuous motion between two cues, normalize the elapsed time, clamp it
to 0–1, then use it to interpolate the properties that change.
Ease a gesture when acceleration, settling or a pause makes its intent
legible.
For a position or fill that represents a quantity, draw from the value at that
instant.
A counter receiving five units per second advances uniformly even if the hand
operating its switch eases to a stop.
Use the same elapsed time for anything that must agree.
A simulated process can record its states once and sample them during drawing.
Repainting a frame should never advance it.

## Try a few frames

The optional [paint stroke](../assets/paint_stroke.py) draws a roller and the
stripe it leaves.
The stripe and roller share a position during the stroke.
At the next cue the roller lifts away while the finished stripe stays put.
Change the cue times or drawing functions to see the result.

With Python, `cairocffi` and its native Cairo library available, copy the
example into your working directory.
Inspect an individual frame, then encode the sequence with FFmpeg on your
path.

```sh
python paint_stroke.py --at 1.5 preview.png
python paint_stroke.py stroke.mp4
```

The encoder accepts PNG frames through a pipe.
Each PNG carries its own color channels and row layout.
Pass the same frame rate to FFmpeg that you use to sample `frame(index / FPS)`
so edits preserve the timing in seconds.

Scrub the encoded result across the stroke and the lift.
When editing your own scene, sample just before, at and after a cue, then play
the surrounding interval to judge how the transition reads in motion.
