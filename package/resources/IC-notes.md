# Moje 2.2.0 • Power, sensors and interfaces

[Search the catalog](catalog.html) or open the [update CSV](IC-update.csv) for the MPN, pin map, datasheet and ordering links. The 27 entries cover 26 new symbols and the existing TLV9062IDR dual op amp in SOIC-8, which gained a DigiKey code. The library nicknames below omit the default PCM_ prefix.

## Servo PWM and buses

- For four servo signal lines use **SN74AHCT125DR** in SOIC-14, JLCPCB C155176. For one use **SN74AHCT1G125DBVR** in SOT-23-5, C7484. Both are non-inverting with active-low enables. A 5 V supply is within their 4.5–5.5 V range. Check the controller guarantees at least 2 V high and at most 0.8 V low under load. The ±8 mA drive specification applies to logic signals. Supply the servos separately from the outputs and provide a common reference.
- Fit 100 nF at VCC. Tie OE low for always-enabled operation. If outputs must remain high impedance through reset, pull OE up to VCC and use a suitable 5 V tolerant control path. Define every data input during reset, including unused channels. Check for ringing at the servo end of the actual cable before choosing any source damping.
- The 74HC245D,653 has gull-wing leads in wide SOIC-20. The requested 74HC245BQ,115 is DHVQFN-20. Leave its optional exposed pad 21 floating or ground it per Nexperia. Drive DIR high for A to B and OE low to enable. Check HC input thresholds before using 3.3 V logic with a 5 V supply.
- TCAN330GDCNR has silent and shutdown inputs. TCAN332DCNR leaves pins 5 and 8 unconnected. THVD8000DDFR uses OOK on a differential line. Follow TI's coupling and filtering examples for power-line communication.

## Power layout

| Part | Package | Connection to check |
|---|---|---|
| DRV8876PWPR | PWP0016A | Ground pad 17, PGND 9 and GND 15. Use 22 nF from CPH to CPL and 100 nF from VCP to VM. The 3.5 A rating is peak. |
| TPS1HB16AQPWPRQ1 | PWP0016M | **Pad 17 is the only VBB input.** Join VOUT pins 6–8 with copper. Leave pins 9–13 and 15 open. The A variant has a programmable 4.4–22 A current limit. This threshold does not establish a continuous current rating. |
| LMR16006YDDCR | DDC | 600 mA, 2.1 MHz Y option. Place the bootstrap capacitor between CB and SW and keep the external catch diode loop short. |
| AOZ1282CI | SOT-23-6 | 1.2 A, 450 kHz. Fit the bootstrap capacitor from BST to LX and provide an external catch diode. Define EN and observe the datasheet input-current limit. |

Both PWP patterns use 3.4 × 5 mm copper. Mask openings are 3.3 × 3.3 mm for the DRV and 2.78 × 3.37 mm for the TPS. The library uses four paste windows covering approximately 64% of each opening, an adaptation of the KiCad pattern. TI illustrates a full opening. Review the stencil with the assembler. Add thermal vias and plane connections on the PCB according to the particular net, board stack and dissipation. Neither footprint predrills vias.

In diodes_moje, SSC54 selects Vishay SSC54-E3/57T, a 40 V, 5 A SMC rectifier. Check reverse voltage including transients and thermal derating. It cannot cover the full 60 V input range of the LMR16006. BZX585-B3V6,115 is Nexperia's 3.6 V ±2% SOD-523 Zener. Check its I–V curve at the real clamp current. Pad 1 is the cathode on both devices.

## Sensors and optical axis

The eight TI TMAG5173-Q1 order codes are separate symbols. Each shows its factory 7-bit I²C address and programmable magnetic ranges. Ground both pins 2 and 3. The second range is programmable for XY together and Z separately.

| Factory option | Address | ±40 / ±80 mT | ±133 / ±266 mT |
|---|---|---|---|
| A | 0x35 | TMAG5173A1QDBVRQ1 | TMAG5173A2QDBVRQ1 |
| B | 0x22 | TMAG5173B1QDBVRQ1 | TMAG5173B2QDBVRQ1 |
| C | 0x78 | TMAG5173C1QDBVRQ1 | TMAG5173C2QDBVRQ1 |
| D | 0x44 | TMAG5173D1QDBVRQ1 | TMAG5173D2QDBVRQ1 |

The first range in each column is the reset default. Typical 16-bit sensitivities are 844 / 425 and 263 / 132 LSB/mT respectively. Same-letter parts share an address at startup. Plan isolation or separate buses if needed. The C option uses a reserved I²C address in the 10-bit prefix range. Check controller and driver support before layout.

- LSM6DSV16XTR exposes the auxiliary bus and Qvar functions. Select unused-pin connections by interface mode. LIS2MDLTR requires 220 nF at C1 to GND close to pins 5 and 6. Ground LPS22HHTR pin 3 and protect the pressure port from coating and mechanical obstruction.
- VSMB2943SLX01 is in LED_moje and VEMD2023SLX01 is in sensors_moje. The 940 nm pair uses Vishay drawing 6.544-5410.02-4. Two 0.9 × 1.2 mm lands are 3.3 mm apart. At zero rotation the lens faces local +Y, downward in the PCB editor top view. The viewing axis is about 1.15 mm above the board. Pad 1 at negative X is K, pad 2 is A. Rotate one by 180° for facing devices. Check the optical path and mounting tolerances with samples.

## Purchasing and verification

All 27 have a DigiKey or Mouser order code. 25 have an exact JLCPCB match. A1 has LCSC C33649677, with JLCPCB assembly availability unconfirmed. C1 also has no confirmed JLCPCB code. Check JLCPCB stock before release, particularly A2 and D2. The catalog keeps the full manufacturer suffix even for the short SSC54 symbol.

KiCad 10.0.8 exported the [19 representative layouts](IC-packages.png) together to STEP. The test board passed DRC at 0.125 mm copper clearance. The default 0.20 mm rule flagged fine-pitch spacing, with approximately 0.129 mm between the closest LPS22HH pads. Check your fabricator’s process and board rules. The library does not override project clearances.

[Contact measurements](IC-contacts.csv) compare 180 nominal STEP contact sections 0.01 mm above the seating plane with copper rectangles in local PCB coordinates. Non-contact body sections are excluded. This checks centers and bounding-box overlap. It cannot establish pin function, solder quality or worst-case fit. The models combine KiCad packages and simplified parametric solids. Markings, formed leads, optical features and body profiles are approximate. Use the linked manufacturer drawings for tolerance stacks. No physical or electrical qualification has been performed.
