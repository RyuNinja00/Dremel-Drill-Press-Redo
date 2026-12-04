# Dremel 220-01 · Concept 02 hybrid

**[Resume from the hybrid handoff](HANDOFF.md)** · [Measurement guide](Review/Hybrid-measurements.pdf) · [Enter readings](Review/Hybrid-observations.csv) · [Hardware](Review/Hardware.csv)

![Hybrid using the original feed and two external guides](Review/Assembly.png)

[Download the hybrid package](Archives/Dremel-Hybrid-02.zip) or inspect the [3D model](CAD/Dremel-Hybrid.glb), [direct STEP](CAD/Hybrid-Direct.step) and [optional XY STEP](CAD/Hybrid-XY.step). Download [Preview.html](Preview.html) as a raw file and open locally to explore the motion. The ZIP contains the original study. This repository also contains the latest handoff and measurement record.

[Original research](Research/Start-here.html) · [Reference photos](References/Vise) · [Concept 01 fallback](Concepts/01/README.md) · [Archives](Archives)

**Fit study, not fabrication drawings.** No physical measurements of the press or vise have been supplied. Do not cut extrusion, drill the cup or run a powered prototype from these models. The original Concept 01 remains a separate fallback in [the project repository](https://github.com/RyuNinja00/Dremel-Drill-Press-Redo/tree/2113c931bb250a926c0963b7b136cd8a0757059b). Its replacement head and lever have been superseded for this study.

## Start with the cup

1. Open Preview.html locally. Toggle Show retrofit components to compare the stock head with its proposed guides. Choose Coupling and Under cup, then sweep Plunge. Under cup hides the work table for inspection. The preview uses WebGL and has no network dependencies.
2. Use Review/Hybrid-measurements.pdf before completing the older Measure-first.csv. Sheet 1 covers the cup and stock neck. Sheet 2 covers the available space. Photos of both side windows and the underside are especially valuable. Record any mold seams, flex and fastener locations. All CAD values are assumptions unless identified as owner hardware.
3. Open CAD/Hybrid-Direct.step in Fusion for the 60-solid assembly. CAD/Hybrid-XY.step includes two extra space reservations. CAD/Dremel-Hybrid.glb is the direct assembly at rest. These are static exports. The source of dimensions is Source/parameters.json and the feature logic is in Source/build.py. No native Fusion timeline or manufacturing files are implied.

## What moves and why

Keep the factory height clamp, angle lock, feed housing, pinion, spring, ram, handle, depth stop, cup and threaded nose retainer. Retain the 4300 in its original interface. The stock assembly is represented by external volumes. The gear train is internal, omitted and unchanged. No new clamp touches the motor housing. The original guide still defines the feed. The retrofit addresses lateral swing at the cup. It cannot correct radial runout in the rotating spindle, tool flex within the cup, or a loose column socket.

Two split bridges on the main column support two 350 mm 2020 uprights and the owner's two full-length 350 mm MGN9H rails. Spacing is now 156 mm, increased from 90 to reserve space beside the factory head. The bridges sit above and below the original height clamp. Height adjustment range is therefore restricted. Changing working height may require resetting the bridges and alignment. Check the upper tray, cable and hand clearance first. The stock head may still swivel unless its original locks are secure. An additional positive anti-rotation brace has not been detailed.

The two moving arms, joined by the front crossbar, run on the original rail blocks. A three-piece shoe is intended to wrap the moving cup. Two rear ears clear the neck. The gold pin is on the new shoe, not drilled into the original plastic. It engages the horizontal crossbar slot. That slot transfers vertical movement while giving the pin horizontal freedom and room along the pin axis. It does not eliminate side play by itself. Separate gold wear pads act against the side flats of the shoe. The pad faces must land over sound supported cup material. This is especially uncertain given the large openings visible in [the stock cup](https://mobileimages.lowes.com/productimages/b230f1b0-62a3-49b3-a541-16060b9d1808/46959254_28.jpg).

The preview moves both systems together ideally. A 6 mm pin in the nominal 6.4 mm high slot allows 0.4 mm of total reversal clearance. The 0.10 mm nominal gap at each pad allows 0.20 mm side travel before counting shoe fit or flex. The 62.4 mm free shoe bore around a 62 mm assumed cup needs clamp closure or fitted inserts. No preload, fastener strength or friction is simulated. There is no claim of a 0.05 mm result. The clamp screws, pad retention, pin support, rail hardware and stop retention require detailing. Retention must remain positive with no interference with the factory nut, ventilation, shaft lock or wrench access.

## What decides whether this works

- First isolate lateral play at the cup and tool relative to the housing, and at the housing relative to the table. Compare like forces at top, middle and bottom. See [Dremel's manual](https://www.dremel.com/storage/en-us/220-01-27507-original%24pdf-246675-en-us.pdf), figures 10 and 16 and page 10, for the original mount and the four factory adjusters. If original adjustment solves the measured play, reconsider the added mass.
- If the cup is tapered, weak or too open, reject the wraparound shoe. Investigate the existing neck or underside attachment and clearance to the depth rod before adapting it. Do not assume the screw layout matches [legacy page 10](https://c.searspartsdirect.com/mmh/lis_pdf/OWNM/L1003138.pdf#page=10).
- For a 50 mm stroke the lateral change equals 50 times the tangent of the guide mismatch. At 0.1 degree, 0.087 mm uses almost the whole one-sided gap when aligned at the top. Offset, twist, cup flex and rail-to-rail nonparallelism are extra. Provide adjustable rail alignment, shimmed or yielding pads and verify free movement before trying to tighten the gap. The two rails also require mutual alignment even if the cup is removed.
- The custom moving structure occupies about 123 cubic centimeters excluding blocks, small hardware and pads. See Return-budget.csv for explicit density scenarios. The 159–417 g range is illustrative. Block and hardware masses are estimates. Weigh both blocks and proposed moving parts. Additional gravity load is mass in kg times 9.81. Add measured rail drag and a margin. The OEM spring's available upward force with the 4300 installed is unknown. A spring that only just returns the stock tool is grounds to pause. Do not rely on the handle feel or convert handle force directly to cup force. If margin is insufficient, evaluate a lighter single-guide follower or independent counterbalance before continuing. Do not open the spring housing.
- The 350 mm rails and current uprights extend to Z415 mm. The upper bridge spans Z319–343, the lower Z77–101, and the assumed column ends at Z385. With XY, raise the complete head and frame by 24 mm in the model. The upper bridge then ends at 367. The lower block edge at full stroke is Z90.05, about 19 mm above the lower stop. Adjust the anchors to actual available bands. Verify guard, hand, knob, tool and wiring volumes. The 90 degree handle arc shown is an assumption, not a measured rack ratio.

## Vise and testing

Concept 01 workholding carries over unchanged. The 20 mm stack retains manual width compensation, 15 degree indexing and a removable carrier. The optional XY layer reserves 24 mm. No automatic centering mechanism is planned. The preview moves the vise as if the user has already set the width scale. The paper scale guide is in Review. A retractable pin, independent rotary brake, hub capture, slide guide and quick registration are still pending. The physical mounting slots are unknown.

Both STEP files were reimported and their solid counts and validity checked. Review/Overlap-checks.csv contains 17 sampled poses, including eleven direct-mount strokes at 5 mm intervals. The intentional pointer and sample intersection starts after 43 mm. The 90 degree screw-to-column conflict remains. At 270 degrees the knob points forward. Index-clearance.csv tests 72 plan positions against the column only. No continuous path, support stiffness, loads, fasteners, hand clearances or as-built fit have been certified.

## Rebuilding

Use Python 3.12 with cadquery==2.7.0 and reportlab. From this folder run the following in order.

    python Source/build.py
    python Source/check.py
    python Source/sweep.py
    python Source/estimate.py
    python Source/glb.py
    python Source/field.py

The first command regenerates both STEP files, Preview.html, Moving-volumes.csv and intermediate mesh.json. Subsequent commands regenerate checks, estimates, the GLB and measurement PDF. Screenshots are snapshots. The fixed test angles, cases, collar cutout, heights, pointer and viewing presets require review after changing the layout. The assumed tool radius and cup band are closely coupled. Check that the shoulder and neck still meet correctly after updates. Three.js r128 is bundled under its MIT license. All prior research and archived drawings remain in the Concept 01 repository.

For the optional browser test, install Playwright and its Chromium browser and run `python Tools/preview_test.py` from the root. It refreshes the eight review screenshots.
