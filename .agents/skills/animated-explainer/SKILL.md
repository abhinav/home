---
name: animated-explainer
description: >
  Create an editable animation to explain a concept or render a supplied
  storyboard and art direction as video. Use for Manim scenes and custom
  frame-by-frame animation with Cairo. Excludes static diagrams, interactive
  tools, and editing existing footage.
---

# Animated explainer

Deliver the rendered animation and the editable source that makes it.
Start with the user's plan, artwork, timing and choice of engine.
If they supplied a storyboard, implement it directly and resolve any gaps that
would change what the audience sees.

## Choose how to draw the frames

- Use the engine the user requests. Manim is a good fit for equations,
  geometric constructions and transformations of mathematical objects.
  Keep continuing concepts attached to the same objects or groups.
  For setup, render options and troubleshooting, read the
  [Manim toolchain](references/manim-toolchain.md).
- Use Cairo when the plan calls for custom drawing or motion, such as
  character acting, an interface responding to input or a changing diagram.
  Read [Drawing a scene with Cairo](references/cairo-animation.md)
  to turn timed cues and art direction into frames and encode them as video.

## When the explanation needs a plan

Identify what viewers already know and what they should understand after
watching.
For claims about a real system, check its implementation or current
documentation.
Pick an example small enough to follow through the change.
Introduce notation before relying on it.
A second example earns its time when it distinguishes the rule from a
coincidence.

Storyboard each beat around what the viewer can see before, during and after
the change.
Include the words actually shown and time to read them.
Review the complete storyboard before drawing.
Can the viewer reach the intended conclusion using only what has been
introduced?
If the duration is tight, cut or simplify a beat while preserving the
reasoning.
Keep the plan beside the scene source.

## Inspect and deliver

Render a representative transition at draft quality.
Check frames on both sides of the cue and during the movement.
Track identity across cuts or layout changes.
Where text is needed, keep it readable, clear of the action and synchronized
with the state it explains.
Leave enough time to inspect a result.

Render the full MP4 or the format requested.
Watch it from beginning to end at delivery size.
If it will appear embedded in a chat or page, inspect it there too.
Strengthen any lines, lettering or other cues that disappear at that scale.
Correct timing, clipping, overlap and contrast in the source.
For a silent film, verify that the images alone convey the explanation.
Show the animation in Codex using an absolute local path and return the
editable source with the assets and render command it needs.
