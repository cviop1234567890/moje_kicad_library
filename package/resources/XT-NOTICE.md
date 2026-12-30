## Supplier fields

The TME part field follows TME’s catalog symbols. For PCB connectors, confirm the solder-tail length before ordering if protrusion matters. TME lists the standard vertical XT60 connectors for cable use. Their solder cups pass through the stock KiCad holes. Check support for insertion and extraction forces.

DigiKey part is empty where no compatible part could be confirmed. The SparkFun pair also sold by Mouser is an unverified alternative. Its revised drawing omits solder-terminal pitch.
https://forum.digikey.com/t/why-sparkfun-10474-xt60-connector-measurements-differ-from-the-drawing/64516

When updating existing schematics, use Tools → Update Symbols from Library and select the new fields. Review custom field settings before applying.

## Credits and changes

Footprints are from the KiCad project and KiCad library contributors, Connector_AMASS.pretty, distributed with KiCad 10.0.8.
https://gitlab.com/kicad/libraries/kicad-footprints/-/tree/master/Connector_AMASS.pretty

All eight original patterns retain their pad and graphical geometry. Updates cover the file format, descriptions, links and STEP paths. Six additional variants ending in _AMASS use revised holes, with wider anchor pads on PW models. The default XT30UPB footprints use 1.90 mm drills. XT30PW uses 1.90 mm drills and 1.20 mm anchor holes. XT60PW uses 2.90 mm drills and 0.80 × 1.90 mm anchor slots. Use an unsuffixed footprint from PCM_connectors_moje for stock geometry with a local model. Use the KiCad stock footprint field to locate the upstream library entry.

The XT60-M and XT60-F STEP files are unchanged KiCad library models renamed to match the family names.
https://gitlab.com/kicad/libraries/kicad-packages3D/-/tree/master/Connector_AMASS.3dshapes

Upstream blob IDs

- AMASS_XT60-F_1x02_P7.2mm_Vertical.step  92b26b55d79a3407bc1a8c5786c5ef6d63370310
- AMASS_XT60-M_1x02_P7.2mm_Vertical.step  92d6f20d91945d5c8bdcf903e9b10be963f19f3d

The other six STEP models and eight symbols were generated for this library. Interior details, contact construction, corner radii and cosmetic features are simplified. The two vertical XT60 STEP widths are 15.9 mm, compared with KiCad F.Fab at 15.5 mm and the newer AMASS drawing at 16.0 mm. XT30UPB body depth is 5.6 mm in the models and 5.2 mm on F.Fab. The XT30PW mating faces differ by 0.05 mm from F.Fab. Retain appropriate clearance for tolerances, cables and removal. Check the supplier revision, plated-hole tolerances, slot fabrication, polarity, and mechanical support before fabrication. 

The collection is distributed under CC BY-SA 4.0 with the KiCad libraries exception. See LICENSE.md for terms and the link to the full license.
