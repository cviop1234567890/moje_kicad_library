# Selecting an 8 MHz crystal

The three parts use fundamental mode, 12 pF load capacitance and a 3.2 × 2.5 mm package. Pins 1 and 3 connect to the oscillator. Ground the lid at pins 2 and 4. All three cover −40 to +85 °C. For the ordering codes, drawings and sourcing links see [crystals_moje.csv](crystals_moje.csv).

| MPN | Source | ESR max | Initial tolerance | Stability | Pad W × H (mm) | Center spacing X × Y (mm) |
|---|---|---:|---:|---:|---:|---:|
| CF4008M00012001 | JLCPCB C7294546 | 250 Ω | ±10 ppm | ±20 ppm | 1.4 × 1.2 | 2.2 × 1.7 |
| ECS-80-12-33-JGN-TR | Mouser 520-80-12-33-JGN-TR, JLCPCB C2442665 | 400 Ω | ±20 ppm | ±30 ppm | 1.3 × 1.1 | 2.3 × 1.8 |
| 0132M4-8.000F12DTNLK | DigiKey Marketplace 4309-0132M4-8.000F12DTNLKCS-ND | 200 Ω | ±10 ppm | ±20 ppm | 1.3 × 1.2 | 2.3 × 1.7 |

All three copper envelopes measure 3.6 × 2.9 mm. The footprints retain the manufacturer-specific pad sizes and center spacings. If replacing a fitted part, compare the actual lands, mask and paste with the terminal drawing.

- ECS has 1.6 times the original maximum ESR. Check startup margin at supply and temperature extremes, oscillator drive against the 100 µW limit and the system frequency budget. Verify the effective load including board and pin capacitances.
- HCI is the closer electrical match. The exact SKU listing specifies 0.60 mm maximum height. The model conservatively uses the 0.80 mm family envelope. Verify the suffix-specific drawing, drive limit and shunt capacitance with HCI before release. No JLCPCB code was confirmed for this suffix.

## Placement check

![Six components with local STEP models on the placement test board](Parts-2.4.png)

Top row from left to right

- U1 is the TI LP5907MFX-3.3/NOPB in DBV. Provide headroom above 3.3 V and 1 µF ceramic capacitors at IN and OUT. EN has an internal pull-down. Pin 4 has no internal connection.
- L1 is the TDK 100 nH power inductor. The 8 A thermal rating uses a 40 °C rise. The 14 A saturation rating uses a 30% inductance drop.
- L2 is the Sunltech 330 nH ceramic RF inductor. Its 50 mA marking is the rated current. DCR can reach 7 Ω.

Bottom row from left to right shows Huaxin, ECS and HCI. The test board checks mechanical placement only. Oscillator operation and regulator performance require circuit validation.

The crystal symbols and land patterns adapt KiCad Device Crystal_GND24 and Crystal SMD 3225. The DBV package reuses the supplied KiCad SOT-23-5 model. The 0402 lands use KiCad Inductor_SMD. The two inductors and three crystals use simplified local STEP models with nominal terminals. See [license](LICENSE.md).
