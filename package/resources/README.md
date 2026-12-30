# Moje 2.4.2 • KiCad 10

This testing release combines the supplied Moje and XT libraries. It contains 1,173 symbols, 654 footprints and 1,222 local STEP files. Start with [the offline catalog](catalog.html) to search by supplier code, package, application or electrical parameter. Expand a part to see its sourcing and model fields.

## 2.4.2 additions

The controller_moje library adds 11 orderable entries and an open PCB solder bridge. See [the supplier table](controller_moje.csv). JLCPCB and distributor catalog links describe sourcing options only. Check inventory and lead times before ordering. The 54.9 kΩ part has an electrically equivalent DigiKey alternate from a different manufacturer. The PowerDI3333 FET and 0603 shunt may be backordered.

Six footprints and the corresponding symbols derive from KiCad 10 libraries under the terms in [LICENSE.md](LICENSE.md). New local STEP models approximate body and terminal envelopes for visualization. Verify height, lead details, pin 1, current ratings, fusing and land patterns against manufacturer drawings before production. The solder bridge is a copper feature with no purchased component.

## Install and migrate

1. Back up any local library edits. The package keeps the identifier `local.moje.passives` and updates the previous Moje installation. Existing designs may still depend on the separate XT package.
2. In KiCad 10, choose **Plugin and Content Manager → Install from File**, select the intact ZIP and apply changes. Keep automatic library addition and the default `PCM_` prefix enabled. Reopen editors. For the offline catalog, extract the resources folder separately if needed.
3. Check that `PCM_diodes_moje` and `PCM_connectors_moje` appear in the symbol chooser. The models use `${KICAD10_3RD_PARTY}/3dmodels/local_moje_passives/`. The PCM installation supplies that directory.
4. Existing `PCM_XT_Power` references remain under the previous nickname. When migrating, change the library nickname to `PCM_connectors_moje` for the chosen symbols and footprints, update the board and review the pad geometry and polarity. Keep the old library until migration is complete. Refresh existing inductors from the library to pick up the current labels.

## Changes in 2.4.0

- Added LP5907MFX-3.3/NOPB to PCM_linear_regulators_moje, plus TFM322512ALMAR10MTAA and SCC1005CR33JSP to PCM_inductors_moje. The latter has a TechTOnions listing in addition to JLCPCB and LCSC.
- Added three 8 MHz crystals to PCM_crystals_moje. See [land patterns, electrical limits and the six-part test board](Crystal-selection.md).
- KiCad 10.0.8 plotted all three edited libraries and exported the placement test board to STEP. DRC reported zero violations. The 21 contact centers of the six new models fall inside the corresponding pad rectangles. All symbol pin number sets match their assigned footprint pad numbers.

## Changes in 2.3.0

- Search PCM_capacitors_moje for CP_SMD_47uF to find [Panasonic FK aluminum electrolytics](Electrolytics.md) at 16, 25 and 50 V.
- Search PCM_sensors_moje for INA226, INA239 or INA229. See [shunt monitor selection, wiring and board preview](Shunt-monitors.md). The six additions include JLCPCB, Mouser and DigiKey codes, datasheets and local STEP models.
- KiCad 10.0.8 plotted the two updated libraries and exported the six-part test board to STEP. The unrouted board passed DRC at 0.20 mm copper clearance. The nominal contact sections fit within the pad rectangles on all three package layouts.

## Changes in 2.2.0

Added 26 symbols and expanded sourcing for the existing TLV9062IDR. See [the 27 affected parts](IC-update.csv) and [package, wiring and sourcing notes](IC-notes.md). Find the four-channel servo buffer under PCM_bus_drivers_moje as SN74AHCT125DR in SOIC-14. The DRV8876 and TPS1HB16A use different exposed pad connections and land patterns. Review your clearance rules before using the fine-pitch sensors. The smallest measured copper gap on the test board was 0.1291 mm.

## Changes in 2.1.0

- Search for `CP_SMD_` in `PCM_capacitors_moje`. The schematic shows capacitance and voltage separately. Seven polarized parts cover 100 µF and 470 µF at 16, 25 and 50 V. See [parts and mechanical details](Electrolytics.md) and [the sourcing table](electrolytics.csv).
- The diode symbol and footprint libraries now use `PCM_diodes_moje`. The 50 symbol names, six footprint names, pin assignments and pad geometry are unchanged. The six STEP files moved to `diodes_moje.3dshapes`.
- **Existing projects** retain their old identifiers. On a backup, relink `PCM_diodes` to `PCM_diodes_moje` for both symbols and footprints, retaining the part names after the colon. Check the footprint fields in the schematic. Refresh the PCB footprints including their 3D models and review the diff. If you have positioned or customized models, preserve those adjustments and change the folder in the stored STEP path from `diodes.3dshapes` to `diodes_moje.3dshapes`. Check the 3D viewer before generating assembly outputs.

## Coverage and ordering

| Library without PCM prefix | Symbols | JLCPCB | Other distributor | Both |
|---|---:|---:|---:|---:|
| [capacitors_moje • new electrolytics](electrolytics.csv) | 10 | 10 | 10 | 10 |
| [inductors_moje](inductors_moje.csv) | 31 | 31 | 31 | 31 |
| [linear_regulators_moje](linear_regulators_moje.csv) | 1 | 1 | 1 | 1 |
| [crystals_moje](crystals_moje.csv) | 3 | 2 | 2 | 1 |
| [diodes_moje](diodes_moje.csv) | 52 | 52 | 52 | 52 |
| [switching_IC_moje](switching_IC_moje.csv) | 2 | 2 | 2 | 2 |
| [sensors_moje](sensors_moje.csv) | 15 | 13 | 15 | 13 |
| [bus_drivers_moje](bus_drivers_moje.csv) | 7 | 7 | 7 | 7 |
| [power_drivers_moje](power_drivers_moje.csv) | 2 | 2 | 2 | 2 |
| [LED_moje • new IR emitter](LED_moje.csv) | 1 | 1 | 1 | 1 |
| [mosfets_moje](mosfets_moje.csv) | 17 | 17 | 17 | 17 |
| [opamps_moje](opamps_moje.csv) | 18 | 18 | 18 | 18 |
| [connectors_moje](connectors_moje.csv) • JST | 558 | 400 | 494 | 395 |
| connectors_moje • Neutrik | 22 | 11 | 22 | 11 |
| connectors_moje • AMASS | 8 | 8 | 8 | 8 |

[parts.csv](parts.csv) also includes the 255 resistors, 148 original ceramic capacitor entries and 10 LEDs from the supplied library. See [the retained passive notes](Passives-notes.md) for inherited sourcing gaps, including eight capacitor placeholders. [XT notes](XT-NOTICE.md) explain the supplied drill variants and cable-cup connectors.

Counts refer to populated board-part order codes. A code is a sourcing lead. Confirm the full MPN, packaging, regional listing, current availability and assembly eligibility before ordering. The catalog combines the supplied data, the [CDFER JLCPCB parts database](https://cdfer.github.io/jlcpcb-parts-database/) snapshot and distributor and manufacturer listings. Some URLs open searches by supplier code. A search link alone does not count as a code. Stock and Basic/Extended classifications change.

[Connector sourcing gaps](connector-sourcing-gaps.csv) lists 174 entries with one or both codes missing. Of these, 59 have only a JST base MPN. Suffixes can change locating posts, plating or keying. Check against the linked drawing. Cable housing candidates and their codes are additional leads. Verify the mating key, circuit count, crimp contacts, wire gauge and tool separately.

## Choosing connectors

- **JST** includes all 558 footprints in KiCad 10.0.8 Connector_JST. The 22 families are ACH, AUH, EH, GH, J2100, JWPF, LEA, NV, PH, PHD, PUD, SFH, SH, SHD, SHL, SUR, VH, XA, XAG, XH, ZE and ZH. Other commercial JST series and variants remain outside this release.
- **XLR** includes horizontal NC3FAH / NC3MAH, vertical NC3FAV / NC3MAV, grounding variants, and switched NC3FBV2-SW / NC3MBV-SW. Check shell bonding, switch function and which contacts open on insertion.
- **6.35 mm TRS** includes the unswitched NJ3FD-V and NRJ3HF-1, and normalled NJ6FD-V, NRJ6HF-1 and NMJ6HCD2. Combo choices include NCJ6FA-H/V, NCJ6FI-H, NCJ9FI-H and NCJ10FI-H/V. For separate switch paths use the schematic contact arrangement and the [Neutrik drawings](neutrik-sources.csv).
- **etherCON** includes NE8FAH and NE8FAV. The horizontal land pattern follows the component view. The vertical drawing is a rear view, mirrored for component-side placement. Check MDI pair allocation, shield bonding and external magnetics for your circuit.
- **XT30 and XT60** include both sexes and both orientations. The 8 symbols select 8 of 14 available patterns. The extra 6 allow selection of the original KiCad pad geometry. Check support for insertion forces, particularly on vertical XT60 cable cups.

## Using the clearance models

0° means perpendicular to the PCB and 90° parallel. Each of the 594 connector footprints has a body and a separately selectable cable-side model. In **Footprint Properties → 3D Models**, toggle the model containing `MATE_`. For a combo connector, hide the XLR and enable the alternate NP3X to inspect the longer jack. Hide clearance models before exporting a board-only mechanical assembly.

[mechanical.csv](mechanical.csv) gives the withdrawal axis in local footprint coordinates, gap and distance from the outer face to the far end of the withdrawn plug. Rotate the axis with the footprint. A plug is shown fully clear plus a nominal 2 or 3 mm gap. This distance describes one static position. It excludes cable bend radius, grip space, latch operation, keying tolerances and the swept path during removal. The model creates no DRC keepout. Check physical samples before freezing panel geometry.

![Example Neutrik parts and withdrawn cable connectors](Neutrik-clearance.png)

![Example JST and XT connector clearance models](JST-XT-clearance.png)

| Model | Basis and checks |
|---|---|
| JST board side | 158 KiCad STEP files and 400 approximate bodies constructed from footprint geometry, pad coordinates and family dimensions. The CSV identifies each. |
| JST cable side | All 558 use simplified estimated envelopes. Verify engagement, latch, cable exit and exact height from the chosen housing drawing. |
| Neutrik | Reoriented main solids from manufacturer STEP files. Cable models use NC3MXX, NC3FXX, NP3X or NE8MX-B-1. The etherCON carrier excludes the separate RJ45 insert. |
| AMASS | Supplied board models. XT60 uses opposite-sex cable geometry. XT30 uses adapted XT30UPB geometry to estimate the plug. |
| Semiconductor and inductor | KiCad package models except the simplified SRN8040TA. Check vendor-specific maximum height. |

### Mechanical checks before ordering

[Neutrik lead sections](neutrik-sections.csv) measure the nearest section center to each numbered pad at 0.5 mm below the board surface. The largest displacement is 0.394 mm at pin 1 on NC3FAV and NC3FAV1. Formed tails can be off center. Review the complete lead profile and finished-hole tolerance. The NE8FAH drawing gives peg locations without a hole diameter. This release uses 1.60 mm NPTH for 1.50 mm model pegs. Confirm the fit. NE8FAV uses four 1.70 mm locating holes and an 8.60 × 2.00 mm routed slot per the drawing. Verify the fab’s slot capability.

### Validation and sources

KiCad CLI 10.0.8 read all twelve symbol and footprint libraries and generated SVGs. Every symbol has a resolvable footprint and matching sets of pin and numbered pad identifiers. Separate pin-function checks cover MOSFETs, op amps and polarized diodes. All referenced STEP files are included. Version 2.0.0 covered 617 footprints in 31 board STEP exports. For 2.1.0 a separate board containing the seven capacitors and all six renamed diode footprints passed DRC and exported to STEP. The five new capacitor models use nominal manufacturer dimensions. The two custom etherCON patterns passed an isolated board DRC. These checks cover file loading, mapping and representative geometry. The package has had no physical fit test, electrical qualification or production build.

[Selection notes and discussions](Design-notes.md) cover power, protection and analog choices. For device-specific limits use the linked data sheet in the catalog.

KiCad library contributors supplied [symbols](https://gitlab.com/kicad/libraries/kicad-symbols), [footprints](https://gitlab.com/kicad/libraries/kicad-footprints) and [3D packages](https://gitlab.com/kicad/libraries/kicad-packages3D). Adaptations include renamed symbols, part fields, local STEP paths and plug placement. See [LICENSE.md](LICENSE.md) for CC BY-SA 4.0 with the KiCad exception. Neutrik AG retains rights in its CAD data. The KiCad license does not grant rights to third-party manufacturer material. Check manufacturer terms before redistribution.

