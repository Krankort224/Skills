# Dependency transfer

## Host correspondence

Capture the authoritative baseline by document, element identity, role and relevant location. Inventory dependents before a replacement, split or merge. Use actual native relationships for covers, hosted branches, nested instances and annotation references. A project parameter naming a host can help identify candidates. Confirm the relationship with the model. Check the scope and impact of deletions before the enclosing transaction can finish.

Define where each dependent or value belongs in the result. Use physical role, supported references and the new extents to make that decision.

| Host change | Transfer rule |
| --- | --- |
| One-to-one replacement | Map by verified role, geometry and neighbors. Preserve the specified state, checking the new host and dependent identities where they changed. |
| One-to-many split | Map covers and segment-wide values to the eligible extents. Place a point or reference-based dependent on its intended resulting host. Resolve cases on a seam explicitly. Quantity distribution needs a stated rule. |
| Many-to-one merge | Reconcile differing values, overlapping covers and annotations before removing spans. Preserve the authoritative value or dependent under project rules. Leave conflicts requiring a design decision unresolved. |
| Many-to-many change | Map each required source role, station or interval to its intended destination. Account for every source dependent and every destination that needs state. Resolve overlaps, conflicts and orphans. |
| New host without a predecessor | Use design and project settings for host values, required covers, workset and annotations. Confirm newly created relationships in the model. |

## Dependent state

| State | Capture and readback |
| --- | --- |
| Insulation and lining | Resolve native host associations with [host-cover-map](../assets/blocks/mep/host-cover-map.md) or the applicable API. Verify coverage, host, type, thickness and required project fields. New cover identities may be valid after recreation. |
| Parameters | Record identity, instance/type scope, typed value and source of truth. Keep calculated values under the control of their formulas or systems. Recompute geometry-dependent values and maintain specified quantities or project fields according to the transfer rule. Check type writes for effects outside the affected node. [Parameters and units](parameters-and-units.md) |
| Tags and dimensions | Record owning view, type, actual referenced targets, placement and required overrides. [annotation-state](../assets/blocks/views/annotation-state.md) checks retained references and tag heads. Resolve native references to resulting geometry before recreating or retargeting. Verify target references, leader or text placement and dimension values in the owning view. [Annotations and references](annotations-and-references.md) |
| Worksets | Capture actual host and dependent worksets, editability and any required inheritance. Read them again after commit. When an insulation workset is read-only, the bounded [insulation-workset](../assets/blocks/mep/insulation-workset.md) method changes the host temporarily, restores its workset and verifies the cover after outer commit under its stated profile. |
| Hosted branches and nested content | Capture physical pairs, attachment geometry and host/child roles. Verify the new peers, attachment placement and retained nested relationships. [Physical topology](physical-topology.md), [nested-hierarchy](../assets/blocks/mep/nested-hierarchy.md) |

Track additions, deletions, retained identities and unresolved dependents. Verify changes that must succeed together inside the same rollback-capable scope and confirm the committed result independently. Preserve the source geometry or joint if the necessary dependency cannot be transferred within the authorized scope.
