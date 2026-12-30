## Sourcing gaps

- 0402 330 nF has a JLCPCB match only.
- 0402 680 nF, 1.5 µF, 3.3 µF, 4.7 µF, 6.8 µF and 10 µF plus 0603 3.3 µF and 6.8 µF are UNSOURCED. These placeholders retain the requested value and package. Resolve before ordering.

## Selection notes

The two supplier fields are independent sourcing options. Check the supplier-specific limits before substitution. Voltage and Power show the lower of the populated primary limits. For resistors also limit applied voltage to sqrt(P × R) using derated power. Three Yageo choices are 5% (0402 5.6 MΩ, 0805 1.8 Ω and 0805 1.2 MΩ). Other Mouser resistors are 1%.

Mouser MLCCs use the highest voltage confirmed among screened candidates. JLCPCB prioritizes Basic, then voltage. HV fields give a higher-voltage alternative where found. Dielectric and tolerance can differ. NP0 is listed as C0G. Check DC bias, ripple heating and board spacing. MLCCs have no general wattage rating. Component voltage is not a PCB insulation rating. STEP bodies show nominal package sizes. Verify exact heights, especially for MLCCs.

LED pin 1 is cathode. Verify forward voltage and brightness for the chosen supplier. For the Bourns SRN6045TA-220M check RMS current, peak current including ripple, inductance under load and thermal rise. See https://www.bourns.com/docs/product-datasheets/srn6045ta.pdf

## Sources and license

Supplier links are in parts.csv. JLCPCB selections use the CDFER in-stock catalog snapshot accessed 17 December 2026 (https://cdfer.github.io/jlcpcb-parts-database/). Stock and Basic status can change. Confirm availability at order time.

KiCad library contributors, CC BY-SA 4.0 with KiCad exception, see LICENSE.md. Device symbols adapted with new fields and names, standard SMD footprints repathed for PCM, original STEP models.
- https://gitlab.com/kicad/libraries/kicad-symbols
- https://gitlab.com/kicad/libraries/kicad-footprints
- https://gitlab.com/kicad/libraries/kicad-packages3D
