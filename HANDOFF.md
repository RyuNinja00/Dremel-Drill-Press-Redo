# Resume here · Concept 02 hybrid

**Current checkpoint · December 3, 2026 · fit study awaiting the first measurements.** The owner chose to develop the hybrid. The active model, source and review material are at the repository root. [Concept 01](Concepts/01/README.md) is the independent replacement-head fallback. Its lever, return springs, 90 mm rail spacing and tool bands are obsolete for the hybrid.

## Resume in this order

1. Check [the A–M measurement record](Review/Hybrid-observations.csv) and [remaining base and vise measurements](Review/Measure-first.csv) for new readings. At this checkpoint no physical measurements of the press or vise have been reported. Blank means unknown. Never copy a model dimension into a measured field.
2. Start with page 1 of [Hybrid-measurements.pdf](Review/Hybrid-measurements.pdf). Obtain the underside, both side windows and the neck with a scale in the same plane. Record A–F, especially cup diameter, taper, continuous contact band, rear neck, wrench access and the depth rod. Check whether the clamp bears on solid plastic. If it spans a flexible opening, stop and reconsider the existing neck attachment. Do not drill the cup.
3. Check stock play independently at the column, cup and tool nose with the tool disconnected. Record whether the stock spring returns the installed tool throughout the stroke. Compare with the factory adjustments below. If the column socket moves or the tool flexes inside the cup, the proposed side guides alone cannot fix that motion.
4. Record G–M on page 2, including clear upper and lower bands, the handle and hand sweep, depth-stop side, usable stroke and column diameter. Verify clearance to the cable, tray, LED, work and vise. Weigh the actual moving blocks and hardware. Check available return force at the cup against added gravity and drag before deciding on materials.
5. Update [parameters](Source/parameters.json) and examine the hard-coded interfaces in [build.py](Source/build.py). Follow [rebuild instructions](README.md#rebuilding). Check the CAD, pose tests, analytical screens and viewer together. Do not overwrite the archive snapshots. Record measurement provenance, changed values and newly unresolved issues here.

## Owner decisions

- Vertical drilling only. Reduce side-to-side movement and minimize teardown. Reuse the original Dremel 220-01 base, column, factory head, height clamp, handle, rack, spring, depth mechanism, tool cup and nose nut with the 4300-5/40 and its removable LED. Keep the spring housing closed.
- Owner has two 350 mm MGN9H rails with their original blocks installed and spare 2020 aluminum extrusion. Plan one block per rail. Keep both rails uncut. Do not cut the uprights until actual mounting bands are established.
- Keep the ARTYMASTER mini vise removable and rotatable. Manual centering with easy-to-read markings only. No self-centering mechanism. XY is an optional space study, disabled by default. The direct assembly must stand alone.
- Keep Concept 01 recoverable. Its [original checkpoint](https://github.com/RyuNinja00/Dremel-Drill-Press-Redo/tree/2113c931bb250a926c0963b7b136cd8a0757059b) and both original ZIPs are preserved.

## How the hybrid is meant to work

The stock guide defines the plunge. Two bridges carry the 2020s and side rails. A three-piece shoe on the cup drives a crossbar through a pin in a horizontal slot. The two side pads limit lateral swing. The slot provides motion clearance and does not center the tool. The rigid dual-rail carriage still needs mutual alignment. The preview synchronizes the moving groups ideally and cannot predict binding, spring force or stiffness.

| Working assumption | Value and consequence |
|---|---|
| Cup and ram | 62 mm cup OD, 32 mm height, 49 mm ram offset. These are proxies. Check [under the cup](Review/Under.png) and [the coupling](Review/Coupling.png). The current shoe bore has 0.4 mm diametral clearance before clamp closure. |
| Guide spacing | 156 mm between rail centers. Uprights span Z65–415. Bridges occupy Z77–101 and Z319–343. Throat 110 mm and main tube Ø25.4 × 385 mm are unverified. |
| Coupling | 6 mm pin, 6.4 mm slot height. Allow 0.4 mm potential vertical lost motion. Pad gap 0.10 mm per side gives 0.20 mm total nominal lateral freedom before flex. No precision target has been demonstrated. |
| Alignment | At 0.1° mismatch over 50 mm, drift is 0.087 mm. At 0.15° it exceeds the assumed side gap when aligned at rest. See [alignment budget](Review/Alignment-budget.csv). |
| Return | 122.86 cm³ of modeled custom moving structure. Assumed masses yield 159–417 g additional load, 1.56–4.09 N before drag. The example 1 N drag is illustrative. See [return budget](Review/Return-budget.csv). Actual spring reserve is unknown. |
| Vise | Direct stack 20 mm. XY adds 24 mm and assumes the complete head and guides can rise 24 mm. An opening change of 30 mm needs 15 mm manual correction. [Printable scales](Review/Vise-Centering-Guide.pdf) and [rotation screen](Review/Index-clearance.csv). |

## Verification and open work

Both STEP files reopened as valid individual solids, 60 direct and 62 with XY. The 60-piece GLB validated without errors or warnings. The preview was exercised with the stock overlay, coupling, underside, full stroke, vise, XY and reset. The [17 sampled poses](Review/Overlap-checks.csv) include 11 direct strokes at 5 mm increments. Intended pointer contact begins after 43 mm. At 90° the screw conflicts with the modeled column. Compare 270° for the same jaw orientation with knob forward. The 72-position plan screen checks only the screw and knob against the column. Continuous rotation is unverified.

Resolve clamp closure, pin support, wear-pad retention, adjustment, end stops, fasteners, rail alignment, guard and hand clearance, and loaded return. The vise still needs hub retention, retractable indexing, a separate brake, guide registration and confirmed base mounting. Static STEP and editable CadQuery source are provided. There is no native Fusion history or tested fabrication release.

## What is known, and from where

| Item | Value or finding | Evidence and caveat |
|---|---|---|
| Stock adjustments | Four set screws 9E, height lever 7, two angle locks | [US manual](Research/Manuals/US-220-2016.pdf), figure 16 on page 6 and text on page 10. Avoid overtightening. |
| Stock mounting | Four 5/16 inch bench bolts. The separate workholding example uses 5/16-18 carriage bolts, 1½ or 2 inches long | Same manual pp. 9 and 11, figure 19. These are hardware examples, not measured slot geometry. |
| Stock depth | 50 mm maximum listed | [Dremel regional product data](https://www.dremel.com/ap/en/p/dremel-workstation-26150220aa). Confirm actual stock stroke. |
| Replacement parts | Legacy holder 2610928607, pinion 2610930418. Other sheet lists holder 2615294224, pinion 2615294207 | [69 references by drawing](Research/Parts-by-document.csv). See [legacy p. 10](Research/Manuals/Legacy-220.pdf) and [220-01 sheet](Research/Manuals/220-01-parts.pdf). Do not mix callout numbers or assume compatibility. |
| Vise base | 101.60 × 57.15 × 30.48 mm from 4 × 2.25 × 1.2 inches | [Owner-supplied product art](References/Vise). Approximate, excludes removable pins and handle. |
| Vise opening and slots | 62.99 mm maximum opening, modeled as 63. Slots about 59.94 × 6.10 mm. The 36.58 mm spacing interpretation is unconfirmed. | Listing labels 2.48, 2.36, 0.24 and 1.44 inches. Verify against actual unit. |
| Rail and block | Nominal 9 mm rail, 20 × 39.9 mm block, 10 mm assembled height, 15 × 16 mm screw grid | Study uses M3 positions, 20 mm rail pitch along the rail and 12.5 mm end offset. Measure actual hole distances and screw engagement. |
| Older research | [18 community projects](Research/Start-here.html), [Sparber anti-rotation solution](https://rick.sparber.org/DDPF.pdf) | Community downloads were not retrieved. The 38 mm square plate with M3 on 30 mm centers in Research/CAD is for [ManniAT’s adapter](https://www.thingiverse.com/thing:6827217), unrelated to the factory pattern. No complete factory CAD located. |


The [Lowe’s viewer](https://www.lowes.com/pd/Dremel-Rotary-Tool-Drill-Press-Workstation/1238685) provided 48 spin photos, not measured geometry. [Close-up of the cup](https://mobileimages.lowes.com/productimages/b230f1b0-62a3-49b3-a541-16060b9d1808/46959254_28.jpg). Use the external photos only to identify features.
