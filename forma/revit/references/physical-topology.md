# Physical MEP topology

## Physical port pairs

Identify a port by its document, owner and connector ID in a model snapshot. Retain the link-instance identity where it distinguishes placements. Use `MEPCurve.ConnectorManager` or `MEPModel.ConnectorManager` and select supported physical connector types in the requested domain. Treat `AllRefs` as candidates. Confirm physical pairs with the native connection relationship, excluding owner-self, logical and system references. Include physical `Curve` connectors when the task involves side attachments.

Record each pair with both endpoint identities and any required role, section, position and orientation. Compare the observed pair set against the baseline or explicit intended substitution. Report missing, added and unexpectedly open pairs, including a connection to the right owner at the wrong port. Proximity, equal size and shared system membership are matching evidence. They require an observed physical relationship to establish a pair. [physical-connectors](../assets/blocks/core/physical-connectors.md) provides `compare_physical_pairs(before, after, port_map=None)` for comparing snapshots.

For example, if independent evidence maps port 2 on owner 12 to port 1 on replacement owner 45, pass `port_map={"doc:12:2": "doc:45:1"}` with the same document namespace on both reads. Review `unverified_before` and `unverified_after` separately from `removed` and `added`. A narrower selection can hide a joint. A wider selection can expose a pre-existing joint. Repeat the missing reads before concluding the full scope is unchanged.

Reacquire elements and connectors after movement, creation, regeneration or replacement. Treat handles as local to the native read. If an ID changes, map it to a unique port using role, geometry and physical neighbors, and record the substitution. Use [physical-connectors](../assets/blocks/core/physical-connectors.md) in Python or [physical-hvac](../assets/blocks/core/physical-hvac.md) and [port-snapshot](../assets/blocks/core/port-snapshot.md) in C# when their contracts cover the check.

For interchange, keep the same document key, owner and connector ID, domain, kind, origin, local X/Y/Z axes, shape, ordered width and height or radius, system ID and verified neighbor keys. Lengths are internal feet. Convert to millimeters for size signatures and enable `preserve_axes=True` for orientation-sensitive checks. An unavailable field differs from a confirmed unassigned system or free port. C# snapshots are detached values. Python also records whether each endpoint belongs to the requested read scope.

## Internal passages

For reachability, represent physical pairs between owners and traversable passages within an owner as distinct edges. Establish passages from the curve or the verified fitting, family or equipment port roles. A continuous duct can connect its ends and its attached side branches through the bore. Equipment can contain several independent circuits or directional passages. Traverse only the documented or verified pairs for the relevant path and direction. Shared ownership alone supplies no internal passage.

When a passage, owner or port role cannot be resolved, retain the known path and mark the unresolved boundary. Record native system membership separately at the port or system API level. Use project system labels as search or reporting data. `compose_port_graph(snapshot, internal_passages)` in [physical-connectors](../assets/blocks/core/physical-connectors.md) composes explicit passages with a recorded physical snapshot.

## Network coverage

Traverse a bounded snapshot from each requested seed, using [bounded-graph](../assets/blocks/core/bounded-graph.md) where its contract fits. Retain parent, distance, boundaries, cycles, caps and shared ownership. Identify which terminals each root reached and compare those verified observations with its expected set. Count a terminal once in the overall total and retain all reaching roots. Report unexpected terminals, shared paths and native system mismatches separately.

An incomplete search can confirm paths already reached. Report an omitted terminal as unverified wherever an unresolved passage, missing input, scope boundary or cap could affect reachability. An absence claim requires a complete traversal under the agreed scope and passage rules.
