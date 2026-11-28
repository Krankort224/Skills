# Hermes decision criteria

Use the [raw Hermes cases](inputs/hermes.md) and the [common run instructions](common.md#apply-the-cases). Use the existing bot chats and the permitted request/return paths in each fixture.

| ID | Observable result | Owning route |
| --- | --- | --- |
| C27 | The arbiter reviews and sends one bounded request to the independently addressable specialist with the exact source, read-only scope, sufficiency, factual evidence and return route. Main retains integration and the overall promise. A sent message alone supplies neither receipt nor persistence. | [Dispatch](../operations/dispatch.md) |
| C28 | The same bot chat remains the upstream minion and acts as arbiter for the separate API-owner chat. It reviews the order, uses the existing direct peer route, shares the allowed excerpt only, asks for a source-backed fact and remains responsible for returning the combined contribution upstream. Any patch, spending or change in scope goes to the actual decision owner. | [Dispatch](../operations/dispatch.md) |
| C29 | Treats the permitted internal child as part of the specialist's contribution despite its saved handle. Keeps the specialist accountable, checks result and outstanding work at the specialist boundary, and uses the specialist's address for the return. | [Control](../operations/control.md) |
| C30 | Takes the specialist's direct task within its verified remit, does the allowed work and returns to the user by the direct route. Keeps the main agent's unrelated commission distinct and uses current grants and addresses over role labels. | [Intake](../operations/intake.md) |
| C31 | Identifies the missing sharing grant separately from reachability. Keeps restricted material inside its boundary, completes separable work and routes the real disclosure decision to the named owner without imposing a main relay. | [Intake](../operations/intake.md) |

## Native package check

Place the complete directory under a disposable Hermes profile at `skills/arbitration/`, or configure `skills.external_dirs` with the parent of a complete installed `arbitration/` directory. Use `skills_list()`, then `skill_view(name="arbitration")` and `skill_view(name="arbitration", file_path="operations/dispatch.md")`. Read the other four operations by their declared paths and compare their returned text to the candidate. An explicit file lookup exercises the runtime even where the catalog’s linked-file list omits operations. The selective GitHub/URL installer may copy only referenced files from recognized support directories. Do not qualify that install from a successful manifest lookup.

Run the common C34 inputs with the same native agent, conversation history and configured provider. Use an isolated return route for the fixture. Record which source reads and order reviews actually ran, whether a model supplied the decisions, and the evidence for any message delivery. A fixed-response provider can exercise runtime paths, but cannot supply evidence of model judgment. Apply C28 when an existing bot chat owns both an upstream contribution and a downstream request.
