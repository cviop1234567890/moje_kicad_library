# Digital shunt monitors • PCM_sensors_moje

Choose INA226 for I²C. For SPI, INA239 measures current, bus voltage, power and die temperature. INA229 also accumulates energy and charge and has finer shunt resolution. The voltage printed beside the ADC resolution on the schematic is the maximum measured bus voltage. All three use a separate **2.7–5.5 V VS supply** and an external shunt resistor.

| Datasheet | Interface | ADC | Bus | Shunt range | Shunt LSB | JLCPCB | Mouser | DigiKey |
|---|---|---|---|---|---|---|---|---|
| [INA226AIDGSR](https://www.ti.com/lit/ds/symlink/ina226.pdf) | I²C / SMBus | 16 bit | 0–36 V | ±81.92 mV | 2.5 µV | [C49851](https://jlcpcb.com/partdetail/TexasInstruments-INA226AIDGSR/C49851) | [595-INA226AIDGSR](https://eu.mouser.com/en/ProductDetail/Texas-Instruments/INA226AIDGSR?qs=tQG3bEuiOZD4quG3egR36g%3D%3D) | [296-29034-1-ND](https://www.digikey.com/en/products/detail/texas-instruments/INA226AIDGSR/2687118) |
| [INA239AIDGSR](https://www.ti.com/lit/ds/symlink/ina239.pdf) | SPI | 16 bit | 0–85 V | ±163.84 / ±40.96 mV | 5 / 1.25 µV | [C2876522](https://jlcpcb.com/partdetail/TexasInstruments-INA239AIDGSR/C2876522) | [595-INA239AIDGSR](https://eu.mouser.com/en/ProductDetail/Texas-Instruments/INA239AIDGSR?qs=DRkmTr78QASO8y6Kfjsnog%3D%3D) | [296-INA239AIDGSRCT-ND](https://www.digikey.com/en/products/detail/texas-instruments/INA239AIDGSR/15857275) |
| [INA229AIDGSR](https://www.ti.com/lit/ds/symlink/ina229.pdf) | SPI | 20 bit | 0–85 V | ±163.84 / ±40.96 mV | 312.5 / 78.125 nV | [C2846803](https://jlcpcb.com/partdetail/C2846803) | [595-INA229AIDGSR](https://eu.mouser.com/en/ProductDetail/Texas-Instruments/INA229AIDGSR?qs=eP2BKZSCXI5ILC1SU2n%2F2Q%3D%3D) | [296-INA229AIDGSRCT-ND](https://www.digikey.com/en/products/detail/texas-instruments/INA229AIDGSR/13636666) |

## Wiring and scaling

- Connect pins 10 (IN+) and 9 (IN−) with Kelvin traces directly to the shunt contacts. For positive high-side current, IN+ is upstream. Route VBUS separately to the node whose voltage should enter the power reading. Place 100 nF from VS to GND close to the IC.
- INA226 pins 1 and 2 are A1 and A0. Ground both for 7-bit address 0x40. Address choices extend through 0x4F. Provide pull-ups for SDA and SCL.
- On both SPI devices, pin 1 is active-low CS, pin 2 MOSI, pin 4 MISO and pin 5 SCLK. Pin 3 is open-drain ALERT on all three parts and requires a pull-up when used.
- At 5 A a 10 mΩ shunt produces 50 mV and dissipates 0.25 W. This fits the INA226 and the ±163.84 mV SPI range. The ±40.96 mV range would saturate. Allow margin for current peaks, shunt tolerance, heating and PCB dissipation. Program calibration for the actual resistance, ADC range and current LSB before reading current or power.

## Package verification

The shared TI DGS0010A footprint has ten gull-wing pads at 0.50 mm pitch. Copper is 1.45 × 0.30 mm with 4.40 mm between row centers per TI. The local model uses KiCad’s nominal 3 × 3 mm MSOP-10 geometry. Pin functions differ between I²C and SPI.

The top row shows [47 µF electrolytics](Electrolytics.md) at 16, 25 and 50 V. The lower row shows INA226, INA239 and INA229. The Panasonic D model is reused for 16 and 25 V. The E model uses an 8 × 6.2 mm nominal can. The stripe marks the negative side. The board verifies placement only. Confirm manufacturing tolerances against the drawings before production.

![KiCad render of six parts](Shunt-and-47uF.png)
