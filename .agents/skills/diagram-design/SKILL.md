---
name: diagram-design
description: >
  Plan, create, revise, or review an explanatory 2D diagram's viewer task,
  visual argument, visual vocabulary, spatial layout, or semantic correctness,
  including when another diagram skill requires it. Do not use for quantitative
  charts, decorative illustration, or medium mechanics alone.
---

# Diagram design

Start with what the viewer should be able to trace, predict, compare, or decide.
Identify what they know, where they will start, and what they should understand
by the end.
The layout must show the relationships needed to reach that conclusion
at the size and on the surface where they will read it.

## Decide what to draw

Use a diagram when position, direction, connection, or enclosure makes a
relationship easier to understand.
If nearby prose, a list, a table, or a code shape already makes it clear,
recommend omitting the diagram.
Honor an explicit request to draw even when little spatial information
is needed.
Use the smallest diagram that answers the question.
For accessibility-sensitive work, give its material meaning in adjacent prose.

Preserve the medium chosen by the user or destination.
Otherwise choose or recommend a compatible medium within its skill's entry
conditions, respecting any requirement for explicit user selection.
Before construction, load the medium's skill for syntax, rendering,
conformance checks, and delivery.

Establish whether the reader will see surrounding content or a standalone copy.
Check the available width, height, aspect ratio, supported themes, background
or transparency, and whether copying must preserve the diagram.
Determine whether the user needs editable source, a render, or a review preview.
Choose orientation for that space before placing objects.
If space is tight, reorient, use a nearby key for short labels, or split into
panels while keeping text legible.

## Make the relationship visible

Include only facts that change the viewer's answer and the context needed
to interpret them.
Omit incidental facts without adding labels announcing their exclusion.
Show a scope boundary only if the reader needs it.

| Viewer's question | Spatial choice |
| --- | --- |
| Who acts on what, and in what order? | Align actors and connect their exchanges in sequence. |
| What belongs together or inside something else? | Enclose owned parts or show a hierarchy. |
| What connects to what? | Show the topology with explicit paths. |
| What can happen next? | Connect states with the conditions for each transition. |
| What changed or stayed the same? | Align corresponding parts across views or along a timeline. |

Combine forms only if the question requires it.
Give independently acting participants and independently changing states
distinct visual identities.
For a cause, show how an action changes or preserves state and how that
enables or prevents the next action.
In a comparison, align corresponding subjects and show which paths change
and which remain available.
When the order of decisions matters, draw the branch points in each view.
Trace every relevant outcome through the next decision or to its endpoint.
Put actions on the connections when that makes the interaction clearer.
Trace the interaction from the geometry alone.
Prose can interpret the diagram, but it cannot supply a missing connection.

## Establish a visual vocabulary

Use stable subject names and consistent treatment for each role.
Choose geometry, line weight, typography, label positions, connector ports,
and optional color for the distinctions they convey.
Prefer native shapes.
Use supported custom geometry only when its parts express a domain distinction.
Keep roles recognizable from labels and relationships across backgrounds,
including when color is unavailable.

In a series, use the first accepted diagram as the reference for shared roles,
palette, type, corners, spacing, containment, connectors, and scale.
Extend that vocabulary for new concepts.

## Lay out the paths

Before writing medium-specific syntax, plan the footprint, relative sizes,
aligned edges, spacing, margins, ports, and room for labels.
Place the main path first in one dominant reading direction.
Use proximity and whitespace to group peers and reserve borders for real
boundaries.
Size enclosing regions around their contents with interior space.

- Start branches at the element that creates them.
  Place peers at the same rank across the reading direction.
  Match their departure and arrival ports, bends, angles, and label offsets.
  Vary routes only to express a different relationship.
- Rejoin each branch or show where it ends.
  Put a shared destination beyond every feeding branch so all converge forward.
  Route feedback outside the main path and label an unclear return.
- Point arrows in the direction of the action, transfer, or dependency.
  Name the action if the endpoints leave it unclear.
  Give each direction its own path and compatible ports.
  Use an undirected line for a genuine association.
- Keep paths clear of unrelated regions, objects, and text.
  Reorder peers, reroute, or split panels to avoid crossings.
  Use a bridge only where familiar and clearer than rearranging the layout.
  When reorienting, reconsider ports and routes together.
- Fit objects to their longest required labels.
  Reserve space along paths for nearby connector labels and lengthen segments
  as needed.
  Test the full set of connectors together before tuning appearance.

Adapt construction order to the medium while preserving the planned
relationships and keeping secondary detail subordinate.

## Inspect what the viewer will see

Inspect the render at delivery size in its destination or a faithful preview,
with the surrounding content and every supported theme or background.
Compare related diagrams side by side.

1. Start at the visible entry and trace each path to its outcome.
   Can the viewer answer the original question from the relationships shown?
   Check what changed, what persisted, and which actor or condition explains it.
2. Check required actors, states, boundaries, and connections against the facts.
   Remove anything that contributes no meaning.
3. Check every endpoint, arrow, branch, return, and label.
   Look for inconsistent peer routes, ambiguous crossings, overlap, clipping,
   crowding, and distinctions lost at reading size.
4. Apply the medium's conformance checks to the final version, including
   any labels or layout changed since the last preview.
   Repair or simplify any failing part, rebuild it, and inspect again.

If rendered inspection is unavailable, say so.
Successful generation or parsing alone cannot establish visual correctness.
