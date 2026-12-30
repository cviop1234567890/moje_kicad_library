# Power and analog selection notes

## Buck inductors

The value label pairs inductance with winding RMS current. The symbol also has separate Inductance, Irms, Isat, DCR max and Tolerance fields. Use the separate inductance for simulation or value-only BOM processing. SRN4018, SRN6045TA and SRN8040TA cover 1–100 µH across the collection. Valid choices depend on the converter and operating point.

For an ideal buck in continuous conduction, use D ≈ Vout / Vin and ΔIpp ≈ (Vin − Vout) D / (L fs). With triangular ripple, Ipk ≈ Iout + ΔIpp / 2 and Irms ≈ √(Iout² + ΔIpp² / 12). Check high input voltage, minimum inductance under load, minimum switching frequency and transient current limit. Review the vendor definitions of temperature rise and saturation. Estimate winding loss from Irms² × DCR at the actual temperature, then add core loss.

**Example.** A 5 A output with 1.5 A peak-to-peak ripple gives about 5.02 A RMS and 5.75 A peak. The SRN8040TA-6R8M has 5.1 A RMS and 5.6 A saturation ratings. The peak already exceeds its saturation rating. The 4.7 µH version has higher ratings but would increase ripple in the same converter. Recalculate before substituting.

## Diodes by circuit role

| Use | Starting points in diodes_moje | What to verify |
|---|---|---|
| Asynchronous buck freewheel path | SS14, SS34, SS54, B340A, B360A, B540C, B560C | Check peak inductor current and average diode current ≈ Iout × (1 − D). Include reverse voltage, ringing, hot leakage and PCB thermal resistance. Keep the high di/dt loop short. |
| Series reverse-polarity protection | B140, B240A, B340A, B540C | Allow for full-load voltage drop, dissipation and input capacitor inrush. Check backfeed paths. |
| Small-signal steering and input clamping | BAT54S, BAV99, BAV199 | Use series impedance to limit fault current. Check leakage at temperature, input capacitance and the receiving rail’s ability to sink injected current even when unpowered. |
| Common-node steering | BAT54A, BAT54C | Pin 3 is the common anode on A and the common cathode on C. BAT54S has two series-connected junctions with the tap on pin 3. |
| Switching and rectification | 1N4148W/WS, BAV21W, ES1D, US1M, S1M | Check reverse recovery at the actual switching conditions. S1M is a standard-recovery low-frequency rectifier. |
| Gate or local shunt clamp | BZT52C3V3 through BZT52C24 | Check Zener current, knee, dynamic resistance and pulse energy. Leave margin to the protected device’s absolute maximum voltage. |
| Supply surge clamp | SMAJ and SMBJ, A and CA variants | Choose standoff for the highest normal supply. Check clamping voltage at the relevant pulse current and waveform plus layout overshoot. Coordinate with input current limiting and fusing for sustained faults. |
| Signal ESD | PESD5V0S1BA | Check working voltage, capacitance, ESD waveform and return path. Place near the entry point. |

**TVS example.** The listed SMBJ24A has 24 V standoff, 26.7–29.5 V breakdown and 38.9 V maximum clamp at 15.5 A on the specified 10/1000 µs pulse. It cannot guarantee a 36 V absolute maximum input stays within rating at that pulse. Its 600 W pulse rating does not apply to continuous dissipation. Use the exact manufacturer sheet when comparing parts with the same base name.

### Discussion sources

These threads informed the application choices. The catalog links device documentation for the numeric ratings.

- [All About Circuits • Choosing the right snubber diodes](https://forum.allaboutcircuits.com/threads/choosing-the-right-snubber-diodes.206497/) covers input clamp options and leakage.
- [Electrical Engineering Stack Exchange • Switching regulator overheating](https://electronics.stackexchange.com/questions/510852/switching-regulator-overheating) discusses the buck catch diode and layout.
- [Electrical Engineering Stack Exchange • Diodes and switching frequency](https://electronics.stackexchange.com/questions/108818/diodes-and-switching-frequency) discusses switching losses and diode speed.
- [DigiKey TechForum • Diodes](https://forum.digikey.com/t/diodes/12789) and [TVS diode](https://forum.digikey.com/t/tvs-diode/7740) provide context on diode types and transient protection.

## MOSFETs

The 9 N-channel and 8 P-channel symbols show Vds max, Ids, Vth, Ciss and Qg on separate lines. Additional properties include gate-voltage limits, Coss, Crss, capacitance test conditions, on-resistance by gate drive and the drain-current conditions. P-channel values follow signed data sheet conventions. The BSS138 entry leaves gate charge unspecified.

Vth is measured at low current. Choose RDS(on) at the available gate voltage and derate it for temperature. For gate-driver loading, use the charge curve for the actual VDS and ID. Approximate average driver current per device by Qg × fs. Ciss varies with bias. A 10 A data sheet entry assumes specific thermal conditions. Check junction temperature, safe operating area, input inrush and switching losses on the actual board.

## Op amps

- For general-purpose and single-supply circuits, compare LM358, LM324, MCP6002 and TLV9002.
- For low source impedance audio, compare NE5532 and OPA1612. For high impedance sources, consider TL072/074, OPA2134, OPA1642 or OPA1656 and check both voltage and current noise.
- For low bias and rail-to-rail designs, compare MCP6022, TLV9062, OPA2192 and OPA320. OPA333 is a zero-drift option.
- For faster signals, compare OPA356 and OPA810. Verify settling, capacitive load, noise gain and PCB layout. Full-power sine waves require slew rate above 2π f Vpeak.

Input stage identifies bipolar and field-effect types, including JFET and CMOS. RRIO and RRO describe rail coverage. Check common-mode range, output swing under load and bias current over temperature. Noise densities use the frequency shown in each field. For TL07x check the package and silicon revision before relying on extended supply ratings. Place the power unit on multi-unit symbols.
