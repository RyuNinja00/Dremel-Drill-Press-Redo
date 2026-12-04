> Archived Concept 01. See the [active hybrid handoff](../../HANDOFF.md) for current decisions.

# Dremel 220-01 vertical press • Concept 01

**[Start with the handoff](HANDOFF.md)** · [Record measurements](Review/Measure-first.csv) · [Parts plan](Review/Parts-plan.csv) · [Research index](../../Research/Start-here.html)

![Vertical press with twin guides, handle and indexed vise](Review/Assembly.png)

[Download the original concept package](../../Archives/Dremel-220-Concept-01.zip) or [original research kit](../../Archives/Dremel-220-01-Design-Kit.zip). For the current project use the files in this repository. Download [Preview.html](Preview.html) as a raw file and open it locally. The original Dremel-Preview.html is identical to Preview.html.


**Layout review only.** Keep the stock press assembled while measuring. Hold off on ordering parts, cutting extrusion, machining, printing load-bearing parts or operating this design.

## Start here

1. Extract the whole ZIP. Open Preview.html in a WebGL-enabled browser. All assets are local. Drag to orbit and scroll to zoom. Choose Vise or Overhead, hide the head, then compare 90° and 270°. Reset returns to the direct mount.
2. Open CAD/Direct-mount.step in your CAD system. It contains 53 named solids at rest. CAD/XY-space-study.step has 55 including two optional space reservations. The STEP files are static snapshots. In Fusion the editable parameters stay in the supplied Python source. There is no native Fusion timeline or joint solver.
3. Review/Measure-first.csv records the working assumptions and where to measure. Complete priority 1 first. Photographs with a ruler in the same plane are useful for base slots and curved interfaces. No teardown is needed for this first pass.
4. Review/Parts-plan.csv is an inventory and open-issues list. The review folder also contains the centering scale PDF, browser screenshots, and collision results.

## Coordinates and assumptions

All lengths are mm. Table surface Z = 0. The spindle projects to X = Y = 0. Positive Y points toward the column. At 0° the knob faces right, at 90° rearward, at 180° left and at 270° forward. A pivot at the spindle projection allows rotation about a selected workpiece center. An offset XY stage moves that pivot away from the spindle. Return both axes to zero to recover the centered arrangement.

The two 350 mm rails with one block each, spare 2020, 4300-5/40, stock 220-01 and ARTYMASTER vise are the hardware inputs. The vise outline, maximum opening and slot dimensions are nominal conversions of the supplied product art. Confirm whether the 1.44 inch dimension actually denotes center spacing. The 9 mm rails use simplified rectangular profiles, nominal 20 × 39.9 × 10 block envelopes and a provisional 15 × 16 mounting grid. Verify both rail ends and screw thread engagement.

All other dimensions are provisional. The assumed column is 25.4 mm in diameter, 110 mm behind the spindle. The support socket and diagonal table slots illustrate the interface only. The modeled 90 mm rail spacing and 350 mm uprights avoid cutting either rail. The two split bridges preserve the option of storing the factory head intact. Verify removal path, tube stiffness, clamp load and anti-rotation before detailing the bridges. Real extrusion slots, brackets and rail fasteners may differ.

## Moving head

A right-hand slotted lever drives a roller attached to the backplate. At the assumed 32 mm horizontal distance between pivot and follower the center travels from 40.61 mm radius through 32 mm and out again over a 50 mm plunge. The arm swings about 76 degrees. The slot centerline spans radii 25–49 mm. The preview computes the arm angle at each position. The gold cylinders reserve return spring space and extend with the carriage. At rest the study allows 137 mm between the anchor faces, increasing to 187 mm at full plunge. Those are space allowances only.

The cylinder for the 4300 is deliberately generic. Actual housing sections, LED ring, shaft lock, air vents, cord, brush access and axial retention require measurement. No collar should be made from this geometry. Resolve tool retention, pivot support, roller and pin retention, mechanical end stops, return forces, bracket fastening and column torque before considering a powered prototype. Plunge is capped at 50 mm in this study. A longer stroke would require new checks. The modeled 98 mm tip height and 55 mm sample top give first contact at 43 mm and 7 mm of simulated penetration at full stroke.

## Manual vise and rotary stage

A 6 mm receiver, 8 mm rotor and 6 mm carrier add 20 mm before the vise. Four carrier slots permit nominal ±16.75 mm travel with 5.5 mm effective followers. A 63 mm jaw range needs 31.5 mm of total correction, leaving limited margin for actual hardware. The fixed jaw moves left by half the increase in jaw opening. The preview combines the two hand adjustments to show the centered result. There is no self-centering drive.

The carrier has a 0.5 mm tick pitch for each 1 mm of opening. The rotor carries its index mark. The fixed jaw has a center-zero pattern along its top as a concept for a removable marked strip. Leave the actual vise unmodified. Center the work along the other axis by matching edge readings. Recalibrate with different pads or contacts. For irregular parts use a marked target. The separate PDF has printable scales.

The vise is intended to stay on its removable slotted carrier. The four locks are placeholders. The final slide needs a straight guide, calibrated zero, clamp hardware, and repeatable registration after removal. The 24 holes provide 15° indexing. Only the engaged pin is shown. A retractable pin, captive center bearing, independent rotation lock, base attachment and through-drill protection remain to design. The hollow center alone does not guarantee drill clearance. The XY option adds two 12 mm space envelopes with ±15 mm display travel and assumes the tower can be raised 24 mm. Its guides, locks and drives are pending a height check. Omit both layers for the standard build.

## Verification limits

Both STEP exports were read back in CadQuery and checked for valid individual solids and count. Review/Overlap-checks.csv records pairwise solid intersections in eight sampled configurations. Empty lists mean no positive-volume intersection above the test threshold in that pose. Contact without overlap, preload, misalignment, strength, cable routing, fasteners and continuous sweeps are outside the test. At full stroke the pointer enters the sample as intended. At 90° the vise screw intersects the assumed column. Avoid sweeping through the rear position. To reach 180° from 0°, try the forward arc via 270° in the preview.

Review/Index-clearance.csv checks 24 angles at three openings against the column using conservative rectangular plan envelopes for the screw and knob. Negative results flag interference and do not measure actual penetration depth. The browser repeats that screen with your selected offsets. It cannot certify physical clearance. The preview screenshot in Conflict.png illustrates the problem. The spring envelopes were moved forward 3 mm after an initial interference check. No physical fit, stiffness, repeatability or load tests have taken place.

## Rebuild

Use Python 3.12 and CadQuery 2.7.0. From the extracted folder run these commands in a separate Python environment.

    python -m pip install cadquery==2.7.0
    python Source/build.py
    python Source/check.py
    python Source/sweep.py

Edit Source/parameters.json in millimeters first. Save a copy of this release before regenerating outputs. The scripts replace both STEP files, preview and CSV checks. Screenshots and written notes remain static. Feature details still live in build.py. This is a parameterized study within the current layout, not an automatic redesign for arbitrary input sizes. The check cases assume 50 mm travel, 63 mm maximum opening and 15 mm XY offset. Update test cases when changing those limits. Browser visualization uses the included Three.js r128 under its accompanying MIT license.

## References

- [Dremel 220-01](https://www.dremel.com/us/en/p/220-01-26150220aa)
- [Factory illustrations and mounting instructions](https://www.dremel.com/storage/en-us/220-01-27507-original%24pdf-246675-en-us.pdf)
- [R. G. Sparber's alternative anti-rotation modification](https://rick.sparber.org/DDPF.pdf)
- ARTYMASTER listing images supplied with the project. No manufacturer CAD was used.

## Optional review tools

From the project root, install Playwright with `python -m pip install playwright` and `python -m playwright install chromium`. Run `python Tools/preview_test.py` to exercise the local preview and refresh the four screenshots under Review. The paper scales can be regenerated with ReportLab by running `python ../Tools/centering_guide.py` from inside Review. The original assembled ZIP downloads remain unchanged.
