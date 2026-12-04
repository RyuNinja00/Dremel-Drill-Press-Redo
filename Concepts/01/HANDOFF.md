> Archived Concept 01. See the [active hybrid handoff](../../HANDOFF.md) for current decisions.

# Resume here · Dremel 220-01 conversion

**Checkpoint 01 · December 3, 2026 · awaiting first physical measurements**

Use this repository as the project record. Keep Concept 01 in [Archives](../../Archives) untouched. Work on the extracted tree. Read the [worksheet](Review/Measure-first.csv), [parameters](Source/parameters.json) and [build notes](README.md) before asking for dimensions. At this checkpoint **no physical measurements of the press or vise have been supplied**. The only owner-confirmed linear dimension is the length of each rail. Study values must never be copied into the measured column as observations.

## Decisions to preserve

- The goal is less side-to-side movement at the bit. Vertical drilling only. The owner does not use the tilt feature. Check play separately at the column, slide and tool holder before attributing all flex to one component.
- Reuse the 220-01 base and column, Dremel 4300-5/40 with pivot LED, two uncut 350 mm MGN9H rails with original blocks installed and available 2020 extrusion. The study uses one block per rail. Extrusion can be cut after fit is established.
- Minimal disassembly of the stock plastic head matters. The proposed independent lever lets the owner remove and store that head as a unit. Check how it comes off and how the new bridges clear the tube fittings before committing. No irreversible changes planned.
- Include the ARTYMASTER mini vise, removable from the base, with rotation for different jaw orientations. Keep centering manual. Use readable scales and repeatable registration. Do not add a self-centering mechanism. Keep XY optional and off by default. The direct mount must work by itself.
- A low-profile, rigid assembly takes priority over extra features. The current model uses a 50 mm stroke. Earlier ideas of 75–100 mm travel, longer XY travel and automatic centering are outside the current baseline.

## What is known, and from where

| Item | Value or finding | Evidence and caveat |
|---|---|---|
| Stock adjustments | Four set screws 9E, height lever 7, two angle locks | [US manual](../../Research/Manuals/US-220-2016.pdf), figure 16 on page 6 and text on page 10. Avoid overtightening. |
| Stock mounting | Four 5/16 inch bench bolts. The separate workholding example uses 5/16-18 carriage bolts, 1½ or 2 inches long | Same manual pp. 9 and 11, figure 19. These are hardware examples, not measured slot geometry. |
| Stock depth | 50 mm maximum listed | [Dremel regional product data](https://www.dremel.com/ap/en/p/dremel-workstation-26150220aa). The proposed lever also targets 50 mm. |
| Replacement parts | Legacy holder 2610928607, pinion 2610930418. Other sheet lists holder 2615294224, pinion 2615294207 | [69 references by drawing](../../Research/Parts-by-document.csv). See [legacy p. 10](../../Research/Manuals/Legacy-220.pdf) and [220-01 sheet](../../Research/Manuals/220-01-parts.pdf). Do not mix callout numbers or assume compatibility. |
| Vise base | 101.60 × 57.15 × 30.48 mm from 4 × 2.25 × 1.2 inches | [Owner-supplied product art](../../References/Vise). Approximate, excludes removable pins and handle. |
| Vise opening and slots | 62.99 mm maximum opening, modeled as 63. Slots about 59.94 × 6.10 mm. The 36.58 mm spacing interpretation is unconfirmed. | Listing labels 2.48, 2.36, 0.24 and 1.44 inches. Verify against actual unit. |
| Rail and block | Nominal 9 mm rail, 20 × 39.9 mm block, 10 mm assembled height, 15 × 16 mm screw grid | Study uses M3 positions, 20 mm rail pitch along the rail and 12.5 mm end offset. Measure actual hole distances and screw engagement. |
| Older research | [18 community projects](../../Research/Start-here.html), [Sparber anti-rotation solution](https://rick.sparber.org/DDPF.pdf) | Community downloads were not retrieved. The 38 mm square plate with M3 on 30 mm centers in Research/CAD is for [ManniAT’s adapter](https://www.thingiverse.com/thing:6827217), unrelated to the factory pattern. No complete factory CAD located. |

## First session after measurements arrive

1. Enter observations in the **Your value mm** column of [Measure-first.csv](Review/Measure-first.csv). Keep study values and mark the date, datum and measurement uncertainty in an added notes column. Request only missing priority 1 fields. Include front, side, rear, base underside, tool and vise photos with a scale if available.
2. Reconstruct the base before fixing head placement. Measure distance from the vertical spindle axis to the main tube's nearest surface, then add half the tube OD. This gives throat. Determine actual table limits and socket geometry relative to the spindle. Use the usable straight tube length for the two clamp locations.
3. Check the vise screw model early. Measure the distance from the inside fixed jaw face to the far end of the knob at zero and maximum opening. Record actual gap and knob thickness. The model assumes the knob translates with the moving jaw. With the assumed 16 mm knob thickness, closed overhang to knob center equals closed reach minus (base length minus jaw datum) minus 8 mm. Change the motion law if the measured reach difference disagrees with the opening.
4. Check both mount configurations against available height. Direct stack adds 20 mm. XY adds another 24 mm and moves the entire tower up 24 mm. Its top bridge then ends at Z = 380 mm, only 5 mm below the assumed 385 mm column top. Check top fittings and engagement. Do not cut the 2020 pieces yet.
5. Measure the actual 4300 shell at both proposed bands. Map ventilation, brushes, controls, nose shoulder, LED and cord. Replace the cylindrical proxy. Resolve positive tool retention, the column clamps, lever bearings and stops, roller retention, anchor geometry and spring sizing. Weigh the moving assembly before selecting springs.
6. Resolve guide and clamp details on the vise. The slots and four lock heads are layout geometry. Quick registration, fine adjustment, an independent rotor brake, captive hub, pin withdrawal and clearance below the drilling point are still open. Do not count the index pin as the brake.
7. Update [parameters](Source/parameters.json) and rebuild following [README](README.md#rebuild). Some values are hard-coded. Inspect Source/build.py, Source/template.html, Source/check.py and Source/sweep.py together before changing kinematics. Adjust the sample poses and regenerate screenshots. Record new results and commit them with updated observations. Keep the ZIP snapshots versioned separately.

## Equations and regression cases

- Coordinate origin is the spindle projection on the table. Rear is +Y. For a flat piece of width g the fixed gripping face is at −g/2 and moving face at +g/2. Slide center X = 16 − g/2. A 30 mm block requires 15 mm correction from closed. Calibrate the index with a known-width block. Use a marked target for irregular pieces. See [paper scales](Review/Vise-Centering-Guide.pdf).
- Rotor radius 69 mm, 24 index holes at 61 mm radius, 15° apart. Screened 24 stops at 5, 30 and 63 mm opening. [Index screen](Review/Index-clearance.csv) flags 90° at all three openings under the provisional dimensions. Use 270° for parallel jaw orientation with knob forward. Do not assume continuous rotation. An XY offset moves the pivot away from the spindle.
- [Eight solid checks](Review/Overlap-checks.csv) include two 90° conflicts and intended pointer contact with the sample at full plunge. The previously detected spring-to-backplate overlap was addressed by moving both envelopes 3 mm forward. Default exports reimported as 53 and 55 valid solids. The offline preview was tested with Chromium for angle, XY, gap, plunge and reset.
- A point height of 98 mm over a sample top at 55 mm gives contact at 43 mm. Lever pivot to follower horizontal separation is 32 mm. For a 50 mm stroke the follower radius runs from 40.61 through 32 to 40.61 mm. Spring space is 137 mm at rest and 187 mm at full stroke. These are layout checks, not load tests.
- The CAD is static STEP with parameterized CadQuery source. Native Fusion timelines, physical measurements, continuous collision analysis, loaded accuracy and safe powered operation remain unverified. Do not release fabrication files based on proxy geometry.
