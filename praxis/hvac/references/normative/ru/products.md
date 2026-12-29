# Russia · HVAC equipment, tests and documentation

Start with [Statutum for HVAC decisions](../../requirements.md#statutum-for-hvac-decisions). Search in `statutum-mcp` by the designation shown in each entry. Follow earlier and replacement designations. Select the revision in force on the issue date of the construction permit (РНС). If that date is unknown, use the latest available revision and say why. Check transitions and project pins. When a dated selection is uncertain or conflicts with a project pin, report the conflict and its effect. Use the references for cross-checks and to find the original if the service or text is unavailable. Keep any unsupported conclusion open.

Identify [building use and room function](index.md), [system](systems.md), operating mode and supply boundary. Select the product, test method and evidence needed for the decision. Separate specimen tests, conformity of the supplied product and acceptance of the installed system. Check the cited edition in the applicable list, delivery date, conformity document scope and completeness of the assembly.

Read the complete entry and verify the governing provision. The quantities and units below identify engineering checks. Retain the source's own units, reference conditions, measurement points, exceptions and tolerances. Record project assumptions and calculated results separately.

**Reference** · [Росстандарт standards register](https://protect.gost.ru/gost) for cross-checks and fallback searches.

- [Indoor conditions, surveys and energy calculations](#indoor-conditions-surveys-and-energy-calculations)
- [Air paths, air handling units and fans](#air-paths-air-handling-units-and-fans)
- [Filters and cleanrooms](#filters-and-cleanrooms)
- [Smoke control, fire resistance and special atmospheres](#smoke-control-fire-resistance-and-special-atmospheres)
- [Heating, heat sources and hydronic networks](#heating-heat-sources-and-hydronic-networks)
- [Refrigeration, air conditioning and heat pumps](#refrigeration-air-conditioning-and-heat-pumps)
- [Installation, testing, commissioning and maintenance](#installation-testing-commissioning-and-maintenance)
- [Noise, vibration and measurement conditions](#noise-vibration-and-measurement-conditions)
- [Heat metering and controls](#heat-metering-and-controls)
- [СПДС and drawing set boundaries](#спдс-and-drawing-set-boundaries)
- [Technical regulations](#technical-regulations)
- [Coverage and limits](#coverage-and-limits)

## Indoor conditions, surveys and energy calculations

[22270-2018](#hvac-terminology) · [30494-2011](#indoor-climate-in-housing-and-public-buildings) · [12.1.005-88](#workplace-air-quality) · [12.1.007-76](#hazardous-substance-classification) · [12.4.021-75](#ventilation-system-safety) · [Р 59972-2021](#mechanical-ventilation-in-public-buildings) · [Р 72128-2025](#indoor-swimming-pool-climate) · [31937-2024](#building-condition-surveys) · [31167-2009](#envelope-airtightness-tests) · [25380-2014](#heat-flux-measurements) · [Р 54853-2011](#thermal-resistance-from-heat-flux-measurements) · [26602.1-2023](#window-and-door-thermal-resistance) · [Р 59985-2022](#insulation-properties-in-service) · [Р 54852-2024](#building-envelope-thermography) · [Р 56502-2020](#heating-and-ventilation-efficiency) · [Р 56778-2021](#heating-and-ventilation-energy-use) · [31168-2014](#specific-heating-energy-use-in-housing)

### HVAC terminology

**Statutum** · `ГОСТ 22270-2018` — Системы отопления, вентиляции и кондиционирования. Термины и определения · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Use the same HVAC terms in calculations, specifications and test reports. Select the numerical criteria separately for the room use and operating mode.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/f68c21a5-06df-4530-9a73-0c697f2c1baa) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/e5660924-12ad-4fa6-aa2f-b0dadde61901) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/9b40b68e-2629-4f06-98cc-35e815e6e996) · [Correction (3)](https://protect.gost.ru/gost/changesdetails/9148958c-3e0a-46a4-abc3-5dd19cfab001) · [Correction (4)](https://protect.gost.ru/gost/changesdetails/59c0f93d-ead8-464e-b8c7-b41f5bf958ae)

### Indoor climate in housing and public buildings

**Statutum** · `ГОСТ 30494-2011` — Здания жилые и общественные. Параметры микроклимата в помещениях · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For the occupied zone of a dwelling or public space, select the season and parameter category. Check air temperature (°C), relative humidity (%) and air speed (m/s) at the prescribed locations against the [sanitary criteria](basis.md#exposure-and-indoor-criteria). For industrial work areas use [ГОСТ 12.1.005-88](#workplace-air-quality).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/ddbc6f9b-46cc-437f-b813-054167079af1) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/fae9f369-0be0-4b22-8a59-fa63ce6a6089) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/72bd0f26-f19e-405b-b96b-292dd9ab8e37)

### Workplace air quality

**Statutum** · `ГОСТ 12.1.005-88` — Система стандартов безопасности труда. Общие санитарно-гигиенические требования к воздуху рабочей зоны · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the work activity, emission sources and sampling points in the work area. Check the applicable [hygienic limits](basis.md#exposure-and-indoor-criteria), including the averaging period for each concentration (mg/m³). For the occupied zone of a dwelling see [ГОСТ 30494-2011](#indoor-climate-in-housing-and-public-buildings).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/7835f82d-eca3-444b-956f-d668fe8a4bc0) · Госстандарт СССР · [Correction](https://protect.gost.ru/gost/changesdetails/9846f6e4-3b33-4917-b767-8d458dc1858e) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/66203f5e-b8d7-4243-8bf8-4668a069eb8f)

### Hazardous substance classification

**Statutum** · `ГОСТ 12.1.007-76` — Система стандартов безопасности труда. Вредные вещества. Классификация и общие требования безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the substance and hazard before specifying local exhaust. Obtain emission rates (e.g. mg/s) from the process designer and exposure limits from the applicable hygiene rules. Hazard class alone gives no release rate.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/dd344a3f-6174-4493-bc61-26a7f6396503) · Госстандарт СССР · [Amendment 1](https://protect.gost.ru/gost/changesdetails/21c59394-8517-4e63-bdbe-88c710d0f0c6) · [Amendment 2](https://protect.gost.ru/gost/changesdetails/aaf8c0c8-84e2-4992-a6cf-89dcd356a4cd)

### Ventilation system safety

**Statutum** · `ГОСТ 12.4.021-75` — Система стандартов безопасности труда. Системы вентиляционные. Общие требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check ventilation safety when selecting or inspecting systems for industrial premises, warehouses and public buildings. For mines, metro systems, transport and special structures, establish the sector rules first.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/bdca435a-4ce5-4e86-95b6-24f7aa7055c1) · Госстандарт СССР · [Amendment 1](https://protect.gost.ru/gost/changesdetails/fba18425-d8b2-4c2c-ae6f-87a3ffee34b3)

### Mechanical ventilation in public buildings

**Statutum** · `ГОСТ Р 59972-2021` — Системы вентиляции и кондиционирования воздуха общественных зданий. Технические требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check mechanically ventilated public buildings, including premises within other buildings and changes of use. The scope excludes naturally ventilated buildings. Trace the replacement of ГОСТ Р ЕН 13779-2007 and compare the applicable requirements with [СП 60](systems.md#building-hvac-and-internal-supply).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/acaf0ec3-808b-4ead-817c-3499b9883ea6) · [Correction](https://protect.gost.ru/gost/changesdetails/9ec6c091-48ca-4602-a82e-647b019a8a26)

### Indoor swimming pool climate

**Statutum** · `ГОСТ Р 72128-2025` — Бассейны для плавания. Микроклимат. Общие технические требования и методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

In sports and leisure pool halls, coordinate ventilation, dehumidification and testing with pool water conditions. Match air and water temperatures (°C) and room humidity (%) to the same operating mode. Check scope before extending the criteria to adjoining dry rooms or other aquatic facilities.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/e7d4fffd-2ac4-47c4-8640-a3dbfb4fed70)

### Building condition surveys

**Statutum** · `ГОСТ 31937-2024` — Здания и сооружения. Правила обследования и мониторинга технического состояния · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For reconstruction, establish the condition of the structure and services before changing loads. Check references to the predecessor ГОСТ 31937-2011. A decision on an individual fan also needs [site measurements](#industrial-fan-testing-on-site).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/150801aa-be38-4abc-98d6-6f0d0aadb977) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/9a79827e-a603-4edb-a50b-0e8fa0ea447f)

### Envelope airtightness tests

**Statutum** · `ГОСТ 31167-2009` — Здания и сооружения. Методы определения воздухопроницаемости ограждающих конструкций в натурных условиях · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an on-site envelope airtightness test, record the test boundary, pressure difference (Pa) and airflow (m³/h). Converting this flow to infiltration in use requires a leakage model and operating pressures.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/c1d8daf7-159f-4687-bbaf-96dc05e67fa1) · МГС

### Heat flux measurements

**Statutum** · `ГОСТ 25380-2014` — Здания и сооружения. Метод измерения плотности тепловых потоков, проходящих через ограждающие конструкции · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Measure heat flux density (W/m²) through the selected envelope area. Check the sensor position and operating conditions. A single reading cannot characterize all thermal bridges.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/e6c42c22-52e1-4856-bc61-94487083f33e) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/04f027eb-47ce-430b-9a4d-d8146ef4f357)

### Thermal resistance from heat flux measurements

**Statutum** · `ГОСТ Р 54853-2011` — Здания и сооружения. Метод определения сопротивления теплопередаче ограждающих конструкций с помощью тепломера · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Determine thermal resistance (m²·K/W) with a heat flux meter. Check the construction type and observation conditions. Apply the result to the surveyed area, accounting for [СП 230](systems.md#thermal-bridges).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/32a11256-4d26-4abb-b902-5e19503fde79)

### Window and door thermal resistance

**Statutum** · `ГОСТ 26602.1-2023` — Блоки оконные и дверные. Методы определения сопротивления теплопередаче · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Obtain the thermal resistance (m²·K/W) for the specified window or door assembly. Glazing data alone cannot establish the performance of the complete unit or its installation joint.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/96214f37-05be-466b-a922-8d5ef1c853b5) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/8c446a3f-7a24-44fb-8095-b97b3f4ce6a0)

### Insulation properties in service

**Statutum** · `ГОСТ Р 59985-2022` — Конструкции ограждающие зданий. Методы определения теплотехнических показателей теплоизоляционных материалов и изделий при эксплуатационных условиях · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select thermal properties of factory-made envelope insulation for the expected service conditions. Match conductivity (W/(m·K)) to those conditions. For pipe insulation check [СП 61](systems.md#equipment-and-service-insulation) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/bde6ec06-069d-4996-b30e-67803aa91c80)

### Building envelope thermography

**Statutum** · `ГОСТ Р 54852-2024` — Здания и сооружения. Методы определения показателей теплозащитной оболочки на базе тепловизионного обследования и натурных измерений · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Record the temperature difference (K) across the envelope during thermography. Relate suspected defects to [heat flux measurement points](#heat-flux-measurements). An image without boundary conditions cannot establish the design U-value (W/(m²·K)).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/ca952146-0058-47d2-b4e4-537bd92d4d81)

### Heating and ventilation efficiency

**Statutum** · `ГОСТ Р 56502-2020` — Системы обеспечения микроклимата. Оценка энергетической эффективности систем отопления и вентиляции при проектировании зданий · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

At design stage, compare heating losses and system operating energy over the same period and within the method's boundaries. An appliance rating alone cannot establish system performance. Distinguish predictions from meter readings.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/fe1aee7d-c0a2-491f-a683-58eff50440ec)

### Heating and ventilation energy use

**Statutum** · `ГОСТ Р 56778-2021` — Здания жилые и общественные. Оценка потребления тепловой энергии на отопление и вентиляцию · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Relate calculated space heating and ventilation energy to climate, floor area and the form of the residential or public building. Keep annual energy use (e.g. kWh/year) separate from peak plant capacity (kW).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5207094a-7d1f-4a58-adb3-e3cfdb6efccc)

### Specific heating energy use in housing

**Statutum** · `ГОСТ 31168-2014` — Здания жилые. Метод определения удельного потребления тепловой энергии на отопление · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For housing, check the building type and the limits of the heated spaces and extract system. Take the period and normalization basis from the method before reporting specific heating energy. For public buildings see [ГОСТ Р 56778-2021](#heating-and-ventilation-energy-use).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/9cf700bf-debb-430a-a09c-8f4103bc6373) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/ea383639-b69b-49ba-8d5e-07351d638350) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/f83967c0-5065-4479-a97b-b1ed1960e3c6)

## Air paths, air handling units and fans

[Р 72294-2025](#essential-properties-of-ventilation-products) · [Р 70349-2022](#duct-classification) · [32548-2023](#air-terminal-specifications) · [32549-2013](#displacement-ventilation-terminal-tests) · [Р ЕН 12238-2012](#mixing-ventilation-terminal-tests) · [Р 71461-2024](#damper-airflow-tests) · [Р 71460-2024](#performance-of-air-handling-unit-sections) · [Р 72528-2026](#casing-tests-for-air-handling-units) · [Р 71374-2024](#ductless-residential-ventilation-units) · [Р 71375-2024](#ducted-residential-ventilation-units) · [27330-97](#water-and-steam-air-heaters) · [26548-85](#water-and-steam-air-heater-tests) · [Р 72529-2026](#heating-and-cooling-coil-capacity-tests) · [Р ИСО 27327-1-2012](#air-curtain-performance-tests) · [10616-2015](#centrifugal-and-axial-fan-dimensions) · [5976-2020](#general-purpose-centrifugal-fans) · [11442-2020](#general-purpose-axial-fans) · [24814-81](#centrifugal-roof-fans) · [24857-81](#axial-roof-fans) · [34662-2020](#in-line-fan-selection) · [10921-2017](#centrifugal-and-axial-fan-performance-tests) · [ISO 5802-2012](#industrial-fan-testing-on-site) · [34055-2016](#jet-fan-thrust-tests) · [31961-2012](#industrial-fan-energy-efficiency) · [33660-2015](#fan-efficiency-classes) · [15150-69](#equipment-climate-ratings)

### Essential properties of ventilation products

**Statutum** · `ГОСТ Р 72294-2025` — Изделия строительные для систем вентиляции. Классификация и номенклатура существенных характеристик · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Classify the construction product used in the ventilation system and identify the essential properties to specify. Obtain evidence of the values for the actual variant offered.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/dcff703a-b659-499b-9af1-9b9a564470f9)

### Duct classification

**Statutum** · `ГОСТ Р 70349-2022` — Вентиляция зданий. Воздуховоды. Классификация и основные параметры · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Classify the duct by system and operating parameters before selecting construction. For smoke duty check [fire resistance](#duct-fire-resistance-tests) and [installation](#fire-resistant-duct-installation) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/49837a8a-712d-483a-b598-21ed797868bb)

### Air terminal specifications

**Statutum** · `ГОСТ 32548-2023` — Вентиляция зданий. Воздухораспределительные устройства. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the air terminal type and its conditions in the duct system. Trace references to the predecessor ГОСТ 32548-2013. Choose the jet assessment method for [displacement](#displacement-ventilation-terminal-tests) or [mixing](#mixing-ventilation-terminal-tests) supply.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/caae22a8-cf92-441c-ab1d-5e870e687136) · МГС

### Displacement ventilation terminal tests

**Statutum** · `ГОСТ 32549-2013` — Вентиляция зданий. Воздухораспределительные устройства. Аэродинамические испытания и оценка применения для вытесняющей вентиляции · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For displacement ventilation, compare the tested supply conditions and air speed (m/s) with the occupied zone requirements. For mixing systems see [ГОСТ Р ЕН 12238-2012](#mixing-ventilation-terminal-tests).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/eaf9f9e9-c0a1-4c46-8671-84238b50a85c) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/a1cf7042-fe21-4d12-a4c8-5a28227b3dea)

### Mixing ventilation terminal tests

**Statutum** · `ГОСТ Р ЕН 12238-2012` — Вентиляция зданий. Воздухораспределительные устройства. Аэродинамические испытания и оценка применения для перемешивающей вентиляции · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Use laboratory results for mixing air terminals with comparable grille surroundings. Reassess changes in mounting or adjacent surfaces. For displacement supply see [ГОСТ 32549-2013](#displacement-ventilation-terminal-tests).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/af679305-ca25-411c-b435-380501782f49)

### Damper airflow tests

**Statutum** · `ГОСТ Р 71461-2024` — Вентиляция зданий. Воздухораспределительные устройства. Аэродинамические испытания клапанов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Obtain the damper pressure drop (Pa) against airflow (m³/h) at the intended blade position. A resistance test provides no fire resistance rating.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/ca5b2894-9df6-4462-8660-fe6844e3c89f)

### Performance of air handling unit sections

**Statutum** · `ГОСТ Р 71460-2024` — Вентиляция зданий. Кондиционеры центральные. Оценка эксплуатационных характеристик отдельных блоков и компонентов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check each air handling unit section at comparable inlet conditions. Pass the outlet state of each section to the next. Check [casing mechanics](#casing-tests-for-air-handling-units) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/e13a5a74-0bae-457b-b7b9-c9b531cbca6f)

### Casing tests for air handling units

**Statutum** · `ГОСТ Р 72528-2026` — Вентиляция зданий. Кондиционеры центральные. Механические характеристики · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Confirm the effective date of the method for central air handling unit mechanical performance before specifying a casing test. Exclude domestic air conditioners, fan coil units and process air treatment. Filter bypass leakage testing cannot establish HEPA performance.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/2afac4f1-8dd8-406e-8812-a5593e1754d0)

### Ductless residential ventilation units

**Statutum** · `ГОСТ Р 71374-2024` — Вентиляция зданий. Эксплуатационные испытания оборудования для вентиляции жилых помещений. Испытание на определение рабочих характеристик механических приточных и вытяжных вентиляционных установок без воздуховодов для систем механической вентиляции, включая рекуперацию тепла, и предназначенных для одного помещения · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a single-room ductless residential unit, compare declared airflow (m³/h) and heat recovery performance with the test conditions. For a duct network see [ГОСТ Р 71375-2024](#ducted-residential-ventilation-units).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/502566b1-e923-4e78-82a7-6706d38c4253)

### Ducted residential ventilation units

**Statutum** · `ГОСТ Р 71375-2024` — Вентиляция зданий. Эксплуатационные испытания оборудования для вентиляции жилых помещений. Испытание на определение рабочих характеристик механических приточных и вытяжных вентиляционных установок с воздуховодами, включая рекуперацию тепла · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For ducted residential supply or extract units, check heat recovery at the specified airflow (m³/h) and external resistance (Pa). For ductless units see [ГОСТ Р 71374-2024](#ductless-residential-ventilation-units).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/86c9fa67-2187-4cf2-bf4f-6ee2c5a00c90)

### Water and steam air heaters

**Statutum** · `ГОСТ 27330-97` — Воздухонагреватели. Типы и основные параметры · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select the type and basic ratings of a general-purpose water or steam air heater. Verify heat output (kW) by [testing](#water-and-steam-air-heater-tests). Assess electric heaters separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/186210ec-896c-498b-a51a-0847fc8e7bba) · МГС

### Water and steam air heater tests

**Statutum** · `ГОСТ 26548-85` — Воздухонагреватели. Методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a water or steam air heater, match the test fluid, its state and the flow rates to the installation before using the heat output (kW). Use a separate method for cooling coils.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/c45e4786-171e-4f21-bac3-cc3022e52602) · Госстандарт СССР · [Amendment 1](https://protect.gost.ru/gost/changesdetails/17b85195-decd-4429-aaac-f521e8dee618)

### Heating and cooling coil capacity tests

**Statutum** · `ГОСТ Р 72529-2026` — Теплообменники. Воздухоохладители и воздухонагреватели с принудительной циркуляцией. Методы испытаний для определения производительности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a forced-circulation heat exchanger, identify the surface type and fluid conditions used to test capacity (kW). Check the complete unit separately from the individual section.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/6d01fa48-3907-4702-aca5-c835ad0fd967)

### Air curtain performance tests

**Statutum** · `ГОСТ Р ИСО 27327-1-2012` — Вентиляторы. Агрегаты воздушной завесы. Часть 1. Лабораторные методы испытаний для оценки аэродинамических характеристик · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Compare the air curtain's laboratory airflow (m³/h) and velocity field (m/s) with the opening geometry. Verify the installed curtain on site for acceptance.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/d05e0237-1ff6-4bb1-8e05-6c2cfe3d7c95)

### Centrifugal and axial fan dimensions

**Statutum** · `ГОСТ 10616-2015` — Вентиляторы радиальные и осевые. Размеры и параметры · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a centrifugal or axial fan, reconcile type, dimensions, airflow (m³/h) and pressure (Pa) at the assumed air density (kg/m³). Find the duty point against the network curve. A catalog maximum alone cannot establish it.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/c880fd64-e52d-40ed-93df-a269ea3c077f) · МГС

### General-purpose centrifugal fans

**Statutum** · `ГОСТ 5976-2020` — Вентиляторы радиальные общего назначения. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a general-purpose centrifugal fan handling ordinary air, check the inlet arrangement and construction. Establish separate suitability for special media, smoke duty and explosive atmospheres.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5631588f-fcf0-4d42-9ec6-4fde6014309f) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/1b44ac7e-2eaa-4e9b-a5a6-13fce92f2c3b)

### General-purpose axial fans

**Statutum** · `ГОСТ 11442-2020` — Вентиляторы осевые общего назначения. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a general-purpose axial fan, check the number of stages, allowable medium and pressure range (Pa). Verify applicability to [jet fan duty](#jet-fan-thrust-tests) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/a846468f-bf11-4e12-88b2-569a5eb6cf09) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/4d4bdf89-b68a-4a0a-b497-876bd07f434b)

### Centrifugal roof fans

**Statutum** · `ГОСТ 24814-81` — Вентиляторы крышные радиальные. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a centrifugal roof fan handling a non-explosive mixture, check temperature (°C), corrosiveness and fit to the roof curb. For smoke extraction also check [ГОСТ Р 53302-2009](#smoke-exhaust-fan-fire-resistance).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/b1848f0c-eac8-47b1-8957-54c2d10ac8f9) · Госстандарт СССР · [Amendment 2](https://protect.gost.ru/gost/changesdetails/6076e328-321b-4f2a-a72f-5acea9e5b08f) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/ec1c2632-4008-47aa-93fc-ffec8e40d3f4)

### Axial roof fans

**Statutum** · `ГОСТ 24857-81` — Вентиляторы крышные осевые. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an axial roof fan exhausting directly without ducts, verify unobstructed inlet flow. Check special designs against their own requirements.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/b2a2b01b-d3a8-4f1b-b9a0-84e59b97169d) · Госстандарт СССР · [Amendment 2](https://protect.gost.ru/gost/changesdetails/91ffcd51-0919-493e-98f5-d86a1f007963) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/0f515403-6fee-4a10-a2af-2957f9d8f12d)

### In-line fan selection

**Statutum** · `ГОСТ 34662-2020` — Вентиляторы канальные. Классификация и параметры · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Establish the in-line fan duty and connection sizes. If adjacent fittings change, recheck airflow (m³/h) and pressure (Pa) with the fan in the network.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/f16bab96-5808-4c0a-9378-81411a9dacab) · МГС

### Centrifugal and axial fan performance tests

**Statutum** · `ГОСТ 10921-2017` — Вентиляторы радиальные и осевые. Методы аэродинамических испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Compare centrifugal or axial fan curves at matching test configurations and pressure definitions. For in-situ testing see [ГОСТ ISO 5802-2012](#industrial-fan-testing-on-site).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/1eb76efd-09c5-4283-bee0-3a08e1bee8d3) · МГС

### Industrial fan testing on site

**Statutum** · `ГОСТ ISO 5802-2012` — Вентиляторы промышленные. Испытания в условиях эксплуатации · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an industrial fan handling a single-phase fluid, define measurement stations for the fan and the complete installation separately. Check airflow (m³/h) and pressure (Pa) on site. Verify distribution to rooms independently.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/8028d51f-8b89-4ae8-b5d4-84730869b6c8) · МГС

### Jet fan thrust tests

**Statutum** · `ГОСТ 34055-2016` — Вентиляторы промышленные. Испытания и определение характеристик струйных вентиляторов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Use the jet fan test to check thrust (N). Exclude ducted fans. Normal-duty thrust gives no evidence of fire endurance. For car parks also check [СП 300](systems.md#parking-jet-ventilation).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/9ca51c9a-553e-455c-8f61-e46d4bc343be) · МГС

### Industrial fan energy efficiency

**Statutum** · `ГОСТ 31961-2012` — Вентиляторы промышленные. Показатели энергоэффективности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For industrial fan energy efficiency, establish whether the power boundary includes the motor and drive. Estimate annual energy (kWh) from the flow and control schedule across operating modes.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/9e41ef2f-a022-40c0-8aac-6dc4bc51a2f3) · МГС

### Fan efficiency classes

**Statutum** · `ГОСТ 33660-2015` — Вентиляторы. Классификация по эффективности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the efficiency class of the electrically driven fan. Check actual efficiency (%) at design duty and the criteria applicable to that product separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/22c57450-a6cd-495c-bfac-bc34714ae64a) · МГС

### Equipment climate ratings

**Statutum** · `ГОСТ 15150-69` — Машины, приборы и другие технические изделия. Исполнения для различных климатических районов. Категории, условия эксплуатации, хранения и транспортирования в части воздействия климатических факторов внешней среды · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select the climatic version and exposure category for installation, storage and transport. Verify performance at the outdoor design conditions from [СП 131](systems.md#climate-design-conditions) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/711fda4f-2b42-4cf9-8892-a42db255d1cb) · Комитет стандартов, мер и измерительных приборов при Совете Министров СССР · [Correction](https://protect.gost.ru/gost/changesdetails/18020fe8-751d-4190-bd9c-5ab1f1a34d75) · [Amendment 5](https://protect.gost.ru/gost/changesdetails/8d516ca7-ad27-421c-b114-56777fc86b87) · [Amendment 2](https://protect.gost.ru/gost/changesdetails/4fff79d2-c8df-447f-88f6-15f84e7924ee) · [Amendment 3](https://protect.gost.ru/gost/changesdetails/7f7551a1-a6da-4fcd-9840-8a5bfad6e970) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/bbb3e7bb-7279-423a-b68d-7287c90d9ab2) · [Amendment 4](https://protect.gost.ru/gost/changesdetails/2a1af90c-ae02-401a-94dd-50ca1d974aea)

## Filters and cleanrooms

[30528-97](#ventilation-filter-types) · [Р 70064.1-2022](#filter-classes-by-particle-capture) · [Р 70064.2-2022](#fractional-efficiency-and-filter-pressure-drop) · [Р 70064.3-2022](#filter-dust-loading) · [Р 70064.4-2022](#filter-conditioning-before-testing) · [Р ЕН 779-2014](#general-ventilation-filter-ratings-2014) · [Р 71490-2024](#general-ventilation-filter-ratings-2024) · [Р 72002-2025](#installed-filter-performance-tests) · [Р 71176-2023](#high-efficiency-filter-classification) · [Р 72074-2025](#cleanroom-filter-integrity-tests) · [Р 56638-2015](#cleanroom-ventilation-and-air-conditioning) · [Р 52539-2006](#air-cleanliness-in-healthcare-facilities) · [Р ИСО 14644-1-2017](#cleanroom-particle-classification) · [Р ИСО 14644-2-2020](#cleanroom-particle-monitoring) · [Р ИСО 14644-3-2020](#cleanroom-test-methods) · [Р ИСО 14644-4-2025](#cleanroom-design-and-commissioning) · [Р ИСО 14644-5-2026](#cleanroom-operation)

### Ventilation filter types

**Statutum** · `ГОСТ 30528-97` — Системы вентиляционные. Фильтры воздушные. Типы и основные параметры · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the air filter type and basic parameters for the ventilation system. Select the applicable classification and test for particle removal and dust loading.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/6586c010-c4d3-4b5a-afe1-3ca168de99b4) · МГС

### Filter classes by particle capture

**Statutum** · `ГОСТ Р 70064.1-2022` — Фильтры очистки воздуха общего назначения. Часть 1. Технические характеристики, требования и система классификации, основанная на эффективности улавливания взвешенных частиц (ePM) · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For general ventilation filters, select the particle efficiency class using [fractional efficiency](#fractional-efficiency-and-filter-pressure-drop), [dust loading](#filter-dust-loading) and [conditioning](#filter-conditioning-before-testing) data. Check the transition to [ГОСТ Р 71490-2024](#general-ventilation-filter-ratings-2024). For HEPA filters see [ГОСТ Р 71176-2023](#high-efficiency-filter-classification).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/9e2627f1-9059-432c-bc1a-efa819992840) · [Validity restriction (1)](https://protect.gost.ru/gost/changesdetails/523923c9-07ba-4883-b423-d40c10e5a2bb) · [Validity restriction (2)](https://protect.gost.ru/gost/changesdetails/edd50857-8d7e-488b-a1c9-c1916f5b4445)

### Fractional efficiency and filter pressure drop

**Statutum** · `ГОСТ Р 70064.2-2022` — Фильтры очистки воздуха общего назначения. Часть 2. Определение фракционной эффективности и перепада давления · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Compare fractional efficiency (%) and pressure drop (Pa) at stated airflow (m³/h) and test conditions. For a dust-loaded filter check [ГОСТ Р 70064.3-2022](#filter-dust-loading). Verify the transition date for [ГОСТ Р 71490-2024](#general-ventilation-filter-ratings-2024).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/a473bcba-ca02-4715-af68-c2a494b1daf1) · [Validity restriction (1)](https://protect.gost.ru/gost/changesdetails/f63a7f5b-52d3-4973-94eb-aa631338ee18) · [Validity restriction (2)](https://protect.gost.ru/gost/changesdetails/768254ef-446c-4c53-8123-31ada721a610)

### Filter dust loading

**Statutum** · `ГОСТ Р 70064.3-2022` — Фильтры очистки воздуха общего назначения. Часть 3. Определение зависимости пылезадерживающей способности и перепада давления от массы уловленной контрольной пыли · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For fan sizing obtain the pressure drop (Pa) as a function of accumulated test dust mass (g). Laboratory dust capacity alone gives no replacement interval in service. Check the transition to [ГОСТ Р 71490-2024](#general-ventilation-filter-ratings-2024).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/48b42f9c-97d1-4c92-a281-dfdc1c420ff2) · [Validity restriction (1)](https://protect.gost.ru/gost/changesdetails/80601ddd-b276-4eb8-9a15-90cdb95168df) · [Validity restriction (2)](https://protect.gost.ru/gost/changesdetails/cae9a095-95fa-4bb5-82d8-f191ed9723ac)

### Filter conditioning before testing

**Statutum** · `ГОСТ Р 70064.4-2022` — Фильтры очистки воздуха общего назначения. Часть 4. Метод кондиционирования для определения минимальной фракционной эффективности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Verify how the filter element was conditioned before measuring minimum fractional efficiency (%). Conditioning alone cannot assign a class. Compare the result with [ГОСТ Р 70064.1-2022](#filter-classes-by-particle-capture) and [ГОСТ Р 71490-2024](#general-ventilation-filter-ratings-2024).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/17bc92fd-ae6f-40a0-8c76-7e2acd4fa71c) · [Validity restriction (1)](https://protect.gost.ru/gost/changesdetails/dfe22991-9df5-464d-8a2c-2b207cdfaee4) · [Validity restriction (2)](https://protect.gost.ru/gost/changesdetails/e19f1af1-23dd-43bf-b83b-a7c7ac1e92d2)

### General ventilation filter ratings 2014

**Statutum** · `ГОСТ Р ЕН 779-2014` — Фильтры очистки воздуха общего назначения. Определение технических характеристик · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a general ventilation filter with a legacy marking, recover the original test method and check the transition to [ГОСТ Р 71490-2024](#general-ventilation-filter-ratings-2024). Similar class names provide no conversion between classification systems.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/2aa06a18-94a1-43be-8969-4e5139c4bec3) · [Validity restriction (1)](https://protect.gost.ru/gost/changesdetails/ad357c10-e1f0-4a4a-b64b-1cc5b67a5667) · [Validity restriction (2)](https://protect.gost.ru/gost/changesdetails/140723d4-c401-47a8-8c62-ba606c0401fc)

### General ventilation filter ratings 2024

**Statutum** · `ГОСТ Р 71490-2024` — Фильтры очистки воздуха общего назначения. Определение технических характеристик · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check the transition from [ГОСТ Р ЕН 779-2014](#general-ventilation-filter-ratings-2014) and all four parts of ГОСТ Р 70064. Compare the purchase date and contract terms with the decisions deferring entry into force. For the installed filter system also check [ГОСТ Р 72002-2025](#installed-filter-performance-tests).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/397ff7ba-b7e5-40fe-8289-7601cbf3179d) · [Deferral (1)](https://protect.gost.ru/gost/changesdetails/6f151088-6e5a-4e54-8f55-7a9c9d273b74) · [Deferral (2)](https://protect.gost.ru/gost/changesdetails/b2d8252e-1168-49e8-bca4-50a61193e61e)

### Installed filter performance tests

**Statutum** · `ГОСТ Р 72002-2025` — Фильтры очистки воздуха общего назначения. Испытания установленных фильтров и фильтрующих систем в условиях применения для определения эффективности улавливания частиц заданного размера и перепада давления · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an installed general ventilation filter, record airflow, particle size (µm), collection efficiency (%) and pressure drop (Pa) in service. Cleanrooms require a separate [integrity check](#cleanroom-filter-integrity-tests) where applicable.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/0f90c343-c982-436b-b37f-af4ff0d49948)

### High-efficiency filter classification

**Statutum** · `ГОСТ Р 71176-2023` — Высокоэффективные фильтры очистки воздуха ЕРА, HEPA и ULPA. Часть 1. Классификация, методы испытаний, маркировка · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Match EPA, HEPA or ULPA classification and marking to the actual product and test report. Check order № 1383-ст to resolve the year discrepancy between the deferral field (0205) and its text and main record (2025). Inspect the installation separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/4c3f428a-7d07-4e3e-8ece-f90cbdfb1330) · [Deferral](https://protect.gost.ru/gost/changesdetails/4515995e-330d-4b62-b68c-cdbadf518c88)

### Cleanroom filter integrity tests

**Statutum** · `ГОСТ Р 72074-2025` — Высокоэффективные фильтры очистки воздуха. Контроль целостности фильтров в чистых помещениях и оборудовании с неоднонаправленным потоком воздуха · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check the filter class and integrity test method for a cleanroom or equipment with non-unidirectional airflow. Establish [room classification](#cleanroom-particle-classification) independently.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/3ec160ec-9a3b-44dd-b0dc-dba2e23afec8)

### Cleanroom ventilation and air conditioning

**Statutum** · `ГОСТ Р 56638-2015` — Чистые помещения. Вентиляция и кондиционирование воздуха. Общие требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Relate cleanroom airflow (m³/h), pressure differences (Pa) and filtration to the process. Verify the HVAC configuration separately from [particle classification](#cleanroom-particle-classification).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5148c2e4-ccac-4dee-a6aa-379f97c2a9f8)

### Air cleanliness in healthcare facilities

**Statutum** · `ГОСТ Р 52539-2006` — Чистота воздуха в лечебных учреждениях. Общие требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

In healthcare facilities, identify room function, clinical procedures, flow paths and cleaning schedule. Coordinate air cleanliness with applicable [sanitary rules](basis.md#sector-rules) and [healthcare requirements](buildings.md#healthcare-facilities).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/b7b4ca9a-58ae-4482-92fe-f709a64e5c9c)

### Cleanroom particle classification

**Statutum** · `ГОСТ Р ИСО 14644-1-2017` — Чистые помещения и связанные с ними контролируемые среды. Часть 1. Классификация чистоты воздуха по концентрации частиц · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Classify the room at a defined occupancy state using particle count per m³ for each specified size range. Particle counts alone cannot establish microbiological safety. For tests see [ГОСТ Р ИСО 14644-3-2020](#cleanroom-test-methods).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/7e3244e9-a79e-423d-8936-e3e0869f57f4)

### Cleanroom particle monitoring

**Statutum** · `ГОСТ Р ИСО 14644-2-2020` — Чистые помещения и связанные с ними контролируемые среды. Часть 2. Текущий контроль для подтверждения постоянного соответствия чистоты воздуха по концентрации частиц · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select particle monitoring locations and frequency for actual operating modes. A single acceptance test cannot demonstrate continued compliance over time.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/01e7f620-38e8-406a-8e0d-456750ae0008)

### Cleanroom test methods

**Statutum** · `ГОСТ Р ИСО 14644-3-2020` — Чистые помещения и связанные с ними контролируемые среды. Часть 3. Методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select the cleanroom test method for the specified state of the facility and procedure conditions. Coordinate [classification](#cleanroom-particle-classification) and [ongoing monitoring](#cleanroom-particle-monitoring) with the tests.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/f7e1b345-7602-4c76-88e1-de3d265ae582) · [Correction](https://protect.gost.ru/gost/changesdetails/365664ec-7988-407e-9f58-cb3c73fd6bae)

### Cleanroom design and commissioning

**Statutum** · `ГОСТ Р ИСО 14644-4-2025` — Чистые помещения и связанные с ними контролируемые среды. Часть 4. Проектирование, строительство и ввод в эксплуатацию · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Coordinate cleanroom services with the process and test program through design, construction and commissioning. For routine operation see [ГОСТ Р ИСО 14644-5-2026](#cleanroom-operation).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/ccaf86e1-3a88-4f23-be9d-a2b6240a7374)

### Cleanroom operation

**Statutum** · `ГОСТ Р ИСО 14644-5-2026` — Чистые помещения и связанные с ними контролируемые среды. Часть 5. Эксплуатация · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Verify access controls and procedures for maintaining cleanliness during operation. Establish the process boundary and any special sector requirements separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/390ff78c-9242-4a8e-84fe-5b2e1aa98f11)

## Smoke control, fire resistance and special atmospheres

[Р 53300-2009](#smoke-control-acceptance-and-periodic-tests) · [Р 70827-2023](#hot-smoke-tests-in-car-parks) · [Р 56077-2014](#smoke-control-component-airflow-tests) · [Р 53302-2009](#smoke-exhaust-fan-fire-resistance) · [34720-2021](#interstate-fire-damper-tests) · [Р 53301-2019](#national-fire-damper-tests) · [Р 70848-2023](#pressure-relief-damper-fire-resistance) · [Р 70849-2023](#non-return-damper-fire-resistance) · [Р 72475-2025](#fire-resistance-of-smoke-exhaust-controls) · [Р 53299-2019](#duct-fire-resistance-tests) · [Р 70094-2022](#fire-resistant-duct-installation) · [34946-2023](#automatic-smoke-curtains) · [Р 53303-2009](#smoke-leakage-through-doors-and-gates) · [Р 53306-2009](#fire-resistance-of-polymer-pipe-penetrations) · [30244-94](#building-material-combustibility) · [31610.13-2019](#room-ventilation-for-explosion-protection) · [12.4.026-2015](#safety-signs-and-markings)

### Smoke control acceptance and periodic tests

**Statutum** · `ГОСТ Р 53300-2009` — Противодымная защита зданий и сооружений. Методы приемо-сдаточных и периодических испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For acceptance and periodic testing of an installed smoke control system, select the [fire scenario](fire.md#hvac-fire-safety-and-smoke-control), opening states and measurement points. Identify the applicable airflow (m³/h), velocity (m/s) or differential pressure (Pa) for each state. Keep site testing separate from product fire tests and conformity assessment under [ТР ЕАЭС 043/2017](#fire-safety-and-firefighting-products).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/8f5e6de8-3d05-45ec-b59a-b4d6f4236678) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/8fd5c65f-1308-418b-8ed6-13f93eb1d5a2) · [Correction](https://protect.gost.ru/gost/changesdetails/1e155533-cd15-43a0-b734-97b97fe2d7e5)

### Hot smoke tests in car parks

**Statutum** · `ГОСТ Р 70827-2023` — Системы противодымной вентиляции стоянок автомобилей. Метод испытаний при имитации пожара с использованием горячего дыма · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a car park, check whether the hot smoke fire simulation method suits the site and test program. Determine the [design airflow](systems.md#parking-jet-ventilation) separately and retain the checks under [ГОСТ Р 53300-2009](#smoke-control-acceptance-and-periodic-tests).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/91f6ed77-a535-4ac9-a8ad-6f74793340ee)

### Smoke control component airflow tests

**Statutum** · `ГОСТ Р 56077-2014` — Методы аэродинамических испытаний конструкций и оборудования противодымной защиты зданий · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Establish the aerodynamic characteristics of a smoke control component explicitly covered by the method. Match the hatch or other device to the tested configuration and verify fire resistance separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/85b37b42-5b02-4ffa-828c-fee2fec52a8b)

### Smoke exhaust fan fire resistance

**Statutum** · `ГОСТ Р 53302-2009` — Оборудование противодымной защиты зданий и сооружений. Вентиляторы. Метод испытаний на огнестойкость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a smoke exhaust fan, including a dual-purpose fan, match the variant, temperature (°C) and exposure duration (min) to the fire test report. For normal performance see [ГОСТ 10921-2017](#centrifugal-and-axial-fan-performance-tests).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/bb75ae49-b7fe-4ce7-a978-05665d865323) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/b31e3f07-e78d-4fa2-bdcb-189e2a79d8fe)

### Interstate fire damper tests

**Statutum** · `ГОСТ 34720-2021` — Клапаны противопожарные вентиляционных систем. Метод испытания на огнестойкость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the fire or smoke damper type, including dual-action dampers, or the smoke vent. Check the mounting method and scope of the fire test report. Confirm the test standard against the applicable lists under [ТР ЕАЭС 043/2017](#fire-safety-and-firefighting-products).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/dabdc2e0-7415-4e01-8938-9c33496c5b0b) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/e20e22c7-7e19-43cd-b896-b08e74579660) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/a0f73714-f7ee-4566-a75b-06fa6458304b)

### National fire damper tests

**Statutum** · `ГОСТ Р 53301-2019` — Клапаны противопожарные вентиляционных систем. Метод испытаний на огнестойкость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For the national fire damper test method, check the product list and test report date. The same effective date shown for this method and [ГОСТ 34720-2021](#interstate-fire-damper-tests) does not establish interchangeability.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/444087fe-2f3a-4cf7-ae11-bbcc57d43310) · [Deferral (1)](https://protect.gost.ru/gost/changesdetails/61479a02-9c00-469e-8e97-5022bd0ecf10) · [Deferral (2)](https://protect.gost.ru/gost/changesdetails/9ca9f5bc-d0d2-4597-a922-ef197a6197f1) · [Deferral (3)](https://protect.gost.ru/gost/changesdetails/b1476bf2-6c34-425b-b1ab-fb19e8905a59)

### Pressure relief damper fire resistance

**Statutum** · `ГОСТ Р 70848-2023` — Оборудование противодымной защиты зданий и сооружений. Клапаны избыточного давления. Метод испытаний на огнестойкость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a pressure relief damper in the enclosure of a pressurized space, verify installation and fire resistance. Calculate door opening force (N) separately at the relevant pressure difference (Pa).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/09b4f5d8-bd65-40e2-9fbd-00869a677dc1)

### Non-return damper fire resistance

**Statutum** · `ГОСТ Р 70849-2023` — Оборудование противодымной защиты зданий и сооружений. Клапаны обратные. Метод испытаний на огнестойкость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a smoke exhaust non-return damper, check the fire test scope. If the damper forms part of a fire-rated fan and appears in its documentation, verify the exclusion and the exact assembly tested.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/becc8719-9762-4fb2-9c63-263320338e70)

### Fire resistance of smoke exhaust controls

**Statutum** · `ГОСТ Р 72475-2025` — Оборудование противодымной защиты зданий и сооружений. Устройства регулирования параметров систем противодымной вентиляции. Метод испытаний на огнестойкость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check fire resistance for the actual smoke exhaust control device. Assess commissioning procedures and airflow tolerances separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/a205c9e9-d3a2-4a72-9684-3f6a0813e771)

### Duct fire resistance tests

**Statutum** · `ГОСТ Р 53299-2019` — Воздуховоды. Метод испытаний на огнестойкость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Match the duct, shaft or applicable expansion joint to the tested orientation and construction. The insulation's [combustibility group](#building-material-combustibility) alone cannot establish assembly fire resistance.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5c436e71-9b0e-493e-8da3-9d39ceab296e) · [Deferral (1)](https://protect.gost.ru/gost/changesdetails/36e8401d-efab-404b-a3c9-1be7c2ef51b8) · [Deferral (2)](https://protect.gost.ru/gost/changesdetails/d92115f0-b898-4fe6-a963-61f50a675425)

### Fire-resistant duct installation

**Statutum** · `ГОСТ Р 70094-2022` — Инженерные сети зданий и сооружений внутренние. Устройство огнестойких воздуховодов. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For design and installation of fire-resistant sheet steel ducts, check joints, supports and penetrations against the proven system. Establish a separate basis for other materials.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/a42b2b37-99d5-46ab-ad36-3021bd527b88)

### Automatic smoke curtains

**Statutum** · `ГОСТ 34946-2023` — Противодымные экраны. Общие технические требования. Методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an automatic vertical smoke curtain, check fire resistance and smoke leakage tests. Align its deployed position with the smoke zone boundaries. Check other designs separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/4861d3cd-d7bd-4344-9f17-227ef2f638ee) · МГС

### Smoke leakage through doors and gates

**Statutum** · `ГОСТ Р 53303-2009` — Конструкции строительные. Противопожарные двери и ворота. Метод испытаний на дымогазопроницаемость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For doors and gates, match the tested assembly and pressure difference (Pa) to the leakage calculation for pressurization. Account separately for open doorways and [evacuation requirements](fire.md#escape-routes-and-exits).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/2a84e873-85b2-4b1b-bbfe-c50bc1db59ea) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/c87ae9db-4b93-4f64-a647-60b8ab180851)

### Fire resistance of polymer pipe penetrations

**Statutum** · `ГОСТ Р 53306-2009` — Узлы пересечения ограждающих строительных конструкций трубопроводами из полимерных материалов. Метод испытаний на огнестойкость · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a polymer pipe penetration through a building element, verify the complete tested configuration. Do not extend that report to a metal duct.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/f8a34506-5ca7-499d-b39f-56117ff14a51)

### Building material combustibility

**Statutum** · `ГОСТ 30244-94` — Материалы строительные. Методы испытаний на горючесть · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check the test method and combustibility group of insulation and finish materials. Review exclusions for varnishes, paints and certain loose materials. For historical decisions verify the orders reinstating applicability in Russia because the record metadata and text give different dates.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/0f7d90a1-0933-47e4-a058-5efc1325efa4) · МНТКС · [Extension](https://protect.gost.ru/gost/changesdetails/11c08724-ee9b-44ca-83fb-dd0e96fa67e7) · [Withdrawal](https://protect.gost.ru/gost/changesdetails/d308346c-54b6-4fdd-98bf-58c5170de59e) · [Reinstatement](https://protect.gost.ru/gost/changesdetails/dd5b7b9a-0565-43ac-adb9-73ced757f09d)

### Room ventilation for explosion protection

**Statutum** · `ГОСТ 31610.13-2019` — Взрывоопасные среды. Часть 13. Защита оборудования помещениями под избыточным давлением «p» и помещениями с искусственной вентиляцией «v» · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For explosion protection by room pressurization or artificial ventilation, verify zone classification and the response to loss of protection under [ТР ТС 012/2011](#equipment-for-explosive-atmospheres). Assess [escape route pressurization](fire.md#hvac-fire-safety-and-smoke-control) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/361c5858-7b77-4323-ba3f-526b9c9e7326) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/97568324-2c53-4c84-9452-a3879e6da2aa)

### Safety signs and markings

**Statutum** · `ГОСТ 12.4.026-2015` — Система стандартов безопасности труда. Цвета сигнальные, знаки безопасности и разметка сигнальная. Назначение и правила применения. Общие технические требования и характеристики. Методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the hazard event and warning required before selecting safety signs, colours and markings. A schematic symbol alone cannot serve as a hazard marking.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/48ce1502-aaad-40f9-a4c3-97f418febc92) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/08182777-88b3-46f6-83f8-00a68a621c4c) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/3b28f482-8066-42f5-9956-86d56ddea31e) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/4256b8a0-4691-4698-868f-3f2637570a52) · [Correction (3)](https://protect.gost.ru/gost/changesdetails/db93bc35-9166-419b-ac19-f4c016534a60) · [Correction (4)](https://protect.gost.ru/gost/changesdetails/d829de50-e8bb-41ad-ae87-e13e5e0dcdfe) · [Amendment correction](https://protect.gost.ru/gost/changesdetails/b2877079-1648-4319-b38d-f634b249dac3)

## Heating, heat sources and hydronic networks

[31311-2022](#radiator-and-convector-selection) · [Р 53583-2009](#heat-emitter-output-tests) · [Р 58065-2022](#radiator-and-convector-certification) · [30815-2019](#thermostatic-radiator-valves) · [10944-2019](#manual-radiator-valves) · [Р 70408-2022](#manifolds-and-apartment-stations) · [Р 70828-2023](#hydronic-radiant-ceiling-panels) · [20548-93](#hot-water-boilers-up-to-100-kw) · [30735-2001](#hot-water-boilers-from-100-kw-to-4-mw) · [EN 303-3-2013](#gas-boilers-with-forced-draught-burners) · [EN 303-5-2013](#solid-fuel-boilers-up-to-500-kw) · [33014-2014](#domestic-solid-fuel-appliances) · [34315-2017](#flueless-gas-heaters) · [Р 70338-2022](#hydronic-balancing-valves) · [6134-2007](#rotodynamic-pump-tests) · [ISO 9906-2015](#pump-acceptance-test-accuracy) · [Р 51571-2000](#metal-bellows-expansion-joints-and-seals) · [33341-2015](#antifreeze-and-heat-transfer-fluids) · [30732-2020](#steel-pipes-with-polyurethane-insulation) · [32415-2013](#thermoplastic-pressure-pipes-and-fittings) · [3262-75](#steel-water-and-gas-pipes) · [10704-91](#longitudinally-welded-steel-pipe-sizes) · [33259-2015](#pipe-flanges-and-seals)

### Radiator and convector selection

**Statutum** · `ГОСТ 31311-2022` — Приборы отопительные. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a hydronic radiator or convector, identify the variant and design conditions. Adjust rated output (W) for room and water temperatures, connection layout and flow. Verify the deferred effective date and the [test report](#heat-emitter-output-tests).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/12059674-975a-4898-8a0f-04357535a682) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/f6842791-75a2-4f68-be71-cb108654f86c) · [Deferral (1)](https://protect.gost.ru/gost/changesdetails/db64c38f-871f-4eb8-b81e-64bb4d30a31d) · [Deferral (2)](https://protect.gost.ru/gost/changesdetails/c184432d-8535-457e-8baf-a2f77ac6b3c7)

### Heat emitter output tests

**Statutum** · `ГОСТ Р 53583-2009` — Приборы отопительные. Методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Obtain emitter heat output (W) at the relevant water flow rate and direction. Assess mechanical strength independently from thermal performance.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/902ec3da-cdca-4095-85bc-c9b1da92f18a)

### Radiator and convector certification

**Statutum** · `ГОСТ Р 58065-2022` — Оценка соответствия. Правила сертификации радиаторов отопления и отопительных конвекторов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For radiator or convector certification, match the output range (W) to the certification scheme. Establish any mandatory assessment from the applicable Russian product list separately from the test method.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/004915af-1d44-4aa5-a422-c99b516db000) · [Amendment](https://protect.gost.ru/gost/changesdetails/e4021e25-3231-4e4f-b4a8-8b43b3811938)

### Thermostatic radiator valves

**Statutum** · `ГОСТ 30815-2019` — Терморегуляторы автоматические отопительных приборов систем водяного отопления зданий. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a self-acting valve on a hydronic emitter, check temperature control and available differential pressure (kPa). Select a separate basis for motorized valves.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5bdcec4a-17e4-4e5a-89df-cbf03a5120a6) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/a4bc37a5-45b1-42a8-a94b-95545442a15c)

### Manual radiator valves

**Statutum** · `ГОСТ 10944-2019` — Краны регулирующие и запорные ручные для систем водяного отопления зданий. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a manual radiator valve, identify the throttling or shut-off function. Its presence alone cannot demonstrate automatic control.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/98ef742b-56e2-4b44-b8c2-cc12d50f0982) · МГС

### Manifolds and apartment stations

**Statutum** · `ГОСТ Р 70408-2022` — Коллекторы и станции присоединения и регулирования для этажных и квартирных систем водяного отопления, холодного и горячего водоснабжения. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Define the assembly boundary at each manifold, floor or apartment station. Coordinate branch connections with [СП 334](systems.md#dwelling-substations). Check a heat substation separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/0eec41fa-cd4c-4945-864b-b24fb87c7a55)

### Hydronic radiant ceiling panels

**Statutum** · `ГОСТ Р 70828-2023` — Панели потолочные подвесные излучающие для систем водяного отопления. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a hydronic radiant ceiling panel, check operating conditions, mounting and service access. Select separate requirements for electric panels or cooling operation.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/1ab0370c-71ff-4b41-8b2e-92bd544072b8)

### Hot water boilers up to 100 kW

**Statutum** · `ГОСТ 20548-93` — Котлы отопительные водогрейные теплопроизводительностью до 100 кВт. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a hot water boiler up to 100 kW in an individual house or community service building, check pressure (MPa) and temperature (°C). At the range boundary compare [ГОСТ 30735-2001](#hot-water-boilers-from-100-kw-to-4-mw) and the applicable installation code.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/bc056f03-75e2-4f89-b4d8-57dec7fabd09) · МГС

### Hot water boilers from 100 kW to 4 MW

**Statutum** · `ГОСТ 30735-2001` — Котлы отопительные водогрейные теплопроизводительностью от 0,1 до 4,0 МВт. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a hot water boiler in the 0.1–4 MW range, check pressure (MPa) and temperature (°C). The scope summary excludes condensing, electric and special boilers. For gas-fired products also check [ТР ТС 016/2011](#gas-appliance-safety). If only page images are available, verify the scope and exclusions on the original page.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/d3e08f6c-0e94-4844-976c-cf2eb4db7821) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/7e1203b9-9ff7-414f-afa3-67e58ee9e1d6)

### Gas boilers with forced-draught burners

**Statutum** · `ГОСТ EN 303-3-2013` — Котлы отопительные. Часть 3. Котлы газовые для центрального отопления. Котел в сборе с горелкой с принудительной подачей воздуха для горения · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a central heating gas boiler supplied with a forced-draught burner, verify compatibility of the boiler and burner as an assembly. Reassess scope if the combustion air supply method differs.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/2f568652-be77-4853-85f9-e20eb47d7123) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/b0b11ecd-4d9c-4e5e-961c-280a3df8eacd)

### Solid fuel boilers up to 500 kW

**Statutum** · `ГОСТ EN 303-5-2013` — Котлы отопительные. Часть 5. Котлы отопительные для твердого топлива с ручной и автоматической загрузкой топочной камеры номинальной теплопроизводительностью до 500 кВт. Термины и определения, требования, испытания и маркировка · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a solid fuel boiler, check rated output against the 500 kW scope, fuel and manual or automatic loading. Determine plant room ventilation and [flue requirements](systems.md#boiler-air-and-flue-paths) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/8a1977f2-047f-4eb0-80a8-23ced02eb9b6) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/c809e6ef-7355-4705-a4b8-475922afc3f8) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/39b4ad4b-c842-4766-bb15-e372aad4d9dd)

### Domestic solid fuel appliances

**Statutum** · `ГОСТ 33014-2014` — Котлы отопительные, работающие на твердом топливе. Требования и методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a manually fed domestic solid fuel appliance, establish its primary purpose and how it serves cooking and space heating. An industrial boiler house needs a separate [design basis](systems.md#boiler-plants).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/666579da-a035-404f-b233-80ee4066940c) · МГС

### Flueless gas heaters

**Statutum** · `ГОСТ 34315-2017` — Обогреватели независимые газовые без дымохода с номинальной тепловой мощностью не более 6 кВт · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an independent flueless gas heater, check appliance type and rated output against the 6 kW scope. The product standard alone cannot authorize use without flue gas removal in a particular room. Check [gas](systems.md#gas-distribution) and [sanitary restrictions](basis.md#sector-rules).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/6e395295-62bf-4c86-8115-23a841210de4) · МГС

### Hydronic balancing valves

**Statutum** · `ГОСТ Р 70338-2022` — Клапаны балансировочные для систем отопления, внутренних систем тепло-, холодоснабжения и горячего водоснабжения. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For manual balancing valves and automatic differential pressure controllers, match measurement and setting ranges to the network pressure differences (kPa). Specify general shut-off valves separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/0ca396a8-b4aa-4182-a926-0701354b1a3c)

### Rotodynamic pump tests

**Statutum** · `ГОСТ 6134-2007` — Насосы динамические. Методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a rotodynamic pump, agree the test fluid, program and quantities to measure. Verify flow (m³/h) and head (m) at the actual duty point in the installed network separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/3e24f6b9-3de9-4382-95a5-9e73c10695a5) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/6b3f1e1d-2f95-4af9-8845-160e4d6ac2b2)

### Pump acceptance test accuracy

**Statutum** · `ГОСТ ISO 9906-2015` — Насосы динамические. Гидравлические испытания. Классы точности 1, 2 и 3 · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For pump acceptance agree the hydraulic test accuracy class and guaranteed quantities. Compare with [ГОСТ 6134-2007](#rotodynamic-pump-tests) and the supply terms. The accuracy class gives no design head allowance.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/4b61fd05-ec4b-45e5-b188-948496be7ece) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/c9ebf43d-b4e3-415d-964f-5f8c63aec868)

### Metal bellows expansion joints and seals

**Statutum** · `ГОСТ Р 51571-2000` — Компенсаторы и уплотнения сильфонные металлические. Общие технические требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check the design and permitted stroke (mm) of metal bellows expansion joints and seals. Verify pipe movements, reaction forces (N) and supports separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/8ce60d8a-f5ca-4ba0-b587-9172f8126237) · Госстандарт России · [Correction](https://protect.gost.ru/gost/changesdetails/3fb58eee-fd06-4c5a-a305-165e55e1a545)

### Antifreeze and heat transfer fluids

**Statutum** · `ГОСТ 33341-2015` — Составы низкозамерзающие всесезонные и жидкости охлаждающие для теплообменных систем. Технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select a low-freezing-point secondary fluid for heat exchangers. Check material compatibility and fluid properties at operating temperature. Distinguish this fluid from the refrigerant in a vapour compression circuit.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/d70904ce-f227-4df0-a836-c92cf406b935) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/e27a9655-e74c-401e-b6bf-7e5d9cf72492) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/73f334ca-3ae7-4d2e-90e2-f0a7844c8f10)

### Steel pipes with polyurethane insulation

**Statutum** · `ГОСТ 30732-2020` — Трубы и фасонные изделия стальные с тепловой изоляцией из пенополиуретана с защитной оболочкой. Технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For polyurethane-foam-insulated steel pipes and fittings, check the casing, laying conditions and joints against [СП 315](systems.md#directly-buried-networks). Factory insulation alone does not bring other constructions into scope.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/9a28c256-907f-475c-b848-12f49ca733b8) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/99505826-1f8a-4e1b-9fc0-4a57fca83570) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/7a88e041-c38b-417c-87f9-ceb1d5d9f063)

### Thermoplastic pressure pipes and fittings

**Statutum** · `ГОСТ 32415-2013` — Трубы напорные из термопластов и соединительные детали к ним для систем водоснабжения и отопления. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For thermoplastic pressure pipes and fittings, check service class at the applicable pressure (MPa) and temperature (°C). Compare with [СП 344](systems.md#cross-linked-polyethylene-pipework). Use the dimensions for thermoplastics independently of steel pipe series.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/0f8a41ff-f581-4ddf-b518-35f99e1a16d2) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/cafee395-2a3c-46d0-88e8-073f0a2e3175) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/b97a7ff9-b6d8-4e4c-978f-d56bf7ffc5aa)

### Steel water and gas pipes

**Statutum** · `ГОСТ 3262-75` — Трубы стальные водогазопроводные. Технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For welded steel water and gas pipes, specify dimensions (mm) and thread details. Establish suitability for the gas, temperature and jointing method under the system rules.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/3fa0ac17-caed-4ffc-b4c0-eb8ac93409eb) · Госстандарт СССР · [Amendment 3](https://protect.gost.ru/gost/changesdetails/f4dbae5f-1005-468c-a7b5-09294947ae3b) · [Amendment 6](https://protect.gost.ru/gost/changesdetails/d2400890-7e9b-46cb-9e99-c955b139ce60) · [Amendment 4](https://protect.gost.ru/gost/changesdetails/cce8f387-5c59-4c11-8cfe-60b3b4998dbf) · [Amendment 5](https://protect.gost.ru/gost/changesdetails/26dc1280-c561-4fac-99d0-95c9f49f3086) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/b110affd-0b4a-4f70-87b3-b0ed3c4305c8) · [Amendment 2](https://protect.gost.ru/gost/changesdetails/043b45fa-3f6a-465c-9ba2-d4c9f358dc8f)

### Longitudinally welded steel pipe sizes

**Statutum** · `ГОСТ 10704-91` — Трубы стальные электросварные прямошовные. Сортамент · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select diameter and wall thickness (mm) for longitudinally welded steel pipe. Check manufacturing specifications, strength and compatibility with the fluid separately from the size range.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/9d92e82e-d057-436a-abd4-5a56a7e07e96) · Комитет стандартизации и метрологии СССР · [Amendment 1](https://protect.gost.ru/gost/changesdetails/02cd65e5-55c6-4262-b8f3-fec3526b08b3) · [Amendment 2](https://protect.gost.ru/gost/changesdetails/ff4c8643-2d19-4cd2-ba54-77c97e95d6bb) · [Amendment 3](https://protect.gost.ru/gost/changesdetails/dbc32818-d311-4b1d-8fcf-e3bd6850d675) · [Amendment correction](https://protect.gost.ru/gost/changesdetails/aaed4511-de6a-4df3-bd72-f34381b3fae6)

### Pipe flanges and seals

**Statutum** · `ГОСТ 33259-2015` — Фланцы арматуры, соединительных частей и трубопроводов на номинальное давление до PN 250. Конструкция, размеры и общие технические требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a flange pair up to PN 250, match the types, connections and sealing arrangements. Verify allowable working pressure (MPa) at the specified temperature (°C).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/66ebf93e-1d81-4202-b092-e10a05ad5c1d) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/62084596-ebf1-4756-82dd-a76b1c8edec3) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/4b616853-61fe-4443-9c20-da9d85f438b6) · [Correction (3)](https://protect.gost.ru/gost/changesdetails/d0136693-a929-4a21-8ffa-e9ecb08558de) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/bf7b5127-7235-4917-b85e-f6068cec7b5f) · [Amendment correction](https://protect.gost.ru/gost/changesdetails/6ff45318-b148-4df0-942a-ec93f4666042) · [Correction (4)](https://protect.gost.ru/gost/changesdetails/f93bb539-2bd9-44f4-b34a-e700d234717f)

## Refrigeration, air conditioning and heat pumps

[ISO 817-2014](#refrigerant-identification) · [12.2.233-2012](#refrigeration-safety-above-3-kw) · [34891.1-2022](#refrigeration-safety-and-access-classes) · [34891.2-2022](#refrigerant-circuit-design-and-tests) · [34891.3-2022](#refrigeration-siting-and-personnel-safety) · [34891.4-2022](#refrigeration-operation-and-recovery) · [33662.1-2015](#classification-for-refrigerant-charge-limits) · [33662.2-2015](#refrigeration-equipment-design-and-manufacture) · [33662.3-2017](#refrigeration-plant-location) · [33662.4-2015](#refrigeration-maintenance-and-repair) · [EN 13136-2017](#refrigerant-pressure-relief-sizing) · [ISO 14903-2016](#refrigerant-component-and-joint-leak-tests) · [Р 72739-2026](#refrigeration-personnel-qualifications) · [Р 58541.2-2019](#chiller-and-heat-pump-test-conditions) · [Р 58541.3-2019](#capacity-and-power-input-tests) · [Р 58541.4-2019](#heating-and-cooling-equipment-operation) · [Р 70829-2023](#part-load-and-seasonal-performance) · [32969-2014](#ducted-air-conditioners-and-heat-pumps) · [32970-2014](#ductless-air-conditioners-and-heat-pumps) · [34346.1-2017](#water-to-air-and-brine-to-air-heat-pumps) · [34346.2-2017](#water-to-water-and-brine-to-water-heat-pumps)

### Refrigerant identification

**Statutum** · `ГОСТ ISO 817-2014` — Хладагенты. Система обозначений · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the refrigerant by designation and composition. Establish allowable charge (kg), toxicity and fire restrictions separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/e0c96366-8cca-4e19-9f02-8e7073f9c238) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/f5660e05-34ed-4069-9a55-d6022d49a6d1) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/61a3b7a7-166f-4987-842c-18cc4ab7111d)

### Refrigeration safety above 3 kW

**Statutum** · `ГОСТ 12.2.233-2012` — Система стандартов безопасности труда. Системы холодильные холодопроизводительностью свыше 3,0 кВт. Требования безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check whether cooling capacity exceeds 3 kW at the specified standard conditions. At or below that threshold, still check the scope of the [ГОСТ 33662](#classification-for-refrigerant-charge-limits) and [ГОСТ 34891](#refrigeration-safety-and-access-classes) series.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/e8754d75-8b49-49f7-a2b1-8a8f8ac69a5b) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/b25a60f6-9fe3-4425-9e31-215cde078e87)

### Refrigeration safety and access classes

**Statutum** · `ГОСТ 34891.1-2022` — Системы холодильные и тепловые насосы. Требования безопасности и охраны окружающей среды. Часть 1. Основные требования, определения, классификация и критерии выбора · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For the series cited by [СП 60](systems.md#building-hvac-and-internal-supply), start with system use, refrigerant, location and human access. Follow the relevant parts for [design](#refrigerant-circuit-design-and-tests), [installation site](#refrigeration-siting-and-personnel-safety) and [operation](#refrigeration-operation-and-recovery).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/82e02a0d-5d74-4a6a-87f6-bed30ccd2b07) · МГС

### Refrigerant circuit design and tests

**Statutum** · `ГОСТ 34891.2-2022` — Системы холодильные и тепловые насосы. Требования безопасности и охраны окружающей среды. Часть 2. Проектирование, конструкция, испытания, маркировка и документация · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check refrigerant circuit design, construction, tests, marking and documentation. For pressure equipment compare with [ТР ТС 032/2013](#pressure-equipment-safety). Assess siting under [ГОСТ 34891.3-2022](#refrigeration-siting-and-personnel-safety).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5162d443-082f-40d5-92ad-85c264668efc) · МГС

### Refrigeration siting and personnel safety

**Statutum** · `ГОСТ 34891.3-2022` — Системы холодильные и тепловые насосы. Требования безопасности и охраны окружающей среды. Часть 3. Размещение оборудования и защита персонала · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check personnel protection and required services at the installation site. Match the connected charge (kg), room volume (m³) and access conditions to the applicable safeguards. The machine data sheet alone cannot establish room suitability.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/334509b2-0b6b-4b94-9384-762882808a84) · МГС

### Refrigeration operation and recovery

**Statutum** · `ГОСТ 34891.4-2022` — Системы холодильные и тепловые насосы. Требования безопасности и охраны окружающей среды. Часть 4. Эксплуатация, техническое обслуживание, ремонт и восстановление · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Define operation, maintenance, repair and recovery tasks. Verify refrigerant-specific service provisions and [personnel qualifications](#refrigeration-personnel-qualifications). Retain the original [siting assessment](#refrigeration-siting-and-personnel-safety) as a separate check.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/12288436-e032-4e5e-b38b-b2602505fc8b) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/b2d4b82f-93f2-492b-b93b-3be840ca50e0)

### Classification for refrigerant charge limits

**Statutum** · `ГОСТ 33662.1-2015` — Холодильные системы и тепловые насосы. Требования безопасности и охраны окружающей среды. Часть 1. Определения, классификация и критерии выбора · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Where ГОСТ 33662 is cited, compare system scope and classification with [ГОСТ 34891.1-2022](#refrigeration-safety-and-access-classes). Both series may appear active. Establish the applicable method and use it consistently to derive the charge limit (kg).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/2f3e058f-6e02-4474-bdf2-7b90a65ad0db) · МГС

### Refrigeration equipment design and manufacture

**Statutum** · `ГОСТ 33662.2-2015` — Холодильные системы и тепловые насосы. Требования безопасности и охраны окружающей среды. Часть 2. Проектирование, конструкция, изготовление, испытания, маркировка и документация · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For design and testing under ГОСТ 33662, tie the construction requirements to the [system class](#classification-for-refrigerant-charge-limits). Resolve applicability of the alternative [ГОСТ 34891 series](#refrigeration-safety-and-access-classes) first.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5f9856b4-d934-468a-bb94-e786041de61f) · МГС

### Refrigeration plant location

**Statutum** · `ГОСТ 33662.3-2017` — Холодильные системы и тепловые насосы. Требования безопасности и охраны окружающей среды. Часть 3. Место установки · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Use the siting provisions for the selected ГОСТ 33662 series. Check building use and machine room ventilation independently.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/7bb775fb-b062-4586-b19f-8ddc6091d262) · МГС

### Refrigeration maintenance and repair

**Statutum** · `ГОСТ 33662.4-2015` — Холодильные системы и тепловые насосы. Требования безопасности и охраны окружающей среды. Часть 4. Эксплуатация, техническое обслуживание, ремонт и восстановление · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For service and repair under ГОСТ 33662, relate restrictions to the refrigerant and original construction. Repeat the assessment if the installation changes.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/8d0b991f-854e-428c-8c81-a8e864a2058e) · МГС

### Refrigerant pressure relief sizing

**Statutum** · `ГОСТ EN 13136-2017` — Системы холодильные и тепловые насосы. Устройства предохранительные для оборудования, работающего под избыточным давлением, и трубопроводы к ним. Методы расчета · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select the relief case and pressure boundary before calculating required discharge capacity for the refrigerant circuit's protective devices and associated piping. Retain the method's flow units. Check scope separately for general hydronic systems.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/3c144da6-3678-48a8-942b-c8bd18f3bd7d) · МГС

### Refrigerant component and joint leak tests

**Statutum** · `ГОСТ ISO 14903-2016` — Системы холодильные и тепловые насосы. Оценка герметичности компонентов и соединений · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check leak tightness of components and joints, including detachable joints. Verify the installed circuit independently of component test reports.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/bfdb20bf-186b-4437-ba36-d9d0a58ae549) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/23226956-8afd-4fac-b336-1ad52484e59f) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/981b2467-4bac-4ae5-8f1d-52c5dfff54c8)

### Refrigeration personnel qualifications

**Statutum** · `ГОСТ Р 72739-2026` — Системы холодильные и тепловые насосы. Требования к квалификации персонала · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Identify the work on the refrigerant circuit and the required personnel qualifications. Check applicable permits and [industrial safety requirements](basis.md#industrial-hazards) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/95a437d6-e234-49f5-8c07-a9e750913bdd)

### Chiller and heat pump test conditions

**Statutum** · `ГОСТ Р 58541.2-2019` — Кондиционеры, агрегатированные охладители жидкости и тепловые насосы для обогрева и охлаждения помещений, технологические чиллеры с компрессорами с электроприводом. Часть 2. Условия испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For equipment with electrically driven compressors, match the air, water or brine and test temperatures (°C) to the duty. Obtain performance data at the new conditions if they differ from the rated point.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/d5218777-d228-416e-b8ba-8e800d2771f5)

### Capacity and power input tests

**Statutum** · `ГОСТ Р 58541.3-2019` — Кондиционеры, агрегатированные охладители жидкости и тепловые насосы для обогрева и охлаждения помещений, технологические чиллеры с компрессорами с электроприводом. Часть 3. Методы испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Verify how capacity (kW) and power input (kW) were measured. Apply [part 2 test conditions](#chiller-and-heat-pump-test-conditions) and compare like boundaries for auxiliary equipment.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/d0f6cb32-b9dd-4ce0-86ae-42151c08f8ac)

### Heating and cooling equipment operation

**Statutum** · `ГОСТ Р 58541.4-2019` — Кондиционеры, агрегатированные охладители жидкости и тепловые насосы для обогрева и охлаждения помещений, технологические чиллеры с компрессорами с электроприводом. Часть 4. Требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check operating requirements for electrically driven space heating or cooling equipment. For process duty confirm that the product scope covers the intended use.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/9fb92388-9356-4558-88a6-57ea7ff575ad)

### Part-load and seasonal performance

**Statutum** · `ГОСТ Р 70829-2023` — Кондиционеры, агрегатированные охладители жидкости и тепловые насосы с компрессорами с электрическим приводом для отопления/охлаждения помещений, коммерческого и технологического охлаждения. Испытания и оценка в условиях частичной нагрузки и расчет сезонной производительности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Align temperature conditions and equipment boundaries for part-load tests and seasonal performance calculations. Calculating building energy use (kWh) also requires the actual operating schedule.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/bfa7afd7-4ba0-4215-bd9d-03cac6a73d84)

### Ducted air conditioners and heat pumps

**Statutum** · `ГОСТ 32969-2014` — Кондиционеры и воздухо-воздушные тепловые насосы с воздуховодами. Испытания и оценка рабочих характеристик · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For ducted air conditioners and air-to-air heat pumps, match duct resistance (Pa) and airflow (m³/h) to the test conditions. For ductless units see [ГОСТ 32970-2014](#ductless-air-conditioners-and-heat-pumps).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/0bd4775d-b7bc-4b2d-8c4f-612fdc3a3996) · МГС

### Ductless air conditioners and heat pumps

**Statutum** · `ГОСТ 32970-2014` — Кондиционеры и тепловые насосы без воздуховодов. Испытания и оценка рабочих характеристик · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For ductless air conditioners and heat pumps, check the tested combination of units. Do not assign the available external pressure of a ducted unit.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/3a0bea0e-7c71-467c-b90f-f0851cad3199) · МГС

### Water-to-air and brine-to-air heat pumps

**Statutum** · `ГОСТ 34346.1-2017` — Тепловые насосы с водой в качестве источника тепла. Испытания и оценка рабочих характеристик. Часть 1. Тепловые насосы «вода-воздух» и «рассол-воздух» · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For factory-built water-to-air or brine-to-air heat pumps, check the source, temperatures (°C) and flow rates on both sides. For a water load see [ГОСТ 34346.2-2017](#water-to-water-and-brine-to-water-heat-pumps).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/fe8f58a3-61cb-4039-aad4-0bff6b6e9cc3) · МГС

### Water-to-water and brine-to-water heat pumps

**Statutum** · `ГОСТ 34346.2-2017` — Тепловые насосы с водой в качестве источника тепла. Испытания и оценка рабочих характеристик. Часть 2. Тепловые насосы «вода–вода» и «рассол–вода» · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For water-to-water or brine-to-water heat pumps, obtain performance at the required temperatures (°C) and flow rates on both sides. Exclude data for air units. Coordinate the system layout with [СП 525](systems.md#heat-pump-systems).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/c2818b61-7bcb-4c42-9a30-8e54527610a4) · МГС

## Installation, testing, commissioning and maintenance

[12.3.018-79](#ventilation-airflow-and-pressure-tests) · [34060-2017](#ventilation-commissioning-2017) · [34060-2026](#ventilation-commissioning-2026) · [Р 70824-2023](#apartment-ventilation-installation) · [Р 70735-2023](#server-room-ventilation-and-cooling) · [Р 59203-2021](#road-tunnel-ventilation-design) · [Р 70703-2023](#road-tunnel-ventilation-maintenance) · [34059-2017](#heating-and-water-supply-installation) · [Р 59501-2021](#heating-system-commissioning) · [Р 59135-2020](#water-supply-commissioning) · [Р 59509-2021](#insulation-of-internal-services) · [Р 70100-2022](#warehouse-air-heating) · [Р 70187-2022](#electric-floor-heating-in-housing) · [Р 72023-2025](#fixed-electric-heating-in-housing) · [34058-2021](#domestic-air-conditioning-installation-and-service) · [Р 59510-2021](#heat-pump-system-commissioning) · [Р 70093-2022](#variable-refrigerant-flow-commissioning) · [Р 70095-2022](#cooling-system-commissioning) · [Р 71541-2024](#central-cooling-plant-commissioning) · [Р 70736-2023](#fan-coil-commissioning) · [Р 71613-2024](#commissioning-precision-air-conditioners)

### Ventilation airflow and pressure tests

**Statutum** · `ГОСТ 12.3.018-79` — Система стандартов безопасности труда. Системы вентиляционные. Методы аэродинамических испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For ventilation system aerodynamic tests, specify measurement sections, traverse points, airflow (m³/h) and pressure (Pa). Align the actual operating state with the applicable edition of [ГОСТ 34060](#ventilation-commissioning-2017). Fire performance needs separate testing.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/6732499d-e917-4376-ba45-2fb09b31f2cf) · Госстандарт СССР

### Ventilation commissioning 2017

**Statutum** · `ГОСТ 34060-2017` — Инженерные сети зданий и сооружений внутренние. Испытание и наладка систем вентиляции и кондиционирования воздуха. Правила проведения и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check the test and commissioning scope for ventilation, air conditioning, air heating and listed special systems. Review exclusions for civil defence facilities and rooms handling radioactive or explosive substances. For smoke control also check [ГОСТ Р 53300-2009](#smoke-control-acceptance-and-periodic-tests). Verify the transition to [ГОСТ 34060-2026](#ventilation-commissioning-2026).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/8629d8cd-4237-4ac6-a30c-d3ebda9445f2) · МГС

### Ventilation commissioning 2026

**Statutum** · `ГОСТ 34060-2026` — Системы инженерно-технического обеспечения зданий и сооружений. Испытание и наладка систем вентиляции и кондиционирования воздуха. Правила проведения и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For the successor to [ГОСТ 34060-2017](#ventilation-commissioning-2017), verify the effective date separately from the designation year. At the transition, compare required tests, report formats, work types and exclusions for civil defence facilities and special rooms. If the text is unavailable, obtain the original before changing the test program. The register entry alone cannot confirm the new procedure.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/f96c0e70-423c-4742-b98c-1bd70ca7b0f0) · МГС

### Apartment ventilation installation

**Statutum** · `ГОСТ Р 70824-2023` — Инженерные сети зданий и сооружений внутренние. Устройство систем вентиляции многоквартирных жилых зданий. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For apartment ventilation in a multi-unit residential building, check design air exchange and installation inspections. For public spaces within the building check separate systems and [ГОСТ Р 59972-2021](#mechanical-ventilation-in-public-buildings).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/d329d101-0bd3-48ea-ba67-86bf3de56a8f)

### Server room ventilation and cooling

**Statutum** · `ГОСТ Р 70735-2023` — Инженерные сети зданий и сооружений внутренние. Устройство систем вентиляции и кондиционирования серверных помещений. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Verify server room ventilation and air conditioning installation against the design and inspection conditions. Liquid cooling and free cooling fall outside this scope. Assess individual unit commissioning and redundancy separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/fe3caaad-4348-4af7-abc6-0118a2a52dd9)

### Road tunnel ventilation design

**Statutum** · `ГОСТ Р 59203-2021` — Дороги автомобильные общего пользования. Тоннели. Требования к проектированию системы вентиляции · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For ventilation design in a tunnel on a public road, check road type and tunnel operating mode against [СП 298](systems.md#road-tunnels). For upkeep see [ГОСТ Р 70703-2023](#road-tunnel-ventilation-maintenance).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/b939adeb-103d-45e3-9941-6ecd2a1175bc)

### Road tunnel ventilation maintenance

**Statutum** · `ГОСТ Р 70703-2023` — Дороги автомобильные общего пользования. Тоннели. Технические правила содержания системы вентиляции · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For maintenance of road tunnel ventilation, align the modes under test with the adopted design. A new system requires its own design calculation.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/c4f6d490-847b-472c-a024-dbcaede6878f)

### Heating and water supply installation

**Statutum** · `ГОСТ 34059-2017` — Инженерные сети зданий и сооружений внутренние. Устройство систем отопления, горячего и холодного водоснабжения. Общие технические требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select installation, testing and start-up requirements for heating and hot and cold water services in residential and public buildings. For external heat networks see [СП 74](systems.md#heat-network-construction).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/ebe89b09-562a-41cf-921f-4e8abde47edb) · МГС

### Heating system commissioning

**Statutum** · `ГОСТ Р 59501-2021` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка систем отопления. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check heating system installation and initial commissioning at the agreed operating modes and network boundaries alongside [СП 73](systems.md#internal-services-installation). Assess operation and special heating types separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/6b2720d1-465e-4db3-ac26-5687871af62c)

### Water supply commissioning

**Statutum** · `ГОСТ Р 59135-2020` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка систем горячего и холодного водоснабжения. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

At the building heat substation's interface with domestic hot and cold water services, define water-side checks for installation and start-up. Keep refrigerant circuit checks separate.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/caf423c9-ce27-4958-a680-f72c3aac0eea)

### Insulation of internal services

**Statutum** · `ГОСТ Р 59509-2021` — Инженерные сети зданий и сооружений внутренние. Работы теплоизоляционные для внутренних трубопроводов зданий и сооружений. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For insulation work on internal services, identify the room category, pipe or duct and protective covering. Confirm scope for the actual service. Check [insulation thickness](systems.md#equipment-and-service-insulation) (mm) and fire provisions separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/6758b48b-3753-4372-9788-1e4d3175c7be)

### Warehouse air heating

**Statutum** · `ГОСТ Р 70100-2022` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка систем воздушного отопления складских зданий. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For warehouse air heating, check the heat delivery method, installation and commissioning. Warm air alone cannot establish applicability to another building type.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/ef4bec87-2fd9-4896-a615-1cae96e9ab34)

### Electric floor heating in housing

**Statutum** · `ГОСТ Р 70187-2022` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка систем электрического напольного отопления в жилых зданиях. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Inspect residential electric floor heating before the floor finish conceals the installation. Use a separate method for hydronic floor heating.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/37cf1bf5-b69b-4739-9e4d-fc598c9b92da)

### Fixed electric heating in housing

**Statutum** · `ГОСТ Р 72023-2025` — Инженерные сети зданий и сооружений внутренние. Стационарные системы электрического отопления в жилых зданиях. Монтажные и пусконаладочные работы. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For fixed electric heating in residential buildings, coordinate commissioning with the power supply. For floor heating also check [ГОСТ Р 70187-2022](#electric-floor-heating-in-housing).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/af030204-e38a-4af5-8cf8-3cdace0e3b6d)

### Domestic air conditioning installation and service

**Statutum** · `ГОСТ 34058-2021` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка, техническое обслуживание и ремонт испарительных и компрессорно-конденсаторных блоков бытовых систем кондиционирования. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For domestic air conditioning evaporator and condensing units, distinguish installation, start-up, maintenance and repair. Establish separate applicability for central cooling plants.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/a0e8befc-d9c7-4c0d-8f88-275c859f0fae) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/52e96544-c92a-4e7b-8051-b7c418760f58)

### Heat pump system commissioning

**Statutum** · `ГОСТ Р 59510-2021` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка теплонасосных систем теплохладоснабжения зданий. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For installation of electrically driven vapour compression heat pumps, match heating and cooling sources and loads to [СП 525](systems.md#heat-pump-systems). Check other drive types separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/91f046a3-5ec3-4a0e-b6cf-c38d94c6b7f9)

### Variable refrigerant flow commissioning

**Statutum** · `ГОСТ Р 70093-2022` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка систем кондиционирования с переменным расходом хладагента. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For variable refrigerant flow air conditioning, compare installed connections between units and start-up procedures with the design. Confirm maximum pipe lengths (m) and permissible configurations with the manufacturer.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/366441dd-b603-4157-b39d-d839c6f67e38)

### Cooling system commissioning

**Statutum** · `ГОСТ Р 70095-2022` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка систем холодоснабжения. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For cooling system installation and start-up, define the boundaries of each circuit and equipment package. For a central cooling plant check [ГОСТ Р 71541-2024](#central-cooling-plant-commissioning) and the applicable [safety rules](#refrigeration-safety-and-access-classes).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/141ae1e5-4a4f-458e-8aef-d889a46e9b4f)

### Central cooling plant commissioning

**Statutum** · `ГОСТ Р 71541-2024` — Инженерные сети зданий и сооружений внутренние. Холодильные центры. Монтажные и пусконаладочные работы. Правила, контроль выполнения, требования к результатам работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For central cooling plant installation and commissioning, confirm the tests for machines and their service connections. Check terminal [fan coil units](#fan-coil-commissioning) and their operating modes separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/76c34169-a7a7-4cdf-a9a4-19299611565f)

### Fan coil commissioning

**Statutum** · `ГОСТ Р 70736-2023` — Инженерные сети зданий и сооружений внутренние. Монтаж и пусковая наладка фэнкойлов. Правила и контроль выполнения работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

At fan coil start-up, check water flow (L/s), airflow (m³/h), controls and condensate drainage. Verify the balance of the full network independently of terminal acceptance.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/fccb83e1-46d8-4550-afac-66a63d1227c4)

### Commissioning precision air conditioners

**Statutum** · `ГОСТ Р 71613-2024` — Инженерные сети зданий и сооружений внутренние. Прецизионные кондиционеры. Монтажные и пусконаладочные работы. Правила, контроль выполнения, требования к результатам работ · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

When commissioning a precision air conditioner, compare the required operating modes to the served load (kW). For server rooms also check [ГОСТ Р 70735-2023](#server-room-ventilation-and-cooling).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/21ff889a-3a5b-4c71-aae5-f525d1ddad2e)

## Noise, vibration and measurement conditions

[12.1.003-2014](#workplace-noise-exposure) · [12.1.012-2004](#human-exposure-to-vibration) · [23337-2014](#community-and-indoor-noise-measurements) · [28100-2007](#duct-silencer-performance-tests) · [31352-2007](#in-duct-fan-sound-power) · [31353.1-2007](#laboratory-fan-noise-tests) · [31338-2022](#air-terminal-tests-in-reverberation-rooms) · [32112-2013](#air-terminal-tests-in-anechoic-chambers) · [Р 58536.1-2019](#sound-power-of-hvac-equipment) · [Р 58536.2-2022](#heat-pump-water-heater-noise) · [31350-2007](#industrial-fan-vibration-and-balance-limits) · [31351-2007](#fan-vibration-measurements) · [30434-96](#hvac-equipment-vibration-resistance)

### Workplace noise exposure

**Statutum** · `ГОСТ 12.1.003-2014` — Система стандартов безопасности труда. Шум. Общие требования безопасности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For workplace noise, assess worker exposure against the [sanitary limits](basis.md#exposure-and-indoor-criteria) for the specified duration and weighting. Assess [residential noise](#community-and-indoor-noise-measurements) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/e71ddd0f-6e3f-4bc1-adf2-bd8ad63471f1) · МГС

### Human exposure to vibration

**Statutum** · `ГОСТ 12.1.012-2004` — Система стандартов безопасности труда. Вибрационная безопасность. Общие требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For vibration exposure, identify the transmission path and operating mode. Select the quantity, axes, units and time basis for human exposure independently of machinery criteria.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/a3422d7b-8dd1-4b6f-a17a-749e4ed105ba) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/8a324255-8e55-4f98-a41c-f9b93a3b5b55) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/771e7c8c-43f2-499b-8b55-6494c3d5b577) · [Correction (3)](https://protect.gost.ru/gost/changesdetails/ea37e30e-d52b-43da-bb03-952d6899ecad)

### Community and indoor noise measurements

**Statutum** · `ГОСТ 23337-2014` — Шум. Методы измерения шума на территориях жилой застройки и в помещениях жилых и общественных зданий · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For outdoor residential areas and rooms in residential or public buildings, record background noise and source operating modes. Match measured sound levels (dB) to the required weighting and time period. Obtain [applicable limits](basis.md#exposure-and-indoor-criteria) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/8841f1bf-b77c-48aa-a5f9-bf7aa3c6eb3f) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/f02fa7e8-a9e7-4df2-909f-c6c78eebec86) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/cd1145e9-728b-4d32-8482-eb6171d295df) · [Amendment 1](https://protect.gost.ru/gost/changesdetails/38b65ecf-2077-4b3b-a9d1-f69a6918f1fb)

### Duct silencer performance tests

**Statutum** · `ГОСТ 28100-2007` — Акустика. Измерения лабораторные для заглушающих устройств, устанавливаемых в воздуховодах, и воздухораспределительного оборудования. Вносимые потери, потоковый шум и падение полного давления · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a duct silencer, compare laboratory insertion loss by frequency band (dB), flow-generated noise and total pressure drop (Pa) at the same airflow. Calculate the resulting noise reduction at the receiver separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/238bc147-2a1b-458e-8484-bada7f7b47bf) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/aecee251-4c05-4be7-8b0b-3073ee03e501)

### In-duct fan sound power

**Statutum** · `ГОСТ 31352-2007` — Шум машин. Определение уровней звуковой мощности, излучаемой в воздуховод вентиляторами и другими устройствами перемещения воздуха, методом измерительного воздуховода · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Obtain separate in-duct sound power levels (dB) for inlet and discharge. Account for sound radiated through the casing along a separate transmission path.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/421144fa-9699-4868-8af7-556cbcb81f43) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/018ec719-4912-48e6-aaa6-dde7b5c4eda8) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/589a127a-0f26-48a9-a693-59b14dd77f6f)

### Laboratory fan noise tests

**Statutum** · `ГОСТ 31353.1-2007` — Шум машин. Вентиляторы промышленные. Определение уровней звуковой мощности в лабораторных условиях. Часть 1. Общая характеристика методов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select the laboratory sound power method for the industrial fan and its configuration. Identify the specific part of the series governing the report. Model the transmission path to estimate room sound pressure level (dB).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/9a951141-a9d4-4f8b-ac19-4a17c0cb8b5e) · МГС

### Air terminal tests in reverberation rooms

**Statutum** · `ГОСТ 31338-2022` — Акустика. Определение уровней звуковой мощности воздухораспределительного оборудования, демпферов и клапанов в реверберационном помещении · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For air terminals, dampers and valves tested in a reverberation room, check the control position used to determine sound power level (dB). Distinguish the [anechoic method](#air-terminal-tests-in-anechoic-chambers).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/02de002b-12fc-45b2-a564-bd9ea2a2a990) · МГС

### Air terminal tests in anechoic chambers

**Statutum** · `ГОСТ 32112-2013` — Акустика. Определение шумовых характеристик воздухораспределительного оборудования. Точные методы для заглушенных камер · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an air terminal tested in an anechoic chamber, match operating airflow (m³/h) and the measurement boundary before comparing results with [ГОСТ 31338-2022](#air-terminal-tests-in-reverberation-rooms).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/32d1ace9-0c73-44b4-9c60-5031da9ef3fe) · МГС

### Sound power of HVAC equipment

**Statutum** · `ГОСТ Р 58536.1-2019` — Кондиционеры, агрегатированные охладители жидкости, тепловые насосы, технологические чиллеры и осушители с компрессорами с электроприводом. Определение уровня звуковой мощности. Часть 1. Кондиционеры, агрегатированные охладители жидкости, тепловые насосы для обогрева и охлаждения помещений, осушители и технологические чиллеры · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For electrically driven HVAC equipment, identify the operating mode used to measure sound power level (dB) radiated to the surroundings. For heat pump water heaters see [ГОСТ Р 58536.2-2022](#heat-pump-water-heater-noise).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/b33ca9b0-9cad-4782-ab59-6b9d803212db)

### Heat pump water heater noise

**Statutum** · `ГОСТ Р 58536.2-2022` — Кондиционеры, агрегатированные охладители жидкости, тепловые насосы, технологические чиллеры и осушители с компрессорами с электроприводом. Определение уровня звуковой мощности. Часть 2. Водонагреватели с тепловыми насосами · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For domestic hot water heat pumps, match the unit layout to the acoustic test method. Verify scope separately for a chiller.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/f17dd161-8fe7-4bb6-8cf6-83692e37a7d1)

### Industrial fan vibration and balance limits

**Statutum** · `ГОСТ 31350-2007` — Вибрация. Вентиляторы промышленные. Требования к производимой вибрации и качеству балансировки · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select industrial fan vibration and balance criteria. Review exclusions for domestic room appliances. For measurement locations and methods see [ГОСТ 31351-2007](#fan-vibration-measurements). For image-only tables, verify the class, units and footnotes on the original page.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/dadb07fa-8c60-44f6-b687-a982debc7f55) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/6c4271b7-1525-4f3d-a40c-2c3d05a079ed)

### Fan vibration measurements

**Statutum** · `ГОСТ 31351-2007` — Вибрация. Вентиляторы промышленные. Измерения вибрации · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Match fan operating mode, measurement axes and supports to the vibration criteria in [ГОСТ 31350-2007](#industrial-fan-vibration-and-balance-limits). Check transmission to the floor slab separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/51be4a4c-1cb0-42e8-810a-610773835fa8) · МГС

### HVAC equipment vibration resistance

**Statutum** · `ГОСТ 30434-96` — Оборудование для кондиционирования воздуха и вентиляции. Нормы и методы контроля виброустойчивости и вибропрочности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check vibration resistance and strength of general-purpose HVAC equipment under the specified test conditions. Assess vibration levels in adjacent rooms independently.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/bbf71111-66eb-416c-9da1-e2552e4451c7) · МГС

## Heat metering and controls

[Р 51649-2014](#heat-meters-for-hydronic-systems) · [Р ЕН 1434-6-2011](#heat-meter-installation-and-service) · [Р 70384-2022](#heat-metering-data-management) · [Р 58417-2019](#heat-cost-allocators) · [EN 50491-4-1-2018](#building-automation-functional-safety) · [EN 50491-5-1-2015](#emc-testing-for-building-controls) · [EN 50491-5-2-2015](#emc-for-homes-and-businesses-including-light-industry) · [EN 50491-5-3-2014](#emc-in-industrial-areas)

### Heat meters for hydronic systems

**Statutum** · `ГОСТ Р 51649-2014` — Теплосчетчики для водяных систем теплоснабжения. Общие технические условия · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a heat meter in a water-based heating network, define the metering boundary, measured quantities and units. Billing also requires [commercial metering rules](basis.md#heat-metering) and a metrological basis.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/a81349f1-23c5-41ac-a4d5-78ce569e2e48)

### Heat meter installation and service

**Statutum** · `ГОСТ Р ЕН 1434-6-2011` — Теплосчетчики. Часть 6. Установка, ввод в эксплуатацию, контроль, техническое обслуживание · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check heat meter configuration, access and service arrangements for installation and commissioning. Verify the measurement procedure and suitability of the actual meter type separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/b0004fc4-70cc-4c7a-9e82-c56cf332e358)

### Heat metering data management

**Statutum** · `ГОСТ Р 70384-2022` — Автоматизация учета и управления энергоресурсами. Приборы учета тепловой энергии и измерительные системы на их основе. Управление жизненным циклом и процессами учета · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Define the metering station life cycle and data processing. Assign responsibility for measurement, storage and transmission. Verify [commercial metering conditions](basis.md#heat-metering) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/b5fda3d7-5b94-4f4a-9201-316a9dcb26dd)

### Heat cost allocators

**Statutum** · `ГОСТ Р 58417-2019` — Устройства для распределения потребленной тепловой энергии от комнатных отопительных приборов. Устройства с автономным источником электроснабжения. Технические требования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a self-powered heat cost allocator on a room emitter, check how consumption is apportioned between users. Distinguish the allocation reading from the building inlet heat meter's energy reading.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/2ec33413-48a9-4ef4-a8ac-8388f674b4e2)

### Building automation functional safety

**Statutum** · `ГОСТ EN 50491-4-1-2018` — Общие требования к электронным системам жилых и общественных зданий (HBES) и системам автоматизации и управления зданиями (BACS). Часть 4-1. Общие требования к функциональной безопасности изделий, предназначенных для включения в электронные системы жилых и общественных зданий (HBES) и системы автоматизации и управления зданиями (BACS) · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check functional safety of building automation equipment for its intended use. Verify [fire control sequences](fire.md#fire-alarms-and-automatic-controls) independently.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/1816503b-20a0-44bf-a19b-9e48bd71a482) · МГС

### EMC testing for building controls

**Statutum** · `ГОСТ EN 50491-5-1-2015` — Общие требования к электронным системам жилых и общественных зданий (HBES) и системам автоматизации и управления зданиями (BACS). Часть 5-1. Требования электромагнитной совместимости, условия и схемы проведения испытаний · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select the general electromagnetic compatibility test program for HBES/BACS components. Check coverage of stand-alone appliances and identify the environment under [part 5-2](#emc-for-homes-and-businesses-including-light-industry) or [part 5-3](#emc-in-industrial-areas).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/835862f9-c441-45cd-a08b-2c94f0cc9ade) · МГС

### EMC for homes and businesses including light industry

**Statutum** · `ГОСТ EN 50491-5-2-2015` — Общие требования к электронным системам жилых и общественных зданий (HBES) и системам автоматизации и управления зданиями (BACS). Часть 5-2. Требования электромагнитной совместимости к HBES/BACS, используемым в жилых, коммерческих зонах и зонах легкой промышленности · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For residential, commercial and light industrial areas, supplement [part 5-1](#emc-testing-for-building-controls) with the applicable electromagnetic compatibility requirements here. For industrial areas see [ГОСТ EN 50491-5-3-2014](#emc-in-industrial-areas).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5fcc3378-00f8-43a8-bf4e-3f07aa8a0d4e) · МГС

### EMC in industrial areas

**Statutum** · `ГОСТ EN 50491-5-3-2014` — Общие требования к электронным системам жилых и общественных зданий (HBES) и системам автоматизации и управления зданиями (BACS). Часть 5-3. Требования электромагнитной совместимости к HBES/BACS, применяемым в промышленных зонах · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an industrial electromagnetic environment, use this part with [ГОСТ EN 50491-5-1-2015](#emc-testing-for-building-controls). Assess the complete installation separately under [ТР ТС 020/2011](#electromagnetic-compatibility-of-equipment).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/285d4868-4792-462c-aafe-14a43cede61a) · МГС

## СПДС and drawing set boundaries

[Р 21.101-2026](#design-and-working-documentation-rules) · [Р 21.621-2023](#hvac-and-heat-network-design-documents) · [21.602-2016](#hvac-working-drawings) · [21.110-2013](#equipment-and-material-specifications) · [21.114-2013](#general-arrangement-sketches-for-custom-items) · [21.205-2016](#piping-component-symbols) · [21.206-2012](#pipeline-symbols) · [21.606-2016](#boiler-house-mechanical-drawings) · [21.705-2016](#heat-network-working-drawings) · [21.405-93](#equipment-and-pipe-insulation-drawings) · [21.609-2014](#internal-gas-supply-drawings) · [21.208-2013](#instrumentation-and-control-symbols) · [21.408-2013](#process-automation-working-drawings) · [Р 21.622-2023](#electrical-supply-design-interfaces) · [Р 21.623-2023](#external-water-and-drainage-interfaces)

### Design and working documentation rules

**Statutum** · `ГОСТ Р 21.101-2026` — Система проектной документации для строительства. Основные требования к проектной и рабочей документации · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check general formatting and change rules for design and working documentation. Trace the transition from ГОСТ Р 21.101-2020 and choose the standard for the specific drawing set. Establish [mandatory design sections](basis.md#design-package-contents) separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/17bc12e8-6579-4145-b141-56855e772e7f) · [Correction](https://protect.gost.ru/gost/changesdetails/c0ff9ff2-26b1-48d1-8b3b-0d2a0df11f23)

### HVAC and heat network design documents

**Statutum** · `ГОСТ Р 21.621-2023` — Система проектной документации для строительства. Правила выполнения проектной документации систем отопления, вентиляции, кондиционирования и тепловых сетей · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For HVAC and heat network design documentation, reconcile the proposed solutions with inputs and adjacent disciplines. For working drawings see [ГОСТ 21.602-2016](#hvac-working-drawings) and [ГОСТ 21.705-2016](#heat-network-working-drawings).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/77e67922-7f39-4bfd-a083-8fa6c4ad2b81)

### HVAC working drawings

**Statutum** · `ГОСТ 21.602-2016` — Система проектной документации для строительства. Правила выполнения рабочей документации систем отопления, вентиляции и кондиционирования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For HVAC working documentation, match identifiers across plans, schematics and specifications. Use separate sets for [boiler house mechanical services](#boiler-house-mechanical-drawings) and [external heat networks](#heat-network-working-drawings).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/6e019265-6517-4679-a6b9-3e780b9de7d3) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/6372b9e8-a823-43e6-bf30-b7c6dab5121b)

### Equipment and material specifications

**Statutum** · `ГОСТ 21.110-2013` — Система проектной документации для строительства. Спецификация оборудования, изделий и материалов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

In the equipment, product and material specification for working documentation, reconcile tags, units and quantities with the drawings. Establish the supply boundary separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/e135d52a-eccd-4b7d-b96f-e758c3fce18c) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/7f4dc205-9ba8-40df-98fc-fe7f1dfecf2c)

### General arrangement sketches for custom items

**Statutum** · `ГОСТ 21.114-2013` — Система проектной документации для строительства. Правила выполнения эскизных чертежей общих видов нетиповых изделий · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a non-standard item, check the need for a general arrangement sketch and setting-out dimensions. Distinguish the sketch from the manufacturer's documentation package.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/ffebd2fa-4f6c-4892-b7e6-cd9dcf3c4bd6) · МГС · [Correction](https://protect.gost.ru/gost/changesdetails/d775d3c9-8e50-436e-857d-dcf4a642c4dd)

### Piping component symbols

**Statutum** · `ГОСТ 21.205-2016` — Система проектной документации для строительства. Условные обозначения элементов трубопроводных систем зданий и сооружений · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Match the legend for piping components to the plans and schematics. For pipeline symbols see [ГОСТ 21.206-2012](#pipeline-symbols).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/145b9995-43b6-481c-b293-2f6d194a2806) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/bf6a56fc-f976-4531-b50c-12969d039abb) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/dd8f26c6-c93b-483f-878c-12148358e580)

### Pipeline symbols

**Statutum** · `ГОСТ 21.206-2012` — Система проектной документации для строительства. Условные обозначения трубопроводов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check pipeline designations on drawings against the medium and system in the schedule. Verify operational markings on site separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/245af162-f5ab-43a3-9e74-38ccf200e045) · МГС

### Boiler house mechanical drawings

**Statutum** · `ГОСТ 21.606-2016` — Система проектной документации для строительства. Правила выполнения рабочей документации тепломеханических решений котельных · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For boiler house mechanical working drawings, coordinate equipment, piping and external network boundaries. Keep gas supply and automation documentation separate.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/8be6ff12-30ac-4ba6-9f89-0e7c3d395cdb) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/8a194bd2-04c1-47da-a343-2a76b3d4241b) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/d24e9b71-13ab-4f0e-99d7-5f33c101e29d) · [Correction (3)](https://protect.gost.ru/gost/changesdetails/93a81492-6d77-43da-8db9-d708cc4b3b8b)

### Heat network working drawings

**Statutum** · `ГОСТ 21.705-2016` — Система проектной документации для строительства. Правила выполнения рабочей документации тепловых сетей · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Check the heat network plan, profile, details, entry points and boundaries against [СП 124](systems.md#district-heating-design). Verify the part inside the building separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/136d17a6-8203-4520-a652-98d29391bbf1) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/16bfc11c-1c61-4fbd-8c3d-c09cb019ef8e) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/2edb163c-0d2e-4f0a-a5e6-97c09900c68f)

### Equipment and pipe insulation drawings

**Statutum** · `ГОСТ 21.405-93` — Система проектной документации для строительства. Правила выполнения рабочей документации тепловой изоляции оборудования и трубопроводов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For equipment and pipe insulation working drawings, align materials and construction with [СП 61](systems.md#equipment-and-service-insulation). The register and a secondary reproduction of the Госстрой России resolution of 05.04.1994 № 18-28 disagree on entry into force. Consult the original for historical applicability.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/f7f56314-0b8b-4eec-b69d-adfefa173b74) · МНТКС · [Secondary reproduction](https://base.garant.ru/3923134/)

### Internal gas supply drawings

**Statutum** · `ГОСТ 21.609-2014` — Система проектной документации для строительства. Правила выполнения рабочей документации внутренних систем газоснабжения · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For internal gas supply drawings, check the appliance connection boundary and room against [СП 402](systems.md#domestic-gas-service) where applicable. Select a separate drawing set for external gas piping.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/32dae287-5c85-43f7-86f5-1f95bac0c6b5) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/d3fdcd5b-0886-4070-9266-7df222b4a14c) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/8a7ccc74-3005-40e3-beb6-d68ca0bd8b10)

### Instrumentation and control symbols

**Statutum** · `ГОСТ 21.208-2013` — Система проектной документации для строительства. Автоматизация технологических процессов. Обозначения условные приборов и средств автоматизации в схемах · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Match instrument and automation symbols on schematics to the sensors and actuators in the brief. Specify the control logic separately.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/59d18f69-ec1c-464b-8004-0d52d0f3b6e9) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/f9ab1f98-e8ea-4f93-83b5-c03b49b35a81) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/aa643cea-d50b-4dd4-9a50-0977afd87ff9)

### Process automation working drawings

**Statutum** · `ГОСТ 21.408-2013` — Система проектной документации для строительства. Правила выполнения рабочей документации автоматизации технологических процессов · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Agree the scope of process automation working documentation with the controls designer. Check symbols against [ГОСТ 21.208-2013](#instrumentation-and-control-symbols) and commissioning against [СП 77](systems.md#control-system-commissioning).

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/ad7aee01-bcb3-495e-a46f-6393783f864c) · МГС · [Correction (1)](https://protect.gost.ru/gost/changesdetails/6f5c2dcd-e8db-4421-8574-146ddde60cf0) · [Correction (2)](https://protect.gost.ru/gost/changesdetails/4d2618ca-d96c-4fda-9132-de2836116449) · [Correction (3)](https://protect.gost.ru/gost/changesdetails/c909cda6-f5dd-4681-b975-ddf332cb3893)

### Electrical supply design interfaces

**Statutum** · `ГОСТ Р 21.622-2023` — Система проектной документации для строительства. Правила выполнения проектной документации по системам внутренних электроустановок, сетям электроснабжения и наружного электроосвещения · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

At the electrical interface, reconcile connected loads (kW) and connection details with the power supply design section. Keep that section outside the ОВ working drawing set.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/f3377d82-0d8f-4a8d-9ee3-763e820a17f6)

### External water and drainage interfaces

**Statutum** · `ГОСТ Р 21.623-2023` — Система проектной документации для строительства. Правила оформления проектной документации линейных объектов. Водоснабжение и водоотведение · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Coordinate the water supply and drainage boundary with the linear infrastructure project. Use this standard only for the relevant external interface. Services inside buildings fall outside its scope.

**Reference** · [Росстандарт](https://protect.gost.ru/gost/details/5fe993fd-4012-40d1-992e-2c4f90435d0a)

## Technical regulations

Identify the product by use and construction as well as the ТН ВЭД code. Check the applicable country, date of placing on the market, transition provisions and lists. The references identify the adopting decision and related acts to verify with Комиссия Таможенного союза (КТС) or Евразийская экономическая комиссия (ЕЭК).

[004/2011](#low-voltage-equipment-safety) · [010/2011](#machinery-safety) · [012/2011](#equipment-for-explosive-atmospheres) · [016/2011](#gas-appliance-safety) · [020/2011](#electromagnetic-compatibility-of-equipment) · [032/2013](#pressure-equipment-safety) · [037/2016](#hazardous-substances-in-electrical-products) · [043/2017](#fire-safety-and-firefighting-products) · [048/2019](#energy-efficiency-of-equipment)

### Low-voltage equipment safety

**Statutum** · `ТР ТС 004/2011` — О безопасности низковольтного оборудования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For an electric heater, drive or control panel, verify intended use, current type and rated voltage (V). Check exclusions for special equipment, compatibility under [ТР ТС 020/2011](#electromagnetic-compatibility-of-equipment) and the supply package. A motor alone cannot establish coverage of the whole machine.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/Down_Volt.php) · КТС decision № 768 of 16.08.2011 · Amendment № 90 · Transition № 113 · Standards list № 55

### Machinery safety

**Statutum** · `ТР ТС 010/2011` — О безопасности машин и оборудования · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a fan, pump or complete machine, check function, form of supply, annex coverage, individual components and special exclusions. Compare with [pressure](#pressure-equipment-safety), [explosion protection](#equipment-for-explosive-atmospheres) and [gas appliance](#gas-appliance-safety) regulations. For decision № 36, check clause 2 on earlier documents and country of release and clause 4 for exceptions with a separate effective date.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/bezopMashines.php) · КТС decision № 823 of 18.10.2011 · Amendments № 37 and № 137 · [ЕЭК Council decision № 36 of 13.03.2026](https://docs.eaeunion.org/upload/iblock/be8/h4udbqj752kpzfej502qel57dnoenwon/Reshenie-Soveta-_-36-ot-13-marta-2026-g.pdf)

### Equipment for explosive atmospheres

**Statutum** · `ТР ТС 012/2011` — О безопасности оборудования для работы во взрывоопасных средах · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Where an explosive atmosphere is established, agree the zone, substance, group, temperature conditions and equipment marking with the process designer. Check both mechanical and electrical parts. The presence of an ordinary fan in an industrial building cannot establish the zone class.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/bezopOborydovVzrivredi.php) · КТС decision № 825 of 18.10.2011 · Standards lists under ЕЭК Board decision № 158

### Gas appliance safety

**Statutum** · `ТР ТС 016/2011` — О безопасности аппаратов, работающих на газообразном топливе · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a boiler, burner or air heater, check appliance category, fuel and process equipment exclusions. Verify [gas piping](systems.md#gas-distribution), [flue](systems.md#boiler-air-and-flue-paths) and combustion air provisions separately.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/bezopApparatov.php) · КТС decision № 875 of 09.12.2011 · Lists under decisions № 62 and № 29

### Electromagnetic compatibility of equipment

**Statutum** · `ТР ТС 020/2011` — Электромагнитная совместимость технических средств · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a variable-frequency drive, controller or assembly, determine the electromagnetic environment and intended use. Distinguish a stand-alone device from a component. Electrical safety under [ТР ТС 004/2011](#low-voltage-equipment-safety) does not assess mutual interference.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/EMS.php) · КТС decision № 879 of 09.12.2011 · Amendment № 91 · Lists under decision № 77 as amended by № 79

### Pressure equipment safety

**Statutum** · `ТР ТС 032/2013` — О безопасности оборудования, работающего под избыточным давлением · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For a vessel, heat exchanger, boiler or piping, identify equipment type, design pressure (MPa), fluid group and volume or diameter in the table's units. Check exclusions by use, including specified networks, before selecting a category from the tables. Pressure alone is insufficient. Check [hazardous facility operation](basis.md#industrial-hazards) separately. For decision № 124 verify both the 24-month interval and the condition on amendments to related regulations.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/%D0%A2%D0%A0-%D0%A2%D0%A1-032.php) · ЕЭК Council decision № 41 of 02.07.2013 · Amendments № 49 and № 137 · [Decision № 124 of 03.11.2026](https://docs.eaeunion.org/documents/0/11073/)

### Hazardous substances in electrical products

**Statutum** · `ТР ЕАЭС 037/2016` — Об ограничении применения опасных веществ в изделиях электротехники и радиоэлектроники · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For electrical appliances and electronic assemblies, match the product type to the annex and check use and exclusions. Electronics alone cannot establish coverage of an industrial installation. Verify material composition evidence separately.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/TR_EEU_037.php) · ЕЭК Council decision № 113 of 18.10.2016 · Transition № 24 · Standards lists № 108 · Product list № 167 as amended by № 180

### Fire safety and firefighting products

**Statutum** · `ТР ЕАЭС 043/2017` — О требованиях к средствам обеспечения пожарной безопасности и пожаротушения · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

For the declared use of a fan, damper or other fire safety product, determine the exact listed product type, requirements and assessment procedure. Check the applicable edition of the test standard, construction and mounting. Keep the test report within its assembly scope and verify [system acceptance](#smoke-control-acceptance-and-periodic-tests) separately.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/TR_EAEU_043-2017.php) · ЕЭК Council decision № 40 of 23.06.2017 · Lists under ЕЭК Board decision № 200 · Amendments № 163 and № 88

### Energy efficiency of equipment

**Statutum** · `ТР ЕАЭС 048/2019` — О требованиях к энергетической эффективности энергопотребляющих устройств · [Select revision](../../requirements.md#statutum-for-hvac-decisions)

Select the energy-using product group, exclusions and phased dates in its annex. Check the date of placing on the market and subsequent acts, including the separate deferrals of clauses 2 and 3 of decision № 114 under decision № 54. Assess national restrictions and building energy use independently.

**Reference** · [ЕЭК](https://eec.eaeunion.org/comission/department/deptexreg/tr/TR_EAEU_048.php) · ЕЭК Council decision № 114 of 08.08.2019 · Amendments № 6 and № 50 · [Annex to ЕЭК Council decision № 54 of 08.07.2025](https://docs.eaeunion.org/upload/iblock/d89/8372auquwachk8mxg8onfhcbdfqj9nl2/Reshenie-Soveta-_-54-ot-8-iyulya-2025-g.pdf#page=2)

## Coverage and limits

**Standards.** Five rounds of searches by designation and title fragment in the standards register yielded 477 distinct designations marked «Действует» or «Принят» before screening. The search covered ventilation, smoke control, ducts, refrigeration, heat pumps, heating, indoor conditions, cleanrooms, commissioning, building services, the 21 series and designations in [СП 60](systems.md#building-hvac-and-internal-supply). Number matches included unrelated transport, medical equipment and mining standards. The 178 selected records cover identity, registration, status and scope summaries, with 135 related amendment, correction or status records. This targeted selection leaves full-text verification and further product searches to the specific decision.

**Reference** · [Росстандарт](https://protect.gost.ru/gost) · МГС (Межгосударственный совет по стандартизации, метрологии и сертификации) · МНТКС (Межгосударственная научно-техническая комиссия по стандартизации и техническому нормированию в строительстве)

Distinguish a Russian implementation act from the interstate adoption protocol. For early standards, verify the issuing authority and reprint history in the original foreword. A status entry can record a deferral. Check the act itself, any early application provisions and subsequent changes even when no related links appear.

**Cross-check.** Amendment № 3 to СП 60 lists 29 distinct ГОСТ and ГОСТ Р designations. The selection covers 27 as cited. For ГОСТ 31937-2011 and ГОСТ 32548-2013 follow the replacement links via [ГОСТ 31937-2024](#building-condition-surveys) and [ГОСТ 32548-2023](#air-terminal-specifications). Check amendment № 4, the citation wording and the treatment of dated references. This check covers that list alone.

**Reference** · [СП 60 amendment № 3](https://protect.gost.ru/sp/changesdetails/ca24631c-f5e2-4f8c-9502-38368c02ce45) · [Amendment № 4](https://protect.gost.ru/sp/changesdetails/63165a1a-8a79-4867-81a7-fd21670d80f0)

**Regulations.** The nine selected regulations address product functions. The ЕЭК Council lists for 2025 and 2026 identified decisions № 54, № 36 and № 124 beyond the individual regulation pages. Check the applicable annexes, ЕЭК Board and national lists, product codes, assessment schemes, continued validity of earlier documents, certificate and declaration registers and standing of the assessment body and laboratory for the actual supply.

**Reference** · [ЕЭК regulation list](https://eec.eaeunion.org/comission/department/deptexreg/tr/TR_general.php) · [Council decisions for 2025](https://docs.eaeunion.org/documents/447/) · [Council decisions for 2026](https://docs.eaeunion.org/documents/461/)

| Decision | Check together | What can change the result |
| --- | --- | --- |
| Replace a supply air handling unit | [Casing](#casing-tests-for-air-handling-units), [sections](#performance-of-air-handling-unit-sections), [filters](#general-ventilation-filter-ratings-2024), [machinery](#machinery-safety) | A standard may have been adopted before it takes effect. Confirm the complete supply boundary. |
| Extract smoke during a fire | [Fan](#smoke-exhaust-fan-fire-resistance), [damper](#interstate-fire-damper-tests), [duct](#duct-fire-resistance-tests), [system](#smoke-control-acceptance-and-periodic-tests) | Each test covers a different object. Check the applicable lists under [ТР ЕАЭС 043/2017](#fire-safety-and-firefighting-products). |
| Design a central cooling plant | [Refrigerant](#refrigerant-identification), [siting](#refrigeration-siting-and-personnel-safety), [pressure](#pressure-equipment-safety), [commissioning](#central-cooling-plant-commissioning) | Resolve differences between ГОСТ 33662 and ГОСТ 34891 and check industrial restrictions. |
| Replace a radiator | [Product](#radiator-and-convector-selection), [test](#heat-emitter-output-tests), [balancing](#hydronic-balancing-valves), [commissioning](#heating-system-commissioning) | Check output under actual conditions and changes in differential pressure on adjacent branches. |
| Issue drawings and hand over the system | [General rules](#design-and-working-documentation-rules), [design documentation](#hvac-and-heat-network-design-documents), [working drawings](#hvac-working-drawings), [commissioning](#ventilation-commissioning-2017) | Contract dates, changes and new editions can take effect at different times. |

For healthcare, laboratory, industrial and other special processes, confirm the sector rules, process requirements and control methods. The actual configuration may require additional standards for materials, electric drives, instruments, gas equipment, fire protection, welding or fasteners. Check the intended use and overlap of applicable lists. Keep the source and reason for each exclusion in the project record.
