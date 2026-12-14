# Views, annotations and references

## Domains and layout

Resolve target view, frame, scale, crop/domain and supported operation. Avoid implicit active-view changes. [view-domain](../assets/blocks/views/view-domain.md) uses explicit 2D loops/even-odd membership; callers extract/tessellate native boundaries.

Separate planner and native executor. Plans own candidates, geometry/references, placement and tolerances. Execution reports actual references/coordinates, skips and fallbacks. Successful alternatives do not validate intended geometry.

Bboxes/raster occupancy are estimates. They do not establish exact visible contours or text/leader collision freedom. Use native/visual readback for the actual acceptance criterion.

## Model and annotation crops

Check model and annotation crops independently. For each supported crop, read its active state, boundary and offsets at the view scale. A shaped model crop can leave annotations visible in the surrounding rectangular annotation region. Ignore inactive boundaries when testing clipping.

Inspect view-specific grid extents, bubbles and other annotation positions. A grid crossing a concave boundary several times may remain visible across a recess. Check the rendered view or sheet for unintended marks and preservation of manual adjustments. If only geometry is available, state which visibility questions remain open.

## Tag applicability and placement

For a tag inventory, distinguish candidate types from observed placements. Category and family metadata suggest compatibility. A loaded type may be unused, and an unused type may still be compatible.

For each tag in scope, record its instance, type and owning view. Resolve each tagged reference to its document, link instance if applicable, target element and target type. Preserve multiple targets and report unresolved or orphaned references separately. Count tag instances separately from resolved targets. Limit conclusions about actual use to the inspected views and confirmed pairs.

## Native references

Prefer actual element/geometry references. Enable Options.ComputeReferences when extraction needs references; preserve document/element/link provenance.

Stable strings are model/geometry-bound serialized references. Parse in the correct document and resolve owner/link; parsing alone does not prove dimension/tag suitability. [stable-reference-preflight](../assets/blocks/views/stable-reference-preflight.md) adds a caller-supplied suitability check.

Run-local DREF-style IDs are payload lookup keys, not ElementIds/stable strings. Do not generalize constructed RVTLINK/LINEAR suffixes into a universal resolver. Isolate any version-specific path and verify actual native results.

Reject stale, missing, cross-document or unsupported references before creation. Coplanarity, alignment, view geometry and constraints may still cause native failure; capture it in transaction/readback evidence.

## Overrides

[graphic-overrides](../assets/blocks/views/graphic-overrides.md) prepares surface foreground colors from explicit mappings, preserving unrelated existing settings. It validates drafting solid fill and view support; it does not reset arbitrary overrides.

IDs/baselines are document/view scoped. Cache within that scope. Reset only owned fields/records or restore a captured baseline under an explicit conflict policy.

Stored override readback does not guarantee visible color where filters/templates/materials/display settings intervene. Inspect rendered appearance if that is the acceptance criterion.
