# Geometry and coordinate frames

## Frames

Record the document, frame, origin, axes and units for points and vectors. Use the actual link-instance transform for link-local coordinates. An unloaded link or failed transform leaves its geometry unresolved. Apply translation to points and transform vectors without translation.

[coordinate-frames](../assets/blocks/core/coordinate-frames.md) projects coordinates and all eight `BoundingBoxXYZ` corners. Transform all corners when the box or its destination frame is rotated. A projected box bounds candidates for further geometry or visibility checks.

Define model/paper tolerances and scale at conversion boundaries. Crop loops, room boundaries and view range express different constraints. [view-domain](../assets/blocks/views/view-domain.md) takes declared loops. Identify outer boundaries without relying on input order.

## Clash checks

Bring candidate geometry into one frame with the transform of each relevant link instance. Screen with bounding boxes, then test the requested intersection or clearance against the relevant solids or surfaces and tolerance.

Identify volume roles from family geometry, parameters and project rules. A family may include the body, insulation and service clearances. Report physical intersections and clearance infringements separately with the source element and link identities. Flag unknown volume roles and failed geometry tests.

## Matching

[positional-resolution](../assets/blocks/mep/positional-resolution.md) uses explicit identity, system, size and uniqueness filters with reservations. Add predicates for solid overlap, facing and connection when needed. Keep the candidate's document and link-instance identity and leave ambiguous matches unresolved.
