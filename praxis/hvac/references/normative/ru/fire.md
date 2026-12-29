# Fire safety and related HVAC decisions in Russia

Search Statutum first by the exact designation. Follow predecessors and replacements under the [permit and revision rule](../../requirements.md#statutum-for-hvac-decisions). Use the revision in force when the construction permit (РНС) was issued. If the issue date is unknown, use the latest available revision and explain why. Resolve transitions and conflicts with project pins before relying on a provision. Use reference links for verification and fallback.

Use the [Russian catalog](index.md) and [123-ФЗ](basis.md#fire-safety-and-smoke-control) to establish the legal basis, actual use, fire compartment and work type. Read each selected entry through its references. Verify the provision, scope, exclusions and amendments in the text. A register status cannot establish a duty.

For each fire scenario identify the initiating event, affected zone, open and closed paths, commanded equipment states and relevant failures. Record the criterion in its source units and at its specified location. The quantities below describe checks to make. Keep calculated duties and project assumptions separate from verified limits.

- [Systems and fire barriers](#systems-and-fire-barriers)
- [Building types and special conditions](#building-types-and-special-conditions)
- [Transport and process facilities](#transport-and-process-facilities)
- [Structural and plumbing interfaces](#structural-and-plumbing-interfaces)
- [Coverage](#coverage)

## Systems and fire barriers

### HVAC fire safety and smoke control

**Statutum** · `СП 7.13130.2013` — Отопление, вентиляция и кондиционирование. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For new construction and reconstruction check the served zone, enclosure, transit ducts and required modes of general ventilation and smoke control. Check exclusions for civil defence shelters, special process plant, dust extraction (аспирация) and specified hazardous operations. Establish a separate basis for each exclusion. Verify adoption before relying on a proposed amendment, including draft № 4.

Check the trigger and exceptions for each protected space. Locate the required pressure difference (Pa) across the designated boundary or velocity (m/s) through the specified open section. Record the door states, smoke extraction and replacement air paths. Calculate the corresponding flow at the stated density and temperature. Reconcile [СП 60](systems.md#building-hvac-and-internal-supply), the [building use](buildings.md) and the control matrix under [СП 484](#fire-alarms-and-automatic-controls). Verify the [test method](products.md#smoke-control-acceptance-and-periodic-tests) for each measured condition.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/78247e24-7498-426f-991f-83d320a7c0bc)

### Escape routes and exits

**Statutum** · `СП 1.13130.2020` — Системы противопожарной защиты. Эвакуационные пути и выходы · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For exits to corridors, stairs or through a vestibule, establish escape route boundaries, door swing, clear opening area (m²) and door states during evacuation. Pass those states to the pressurization check under [СП 7](#hvac-fire-safety-and-smoke-control). Determine airflow separately.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/9fdcb635-708c-4c67-81a7-83e6baad9ab3)

### Fire resistance of building elements

**Statutum** · `СП 2.13130.2020` — Системы противопожарной защиты. Обеспечение огнестойкости объектов защиты · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For shafts, plant rooms, floor slabs and supports identify the required fire resistance of the construction, including the performance criteria and duration (min). Verify the duct and penetration assembly independently against [СП 7](#hvac-fire-safety-and-smoke-control) and the [tested configuration](products.md).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/90783c81-7eaa-4b90-b774-55ad27e6dfa1)

### Fire spread and compartmentation

**Statutum** · `СП 4.13130.2013` — Системы противопожарной защиты. Ограничение распространения пожара на объектах защиты. Требования к объемно-планировочным и конструктивным решениям · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Map compartments, functional areas and adjacent rooms before separating systems or locating plant. Extract any spacing limits (m) between the specified features and check penetrations with [СП 2](#fire-resistance-of-building-elements) and [СП 7](#hvac-fire-safety-and-smoke-control). Establish the special rules for each unusual occupancy.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/fe915813-95ec-43a6-ab1c-91027e06bf1c)

### Fire and explosion hazard categories

**Statutum** · `СП 12.13130.2009` — Определение категорий помещений, зданий и наружных установок по взрывопожарной и пожарной опасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For production and storage rooms and outdoor installations obtain the substances, quantities, release scenario and accepted hazard category. Verify the calculation basis and units for the category. A room name cannot establish the category or accident scenario. Check separate exhaust and network compatibility against [СП 60](systems.md#building-hvac-and-internal-supply) and the electrical zone under [СП 423](interfaces.md#electrical-installations-in-explosive-atmospheres).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/71a928ce-33aa-4258-ad4c-dd5309d21664)

### Low-voltage fire protection circuits

**Statutum** · `СП 6.13130.2025` — Система обеспечения пожарной безопасности объекта защиты. Электроустановки низковольтные. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For smoke control loads define the low-voltage boundary with the electrical engineer. Coordinate supply circuits, communication lines, operating modes and required service duration (min) at each electrical load.

Search СП 6.13130.2021 as well. The earlier record retained an active flag while ГУ МЧС indicated a transition on 29 June 2026. Resolve it against clause 2 of Order № 1263 of 29 December 2025 and the project dates before choosing either edition.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/40528e45-0061-4e4f-816d-8789a254389f) · [СП 6.13130.2021](https://protect.gost.ru/sp/details/94498c19-6f5c-4d05-b02c-4414517a09e8) · [ГУ МЧС transition notice](https://12.mchs.gov.ru/deyatelnost/nadzornaya-deyatelnost-i-profilakticheskaya-rabota/6-profilaktika-narusheniy-obyazatelnyh-trebovaniy/gazosnabzhenie-na-obektah-zashchity-trebovaniya-pozharnoy-bezopasnosti)

### Evacuation warnings and guidance

**Statutum** · `СП 3.13130.2026` — Системы противопожарной защиты. Система оповещения и управления эвакуацией людей при пожаре. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For warning and evacuation control match each phase to door states and the party issuing each command. Give the warning system designer background sound levels (dB with the specified weighting), measurement locations and plant operating states. That designer checks audible warning performance.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/adbbe747-e283-43c0-bb61-0efd01572113)

### Fire alarms and automatic controls

**Statutum** · `СП 484.1311500.2020` — Системы противопожарной защиты. Системы пожарной сигнализации и автоматизация систем противопожарной защиты. Нормы и правила проектирования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Match detection zones to control zones and identify the devices actually under fire control. Trace command, feedback, permitted delay (s, where specified) and agreed failure state for each fan and damper. Check the extent of protection under [СП 486](#detection-and-suppression-requirements).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/e891a0d8-5003-42a3-8b86-682f26c69f6d)

### Automatic fire suppression

**Statutum** · `СП 485.1311500.2020` — Системы противопожарной защиты. Установки пожаротушения автоматические. Нормы и правила проектирования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Where automatic suppression is present, verify the system type and special rules. Determine which ventilation and smoke extraction states may coincide with suppression. Check clearances (mm) between sprinklers and ducts and any obstruction to discharge.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/ec6c8087-0ec1-4460-a4a3-971261233a28)

### Detection and suppression requirements

**Statutum** · `СП 486.1311500.2020` — Системы противопожарной защиты. Перечень зданий, сооружений, помещений и оборудования, подлежащих защите автоматическими установками пожаротушения и системами пожарной сигнализации. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Use occupancy, category and facility characteristics to establish the need for detection and suppression. Check the exact area (m²), height (m) or other threshold and its exclusions for each building, room or item. Establish fan need and duty separately under [СП 7](#hvac-fire-safety-and-smoke-control).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/8a25e2be-7397-4c9d-ba0c-5d152a9b2973)

### Fire risk reports

**Statutum** · `СП 505.1311500.2021` — Расчет пожарного риска. Требования к оформлению · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

When a fire risk assessment supports the design, check report contents and reconcile the input scenarios with the installed or proposed systems. Trace start times (s), door states and fan duties to the same scenario. Establish the permissible calculation method and its applicability independently.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/7b7278e6-18b1-46a1-af78-6980f31c366b)

## Building types and special conditions

### High-rise fire safety

**Statutum** · `СП 550.1311500.2026` — Здания высотные. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a high-rise residential or public building, confirm the height definition and measurement (m), functional class and work type. Coordinate vertical zoning, pressure differences (Pa) and shaft boundaries with [СП 267](buildings.md#high-rise-buildings) and [СП 253](systems.md#high-rise-systems). Check the cancellation of СП 477.1325800.2020 and verify the transition against the reported start of this edition on 1 June 2026.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/47bdedfd-551c-4343-8c9a-fed7d27e503a) · [СП 477.1325800.2020](https://protect.gost.ru/sp/details/98f1ad5e-f762-413c-ac5c-3c5c8d36071d)

### Parking fire safety

**Statutum** · `СП 551.1311500.2026` — Системы противопожарной защиты. Стоянки автомобилей. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For parking within a building, underground or in a separate structure, establish vehicle mix, storage arrangement, ramps and links to the main building. Check [СП 113](buildings.md#parking-facilities) and the host occupancy. For repair areas use [СП 364](#vehicle-service-and-repair). Verify the cancellation of СП 506.1311500.2021 separately from the reported start of this edition on 1 June 2026.

Keep routine pollutant dilution separate from the fire scenario. Under [СП 7](#hvac-fire-safety-and-smoke-control) check the extraction zone, make-up openings, ramp and gate states, then calculate smoke mass flow (kg/s) and volume flow (m³/s) at the applicable gas state.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/63480a25-98f4-40a3-9de1-22134cb06528) · [СП 506.1311500.2021](https://protect.gost.ru/sp/details/eebc4773-8dd3-4196-a246-02c287feb6f4)

### Mixed-use fire safety

**Statutum** · `СП 456.1311500.2020` — Многофункциональные здания. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For mixed uses verify the specific combination before sharing systems. Map functional parts, common services and passages between compartments. Check which air paths may remain open and the required separation at each crossing against [СП 160](buildings.md#mixed-use-buildings) and [СП 7](#hvac-fire-safety-and-smoke-control).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/e2b220a4-086b-4aa3-9bf8-f64ab65ab3d0)

### Vehicle service and repair

**Statutum** · `СП 364.1311500.2018` — Здания и сооружения для обслуживания автомобилей. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For vehicle servicing or repair identify operations and local exhaust duties (m³/h at each pickup). Check separation from parking areas. For storage alone follow [СП 551](#parking-fire-safety).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/6304c267-1276-408d-b11d-5a655ab6df57)

### Primary schools with preschool units

**Statutum** · `СП 455.1311500.2020` — Блок начальных классов с дошкольным отделением в составе общеобразовательных организаций. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a primary school block with a preschool unit, identify the boundary of the combined block and its ventilation links to the main school. Check system separation and fire commands at that boundary. Classify independent preschools separately under [СП 252](buildings.md#preschools).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/c65b6e55-6f6f-4045-8dc0-225b8a6a9277)

### Timber apartment buildings

**Statutum** · `СП 549.1311500.2026` — Многоквартирные жилые дома с применением конструкций из древесины и древесных материалов. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For apartment buildings using timber or wood-based components confirm material and structural system. Coordinate shaft enclosures and penetration details with [СП 2](#fire-resistance-of-building-elements) and [СП 7](#hvac-fire-safety-and-smoke-control). Verify the fire resistance criteria and duration (min) for each actual assembly.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/77625f5e-6bb0-40dc-82e2-7a15b15fa861)

### Temporary event structures

**Statutum** · `СП 514.1311500.2022` — Временные здания и сооружения для проведения мероприятий с массовым пребыванием людей. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For temporary mass gatherings confirm the structure’s status and operating periods. Check temporary equipment, service crossings and retained clear width (m) along escape routes. Apply the appropriate occupancy rules to permanent halls.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/f5b4e01e-3968-4374-b92b-92c84b9360f6)

### Religious buildings

**Statutum** · `СП 258.1311500.2016` — Объекты религиозного назначения. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For religious buildings identify room functions and air paths between them. Check the permitted connections across each separation. For a protected site also check [СП 388](#religious-heritage-sites) and the authorized extent of intervention.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/c2f4bef4-8597-4548-9f18-b90de9841092)

### Religious heritage sites

**Statutum** · `СП 388.1311500.2018` — Объекты культурного наследия религиозного назначения. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For religious cultural heritage sites identify the protected features (предмет охраны). Verify permissible shaft routes, opening dimensions (mm) and external equipment locations against those features. Ordinary new buildings need their own basis.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/6ed51f6c-c4ce-464a-a814-9f4ce7064b62)

### Ventilated facades

**Statutum** · `СП 518.1311500.2022` — Навесные фасадные системы с воздушным зазором. Обеспечение пожарной безопасности при монтаже, эксплуатации и ремонте · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Where a duct crosses a ventilated cladding system, check the air gap (mm), junction details and installation stage. Verify constraints affecting operation and repair. For other façade systems establish their own basis and check [СП 4](#fire-spread-and-compartmentation).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/8bcea61b-6982-4201-9f1e-7caa08553ad4)

### Fire resistance of steel structures

**Statutum** · `СП 554.1311500.2026` — Системы противопожарной защиты. Конструкции стальные строительные нормы и правила обеспечения огнестойкости · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For steel supports provide loads and reactions (kN) under [СП 20](#structural-loads-and-actions). Check how connections preserve structural fire protection and its required duration (min). Verify duct fire resistance independently.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/3b6bdf8a-6c97-4b04-a275-2518618ae9dc)

### Water suppression in high-bay warehouses

**Statutum** · `СП 241.1311500.2015` — Системы противопожарной защиты. Установки водяного пожаротушения высотных стеллажных складов автоматические. Нормы и правила проектирования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For high-bay rack storage check the design rack arrangement and interference between air distribution and automatic water suppression. Compare duct and sprinkler positions and clearances (mm) with the protected layout. Reclassify other storage arrangements first.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/b995fb15-62ae-4d04-a1c8-3dba1da48e28)

### Oxygen reduction systems

**Statutum** · `СП 526.1311500.2023` — Системы предотвращения пожара. Системы с использованием пригодной для дыхания гипоксической атмосферы. Нормы и правила проектирования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a dedicated hypoxic fire prevention system agree protected volume (m³), leakage at the specified pressure and the oxygen concentration basis with the specialist. Check compatibility with normal air exchange. These conditions require a confirmed special system.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/fe879a20-783e-4fd4-8870-6359920f6b85)

## Transport and process facilities

### Short urban road tunnels

**Statutum** · `СП 166.1311500.2014` — Городские автотранспортные тоннели и путепроводы тоннельного типа с длиной перекрытой части не более 300 м. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an urban road tunnel or tunnel-type overpass check the structure type and covered length (up to 300 m) against the scope. Select a separate basis for a longer or different tunnel. For road tunnel ventilation check [СП 298](systems.md#road-tunnels) and [СП 122](buildings.md#railway-and-road-tunnels).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/11f17b0b-3981-49ee-ac24-680247dd8c1f)

### Railway infrastructure

**Statutum** · `СП 153.13130.2013` — Инфраструктура железнодорожного транспорта. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For railway infrastructure identify transport and staff areas and any shared air paths. Check separation and equipment states at their boundaries. For station complexes follow [СП 417](buildings.md#railway-stations) and check rolling stock requirements independently.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/a53d7a68-2861-4877-8319-7bc422af2404)

### Heliports

**Statutum** · `СП 135.13130.2012` — Вертодромы. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a heliport confirm that the room and intake location fall within scope. Verify any separation distance (m) from the specified reference points. The register shows an effective date before the order date. Resolve that conflict against the original act.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/4260549e-b3a6-4cec-bc99-8aff2cd36629)

### Oil and petroleum storage

**Statutum** · `СП 155.13130.2014` — Склады нефти и нефтепродуктов. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For oil and petroleum product storage establish inventory, operating modes, categories, releases and air intake positions. Verify distances (m) to relevant release points. Assess independent production facilities separately.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/743ae79f-898c-4501-97f8-c7d02a3cd709)

### Vehicle filling stations

**Statutum** · `СП 156.13130.2014` — Станции автомобильные заправочные. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For vehicle filling stations identify fuel type and the process boundary. Check distances (m) between shafts, release sources and intakes. Route repairs to [СП 364](#vehicle-service-and-repair).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/a97eafdf-3db7-41f2-b198-6cfe36e6b3dc)

### Oil and gas fields

**Statutum** · `СП 231.1311500.2015` — Обустройство нефтяных и газовых месторождений. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For oil and gas fields identify development stage, facility type, hazardous zones and the rules for support buildings. Agree zone boundaries and ventilation availability with the process team. Check [industrial safety](basis.md#industrial-hazards) independently of general ventilation.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/765a47d1-64a7-4edf-a891-31e75b703144)

### Liquefied natural gas storage

**Statutum** · `СП 240.1311500.2015` — Хранилища сжиженного природного газа. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For liquefied natural gas (СПГ) storage identify process boundaries and accident scenarios. Check classification under [СП 326](#small-scale-lng-production-and-use). Obtain the release basis (substance, rate and duration) from the process brief before calculating hazardous exhaust duty.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/ebe8844d-5b37-46ec-90af-81da5564d818)

### Small-scale LNG production and use

**Statutum** · `СП 326.1311500.2017` — Объекты малотоннажного производства и потребления сжиженного природного газа. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For small-scale СПГ production and consumption verify classification, capacity on the stated time basis and facility limits. Check storage under [СП 240](#liquefied-natural-gas-storage) and transport interfaces separately under [СП 528](#lng-bunkering-berths) or [СП 530](#railway-lng-fueling-points) as applicable.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/61e2084d-6ff0-44c6-8043-a59ff508d0e4)

### LNG bunkering berths

**Statutum** · `СП 528.1311500.2023` — Бункеровка водного транспорта сжиженным природным газом. Бункерные причалы. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

At a berth for СПГ bunkering check the shore rooms and extent of process release zones. Locate intakes and outlets against the zone boundaries (m). Confirm scope separately for other port buildings.

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/d054c3fb-5ae2-40e7-89f3-cfecbc4650cc)

### Railway LNG fueling points

**Statutum** · `СП 530.1311500.2023` — Пункты экипировки железнодорожного транспорта, работающего на сжиженном природном газе. Требования пожарной безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a railway СПГ servicing point define the limits of the operation and adjoining rooms. Check air paths and separation from those rooms. For the wider station use [СП 153](#railway-infrastructure) and [СП 417](buildings.md#railway-stations).

**Reference** · МЧС России · [Register](https://protect.gost.ru/sp/details/620dc820-ee14-4d0c-ab4f-81e5f27d4a69)

## Structural and plumbing interfaces

### Structural loads and actions

**Statutum** · `СП 20.13330.2016` — Нагрузки и воздействия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Agree equipment and full tank masses (kg), support reactions (kN), vibration, wind and snow at the actual location with the structural engineer (КР). Confirm local capacity at each support separately from the distributed floor load (kN/m²).

**Reference** · Минстрой России · [Register](https://protect.gost.ru/sp/details/bac9e1fe-45f1-401b-8e32-949f4ee27821)

### Internal water supply and drainage

**Statutum** · `СП 30.13330.2020` — Внутренний водопровод и канализация зданий · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For condensate drainage and make-up water agree receiving point, elevations (m with datum), operating mode, flow (L/s) and backflow protection with the plumbing engineer (ВК). Check special effluents and external networks under their own rules.

**Reference** · Минстрой России · [Register](https://protect.gost.ru/sp/details/8cd57a35-8503-4bb8-802a-324b64f3e0e7)

## Coverage

These routes cover 34 fire safety documents plus loads and internal plumbing. The list under 123-ФЗ also contains earlier editions. Verify the applicable provision independently of list membership.

- For work formerly referenced to СП 5, distinguish fire detection and control under [СП 484](#fire-alarms-and-automatic-controls), suppression under [СП 485](#automatic-fire-suppression) and the extent of protection under [СП 486](#detection-and-suppression-requirements). Resolve the conflicting status flags for [СП 6](#low-voltage-fire-protection-circuits) and verify formal adoption of changes to [СП 7](#hvac-fire-safety-and-smoke-control).
- For high-rise buildings and parking check earlier designations against [СП 550](#high-rise-fire-safety) and [СП 551](#parking-fire-safety). Reconcile the [building scope](buildings.md), [system requirements](systems.md) and [product evidence](products.md). Retain requirements for the main building when parking is embedded.
- Refer interfaces with СП 8, СП 10, СП 11, СП 13 and СП 232 to the specialists responsible for those functions and work arrangements. For civil defence, metro or other special structures use the [facility routes](buildings.md). Define the boundary between building and process ventilation before applying any rule.
- For smoke extraction establish the legal and occupancy basis, find the required states, then apply the [engineering method](../../smoke.md). Check power, controls, products and tests together. Record conflicting commands by zone. A product class alone cannot determine airflow.

**Reference** · [123-ФЗ list](https://protect.gost.ru/TrList/84)
