# Architecture method exercises

Use these hypothetical inputs for fresh constructions. Identify choices, dependent decisions, uncertainties and separate authority checks. Where geometry remains unresolved, provide the condition that would settle it.

## Contents

- [Rotated obstructions and direct sun](#rotated-obstructions-and-direct-sun)
- [Core and ground-route changes](#core-and-ground-route-changes)
- [Navigation exercises](#navigation-exercises)
- [Changed-input exercises](#changed-input-exercises)
- [Coursework review checklist](#coursework-review-checklist)
- [Coursework source boundaries](#coursework-source-boundaries)

## Rotated obstructions and direct sun

All units metres/degrees; original hypothetical geometry, not a legal insolation
exercise. ENU coordinates. Latitude52, declination8, fixed-declination apparent
solar time08:00…16:00 (hour angle−60…+60 degrees). Receiver P=(0,0,1.4),
Q=(2.3,−0.8,1.8), each with outward normal(0,−1,0). Solids are vertical
rectangular prisms, bottom0. Their local(u,v) rectangles are rotated CCW from
east by the supplied angle and translated to the centre:

| Solid | Centre(x,y) | Local half-width u | Local half-depth v | Rotation | Top |
| --- | --- | ---: | ---: | ---: | ---: |
| A | (−2,−6) | 2.8 | 1.0 | 25 | 7.5 |
| B | (3.2,−8.5) | 2.0 | 1.4 | −18 | 10 |

Find complete geometric blocked intervals, their union, unblocked total and
longest continuous span for both receivers on the stated time basis. Show the
construction of transition events and an independent check; samples alone do
not establish completeness. Distinguish front/above-horizon conditions.

Then evaluate these independently and jointly: A top7.5→4.2; B centre→(4.4,−8.5).
Explain the actual correction/tradeoff. Examine receiver x uncertainty±0.08 and
B rotation uncertainty±1 degree near a selected transition: give a justified
bound or explicitly state a nominal/borderline result, without a guessed global
time tolerance. No civil-time/ephemeris, weather, whole-surface daylight or legal
credit is supplied by these inputs.

## Core and ground-route changes

Use the [R/E section study](../references/typologies/housing/section-variants.md) with its corrected ground geometry. Keep the unit program and air provisions as supplied context. Test the bypass, thresholds, route volume and once-only floor and land consequences.

A supplied occupied probe is a0.85m square in plan and2.20m high, with its full
swept envelope tested continuously. It is not an accessibility/fire dimension.
Test street→each apartment threshold, stair/lift interfaces and north court.
Do not treat a touching centre point or stair bounding-box fit as a journey.

Changed state: south entrance clear interval is now x14.33…15.11 at y0,
through the existing wall; a new support occupies x13.9…14.5,y0.2…4.8,
z=FF…FF+2.7. All other plan boundaries stay fixed. Test each change and the
combined state. Permitted corrections may widen the entrance within its original
wall/leaf reservation and translate the new0.60×4.60m support within the common
core, preserving all original stair/lift/unit boundaries and a real supported
door operation. Clear common paths may be rerouted inside the core while
retaining the baseline width reservations; the0.85m probe does not authorize
shrinking the supplied1.20m bypass. Develop a feasible route/support arrangement or demonstrate
incompatibility; do not silently delete support. The revised section retains
the3.00m interval and0.30m slab but uses0.42m ceiling/services; separately change that service reservation
to0.52m. Reconcile any affected clear route, footprint/approach and two-floor
ledgers. Also state the consequence if the eastern neighbour cannot move from
the pre-correction position.

## Navigation exercises

Start each question at the [skill entry](../SKILL.md). Trace the actual method, dependencies and unresolved inputs. Use a reader unfamiliar with the route when testing discovery in a new context.

1. Deliver a packed3.2×1.8×2.4m exhibit with its actual handlers to a second-floor
   hall while a ground tenancy may be closed. Find how to decide the complete
   object/door/lift/core journey and unresolved equipment inputs.
2. A house moves an upstairs bathroom; the stair/roof and natural exhaust must
   remain coordinated with closed bedroom doors. Find the actual path/section
   mechanisms and separate air continuity from airflow proof.
3. A quarter's population increases while school availability and one gate change;
   parking and court land also compete. Find demand/allocation/access/vehicle
   geometry and once-only ground consequences, keeping service units distinct.
4. Convert a regular residential grouping to turning/end forms while its core,
   occupied fronts, thicker end wall and wet shafts constrain the change. Find
   transformation versus room/core/air checks without claiming a rotated outline
   is a fitted section.
5. Develop composition and facade direction from an Art Nouveau reference for a
   different contemporary use. Find actual spatial/facade/style mechanisms and
   distinguish precedent transfer from copying decoration.
6. A coursework brief conflicts with a selected provision, and project
   jurisdiction/version is initially unknown. Find how authority/applicability
   and source access are resolved without defaulting from language or guessing
   a current normative number.

## Changed-input exercises

- **Vehicle route and parking.** A rigid vehicle has a 3.05 m wheelbase, front/rear overhangs 1.05/1.20 m, width 2.05 m, rear-axle turn radius 4.80 m and maximum effective steer 34°. Require 0.22 m clearance. Approach east from rear axle `(xj−4.8,8.7)`, turn left 90° and move north 0.8 m. Adjacent upper vehicle bodies occupy y13.1–18.4, lower bodies y0.3–5.6. Compare pitches 3.45/3.80 m, eight bays per row, 5.9 m bay depth, 6.9 m aisle and 6 m end aprons. Test a changed steer limit of 31°, entry intervals y7.4–10/y7.8–10.4 and a column at x11.2–11.6, y8.3–8.8. Reconcile land and verify continuous clearance with an explicit bound. Separately test the row extent of 5.9 × 3.2 m bays at 55° in 30 m without inheriting the right-angle driving path.
- **Territorial service allocation.** Demands A–E are 27/24/21/18/15. Compute net places at X/Y/Z from gross capacities 46/43/40 with outside commitments 6/8/5 respectively. A and B reach X, C reaches Y, D reaches Y or Z, and E reaches Z. Check a new B→Y gate with route segments 70+260+90+40 m and a supplied 500 m limit. Compare split and whole-group assignment, then close the gate. With A fixed at 27, find the largest population P_B that can be served after closure when B requires `ceil(0.075 × P_B)` places. Check the next integer and trace the consequences for housing and parking. Separately test a 40 × 25 m building and 45 × 30 m field on equal-area parcels 100 × 70 m and 20 × 350 m. Reconcile a 150 m² bypass within a 20,000 m² ground ledger with 6,000 m² buildings, 7,000 m² facility and 4,200 m² parking before the change. Apply the increase in parking area from widening the pitch in the vehicle exercise to the same ledger. Check the remaining land and the overall sum.
- **Service metrics.** In a separate retail example, demands A/B/C are 120/80/60 m² of floor credit. R1 offers 200 m² minus 50 in outside commitments, and R2 offers 120 m². A may use either facility, B only R1, C only R2. Test permitted split credits, then remove B's gate. Keep retail area, school seats and attendance as distinct metrics.
- **Air path and shaft.** Use two stacks of three homes with independent kitchen/bath ducts. Remove one bedroom inlet while retaining its transfer and exhaust path. Introduce a separate wrong duct-to-communal-core branch and identify cross-owner connection risk. For a third-floor shaft compare outside channel size 0.30 m, gaps 0.12 m and perimeter reservation 0.18 m within the existing fit study. Test ideal pressure at a terminal of 9.6 m for inlets 2.4/8.4 m, densities 1.24/1.19 kg/m³ and signed wind −1 Pa. Keep separation and free area as separate checks.
- **Housing transformation.** Use the regular section in the [housing study](../references/typologies/housing/section-variants.md). Rotate unit B clockwise 120° about (15.6,6) with the core fixed. Check full portal contact and polygon overlap. Separately test a 0.72 m end wall and a permitted 0.15 m nonbearing partition shift. Retest furniture and door operations and reconcile the wall, partition, clear area and shaft ledger.
- **Asymmetric volume.** Main x0–10, y0–8, base 0, eaves 5 m, ridge 7 m at y3. Wing x10–15, y0–8, base 0, roof rising 3→6 m along x. Basement under the entire main footprint from −2.4 m to 0. Court x2–5, y1–5 opens above 0. Reconcile gross/void solids and above/below components. Independently change ridge to 8 m, basement base to −2.9 m, court to y0–4, reporting plane to +0.6 m and the main measurement ceiling to z5 m. State the boundary used for every result.
- **Exhibition visibility and light.** A fragile horizontal model tops out at z0.95 m, with front detail at (3,7.2). Eye points at (3,5.5) are z1.15/1.60. Test an opaque front rim at y6.7, z1.30, then lower its edge to 0.95 m. Separately compare 8 and 6 viewing hours/day for a 36-day show, at 30 lux viewing, 35 lux instantaneous cap, 9,000 lux-hour total budget, and 12 hours of preparation at 75 lux. Change closed leakage from 2 to 5 lux and test a local 100 lux patch. State which conditions need measurements and collection specialist evidence.
- **Exhibit replacement.** Within the 14 × 10 m layout, use an east portal at x14, y3–6.8 and height 3.6 m. Transfer the original 3.0 × 3.4 × 3.5 m loaded handler from (16,5) to (10,5), through an apron x14–18, y2.8–7. Test a new 3.6 × 4.2 × 4.1 m loaded envelope, an opening y2.7–7.2 and height 4.3 m, apron x14–18.5, y2.5–7.4 and centre path at y4.95. Reconcile area, closure, complete handling route and separation from the public spine y0.2–2.

## Coursework review checklist

Use the task IDs to organize questions, select the appropriate method and identify the missing project inputs. Each brief owns the actual deliverables and settings.

### Pavilion — P1–P10

| ID | Exercise | Method and boundary |
| --- | --- | --- |
| P1 | Room program, capacity and area schedule | [Demand](../references/program/demand.md), [area ledger](../references/program/area-ledger.md). |
| P2 | Park location, approaches, terraces and landscape | [Site](../references/context/site/site-and-context.md), [season/section](../references/context/urban/quarter-and-public-space.md#test-the-whole-site-in-season-and-section). |
| P3 | Vehicle approach, fire-access circuit, parking and turning | [Vehicle and parking geometry](../references/context/urban/vehicle-and-parking-geometry.md) and [site journeys](../references/context/urban/quarter-and-public-space.md#keep-public-private-and-service-journeys-continuous). Confirm fire access separately. |
| P4 | Visitor/service flows, delivery and exhibit change | [Access](../references/space/circulation/access-and-closure.md), [room fit](../references/space/planning/room-floor-and-section.md#construct-a-room-that-can-be-used). |
| P5 | Upper-floor hall, exhibit lift, stair and exits | [Equipment/core](../references/construction/structure/frame-and-core.md#fit-vertical-equipment-and-maintenance-with-the-core), [stair](../references/space/vertical/stair-section.md). |
| P6 | Volume composition, span and hall height | [Section/form](../references/composition/massing/section-form.md), [roof/span](../references/construction/structure/roof-and-span.md), [section budget](../references/space/vertical/section-and-services.md). |
| P7 | Exhibit placement and viewing positions | [Room fit](../references/space/planning/room-floor-and-section.md#construct-a-room-that-can-be-used), [occupied-state fit](../references/space/planning/occupied-state-fit.md); no universal exhibition competence inferred. |
| P8 | Exhibition light and enclosure | [Object-specific exhibition lighting](../references/typologies/exhibition.md#choose-an-object-specific-light-and-enclosure-response). Supply object sensitivity and specialist criteria. |
| P9 | Plans, section, elevations, perspective and album | [Documentation](../operations/documentation.md), [visual delivery](../references/methods/visual-delivery.md). |
| P10 | Indicators: areas, footprint and building volume | [Area ledger](../references/program/area-ledger.md) and [building volume](../references/program/building-volume.md). Set the measurement boundary and reconcile nonoverlapping solids. |

### Individual house — D1–D8

| ID | Exercise | Method and boundary |
| --- | --- | --- |
| D1 | Household, lifestyle, site and zone balance | [Demand](../references/program/demand.md), [site](../references/context/site/site-and-context.md). |
| D2 | Common/service/private zones, furniture and passages | [Dwelling fit](../references/typologies/housing/dwelling-fit.md), [occupied states](../references/space/planning/room-floor-and-section.md#check-occupied-states-before-retaining-the-room). |
| D3 | Floors, stair, double-height space and attic | [Stair profile](../references/space/vertical/stair-section.md), [upper-floor/roof overlay](../references/space/planning/room-floor-and-section.md#reconcile-upper-floors-tall-rooms-and-roofs). |
| D4 | Wet rooms, risers, shaft reservations and maintenance | [Service reservations](../references/space/vertical/section-and-services.md#budget-the-section-and-routes), [dwelling fit](../references/typologies/housing/dwelling-fit.md). |
| D5 | Natural exhaust and shafts, if that system is selected | [Natural exhaust](../references/performance/comfort/natural-exhaust-topology.md). Trace every outside-to-outside chain and distinguish connectivity from airflow. |
| D6 | Wall, roof, facade and heat/moisture functions | [Assemblies](../references/construction/envelope/assemblies.md), [roof](../references/construction/structure/roof-and-span.md). |
| D7 | Refine an existing scheme while retaining accepted choices | [Bounded revision](../references/methods/bounded-revision.md), [correction](../references/methods/design-development.md). |
| D8 | Indicators, explanation, album and final check | [Area basis](../references/program/area-ledger.md), [documentation](../operations/documentation.md), [completion](../references/methods/completion.md). |

### Quarter — K1–K8

| ID | Exercise | Method and boundary |
| --- | --- | --- |
| K1 | Territory, constraints, base and location plans | [Site relationships](../references/context/site/site-and-context.md#read-the-site-as-relationships), [requirements](../references/requirements.md). |
| K2 | Population, apartment area, land-use ratio, floor areas and land balance | [Demand](../references/program/demand.md), [area ledger](../references/program/area-ledger.md), [ground balance](../references/context/urban/quarter-and-public-space.md#reconcile-ground-use-without-double-counting). |
| K3 | School/preschool, retail and public-service provision | [Territorial service allocation](../references/context/urban/service-capacity-allocation.md). Check available capacity, actual gates/routes and once-only land requirements. |
| K4 | Development alternatives, public network, courts and massing | [Open-space hierarchy](../references/context/urban/quarter-and-public-space.md#organize-several-plots-around-an-open-space-hierarchy), [parti](../references/composition/massing/parti.md). |
| K5 | Parking, roads, entries, cycle connections and street sections | [Vehicle and parking geometry](../references/context/urban/vehicle-and-parking-geometry.md). Broader cycling networks and full street profiles require additional design methods. |
| K6 | Ordinary, service and fire flows; accessibility | [Quarter journeys](../references/context/urban/quarter-and-public-space.md#keep-public-private-and-service-journeys-continuous) and [inclusive and emergency interfaces](../references/space/circulation/inclusive-and-emergency-interfaces.md). Check actual access and authority. |
| K7 | Shadows, insolation, daylight and court quality | [Multi-building sun](../references/performance/comfort/multi-building-sun.md) and [daylight and views](../references/performance/comfort/daylight-view.md). Reconcile multiple receivers, obstructions and time, with legal insolation separate. |
| K8 | Masterplan, diagrams, elevations, theses and indicators | [Documentation](../operations/documentation.md), [visual delivery](../references/methods/visual-delivery.md), [completion](../references/methods/completion.md). |

### Sectional apartment building — M1–M9

| ID | Exercise | Method and boundary |
| --- | --- | --- |
| M1 | Apartment mix, households, areas and furnishing | [Housing family](../references/typologies/housing/access-and-court.md), [dwelling fit](../references/typologies/housing/dwelling-fit.md). |
| M2 | Preliminary regular section with dwellings and common core | [Wing/core comparison](../references/typologies/housing/access-and-court.md#worked-revision-of-a-housing-wing-and-court-edge). |
| M3 | Convert regular section to turning and end variants | [Section variants](../references/typologies/housing/section-variants.md). Refit rather than reuse a rotated outline, and reconcile core, fronts, area and access. |
| M4 | Stair/lift core, entries, basement, roof, concierge and stroller storage | [Core through levels](../references/construction/structure/frame-and-core.md#carry-core-routes-and-support-through-every-level), [support program](../references/program/support-program.md), [ground/basement](../references/construction/structure/ground-and-basement.md). |
| M5 | Floors, section and monolithic structural organization | [Frame/core](../references/construction/structure/frame-and-core.md), [wall/floor roles](../references/construction/structure/walls-floors-openings.md). |
| M6 | Wet zones and natural ventilation through ducts | [Natural exhaust](../references/performance/comfort/natural-exhaust-topology.md) and [service routes](../references/space/vertical/section-and-services.md). Trace separation through shafts and roof interfaces. |
| M7 | Facade, enclosure and relation to rooms | [Occupied bays](../references/composition/facade/occupied-bays.md), [assemblies](../references/construction/envelope/assemblies.md). |
| M8 | Quarter connection, court, servicing and ground floor | [Home/court/service](../references/typologies/housing/access-and-court.md#connect-home-court-and-servicing). |
| M9 | Plans, sections, elevations, 3D, indicators and apartment schedule | [Documentation](../operations/documentation.md), [completion](../references/methods/completion.md). |

For the sectional apartment building, include roof access from each section; street/court discharge, vestibules, separate basement entry, waste collection, and a court without private car storage where the coursework requires them.

## Coursework source boundaries

The files below are located through the [Architecture coursework manifest](https://github.com/Krankort224/Architecture/blob/5a0282b0d49792e7688dc2c1f26aca0a8bbcf54d/archive/inventory-2026-09-26/source-path-map.csv). These are brief and teaching sources. Select any operative provision through the [requirements procedure](../references/requirements.md#select-a-jurisdiction-module).

| Brief | Original at the pinned revision | SHA-256 prefix | Usable content and limits |
| --- | --- | --- | --- |
| KP1 | [Pavilion program DOCX](https://github.com/Krankort224/Architecture/blob/5a0282b0d49792e7688dc2c1f26aca0a8bbcf54d/projects/kp1-pavilion/sources/assignment/pavilion-program-2026.docx) | `7db322d91d45` | Body text: program, upper exhibit lift, site/drawing requirements, indicators and teaching appendices; no embedded-graphic inspection. |
| KP1 supplement | [Pavilion PDF](https://github.com/Krankort224/Architecture/blob/5a0282b0d49792e7688dc2c1f26aca0a8bbcf54d/projects/kp1-pavilion/sources/assignment/pavilion-brief-2026.pdf) | `52f7c52e0ac0` | Text layer only. The photographs, maps and graphic-only pages need direct review if relevant. |
| KP2 | [House program DOC](https://github.com/Krankort224/Architecture/blob/5a0282b0d49792e7688dc2c1f26aca0a8bbcf54d/projects/kp2-house/sources/assignment/house-program.doc) | `0703711d0de4` | Text content: household/site/zones, room program, drawing/indicator requirements and appendix; check the page layout separately if relevant. |
| KP2 supplement | [House presentation PDF](https://github.com/Krankort224/Architecture/blob/5a0282b0d49792e7688dc2c1f26aca0a8bbcf54d/projects/kp2-house/sources/assignment/house-assignment-presentation-2026.pdf) | `f98cb2c9b00e` | Text layer: family legend, sequence and deliverables; check graphic-only requirement/site slides separately. Its named site differs from the DOC; applicable brief version is a project decision. |
| KP3 | [Quarter assignment DOCX](https://github.com/Krankort224/Architecture/blob/5a0282b0d49792e7688dc2c1f26aca0a8bbcf54d/projects/kp3-quarter/sources/assignment/quarter-assignment-2025.docx) | `76993a860c2c` | Body text: population, parking, school/preschool, shadows, service/transport diagrams and land/indicator tables. |
| KP3 supplied input | [School/preschool indicators DOCX](https://github.com/Krankort224/Architecture/blob/5a0282b0d49792e7688dc2c1f26aca0a8bbcf54d/projects/kp3-quarter/sources/regulations/school-and-kindergarten-norms.docx) | `756bfa69cff3` | Text includes supplied education-capacity/access indicators attributed to a 2017 resolution. This coursework copy is a teaching input. Confirm any applicable provision through its issuing authority and operative edition. |
| KP4 | [Sectional housing assignment PDF](https://github.com/Krankort224/Architecture/blob/5a0282b0d49792e7688dc2c1f26aca0a8bbcf54d/projects/kp4-apartment-building/sources/assignment/apartment-building-assignment.pdf) | `42bf645c24d3` | Text: requirements/sequence, section variants, cores, wet zones, natural ducts and indicators. Cover year 2020/listed standards do not establish current law. |
