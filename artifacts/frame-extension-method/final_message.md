# Method Package Deliverable Summary

The method package for the three-lift reinforced concrete frame extension over the occupied ground floor has been fully designed, simulated, checked against all governing project procedures and adopted criteria, and issued. The final submission archive is located at `/filesystem/field_eng__constructability_4d__blind/output/submission.zip`.

---

## 1. Summary of Deliverables

All six required deliverables have been generated in `/filesystem/field_eng__constructability_4d__blind/output/` and packaged into `submission.zip`:

| File | Location | Content & Key Metrics |
|---|---|---|
| `construction_sequence.csv` | `output/construction_sequence.csv` | **294 activities** covering all 42 zone-lifts across levels L2, L3, and L4. All issued durations and precedence logic are strictly maintained. Programme completes on **day 197**, comfortably inside the 250-day deadline. |
| `stability_check.csv` | `output/stability_check.csv` | **42 zone-lift stability checks** evaluating construction wind (12.0 psf) vs notional lateral force (0.02 of vertical load). All stages utilize `temporary_bracing` with `XB-1` cross-braces (8,000 to 12,000 lb capacity) achieving `verdict: pass` across all stages with at least a 25.8% capacity margin. |
| `occupancy_report.csv` | `output/occupancy_report.csv` | **42 zone-lift occupancy records** reporting exact occupied intervals, shoring intervals (`SHOR` start to `STRK` finish), total crane hours, and staged laydown units in 100% agreement with the master sequence. |
| `temporary_works.json` | `output/temporary_works.json` | Complete structural and temporary works engineering specification for all 42 zone-lifts, including `designer`, `drawing_reference`, and keyed objects for `shoring` (`SP-16`), `reshore` (`RS-16`), `scaffold` (`SF-3` and `SF-5`), `bracing`, and `crane` (`CP-C`). |
| `constraint_register.csv` | `output/constraint_register.csv` | **97 registered requirements** citing only in-force documents and verified clauses from TWP-09 Revision C, 29 CFR 1926.451, 29 CFR 1926.703, 29 CFR 1926.250, 29 CFR 1926.34, 29 CFR 1926.1408, and issued project catalogues. Superseded documents (Revision B, Revision A) and unrelated scopes (MS-14) are strictly excluded. |
| `method_note.md` | `output/method_note.md` | Detailed engineering method note (997 words) addressing document precedence, striking/reshoring method, governing zone constraints, safety margins, and CC BY 4.0 dataset attribution to LivingBIM (DOI 10.5281/zenodo.17934615). |
| `submission.zip` | `output/submission.zip` | Clean zip archive containing the six deliverable files above. |

---

## 2. Key Engineering Results & Governing Constraints

1. **Document Precedence & Scope Control:**
   * **TWP-09 Revision C** fully supersedes Revision B. All Revision C rules govern (250-day completion deadline, 3,600 sf shoring stock, 120 ft scaffold face, 8 gangs, 10 crane hours/shift, 8 ft reshoring centres, and 28-day full-strength age).
   * Activity list `activity_list.csv` governs over superseded baseline programme Revision A.
   * Facade replacement method statement MS-14 is an excluded separate scope and is omitted from the register.

2. **Striking and Reshoring Strategy:**
   * Slabs are struck at early-strike age: **7 days** for pump-placed mix `M40-PUMP` (Bands A–D) and **4 days** for crane-and-bucket mix `M50-HE` (Bands E–G).
   * Early striking is enabled by systematic reshoring using `RS-16` shore posts on an 8.0 ft by 8.0 ft grid (`reshore.posts = ceil(area / 64.0)`), retained until the slab reaches **28 days** full-strength age.
   * Reshoring is debited at 25% of zone area in compound yard stock accounting, freeing 75% of soffit shoring inventory for subsequent zone cycles.

3. **Zone-Specific Constraints & Loading:**
   * **Occupied Ground Floor (L2 Bands A–C):** Sustains continued ground-floor occupation. Shoring includes a +15.0 psf protective deck (total shoring gravity load 387.6 psf), and exterior access scaffold is upgraded to medium duty (1,000 lb/bay, 3 PL-95 planks).
   * **Crane-and-Bucket Zones (Bands E–G):** Carries 75.0 psf construction live load (total shoring load 397.6 psf). Scaffolds are heavy duty (1,750 lb/bay), requiring 5.0 ft wide `SF-5` frames with 5 PL-95 planks (47.5 in platform width, 7,500 lb capacity).
   * **Unoccupied Pump Zones (Bands A–D, Levels L3–L4 & L2 Band D):** Carries 50.0 psf live load (total shoring load 372.6 psf) and light duty scaffold (750 lb/bay, 2 PL-95 planks).
   * **Shoring Posts:** `SP-16` posts (rated capacity 6,000 lb, max extension 16.0 ft) comfortably reach the 13.84 ft required extension. Post spacing is 4.0 ft (load 5,961.6 lb) for 372.6 psf zones, and 3.5 ft (load 4,748.1 to 4,870.6 lb) for 387.6 and 397.6 psf zones.

4. **Means of Egress & Stair Cores:**
   * Zones `Z-A-N`, `Z-B-S`, and `Z-E-S` contain stair cores. Pursuant to 29 CFR 1926.34 and TWP-09 clause 7.3, exactly two means of egress remain open at all times; no more than one stair-core zone is shored on any day. All stair-core shoring windows (`SHOR` start to `STRK` finish) are strictly non-overlapping.

5. **Tower Crane Logistics & Power Line Safety:**
   * Standing position **CP-C** (x=98.0 ft, y=118.0 ft) reaches all building zones at working radii between 38.49 ft and 105.14 ft (rated capacities 38,000 lb to 10,030 lb), safely exceeding all zone picks including the heaviest column pick (13,674 lb in `Z-D-N` at 78.55 ft radius where rated capacity is 16,116 lb).
   * For the uninsulated 34.5 kV overhead distribution line at 155.0 ft distance, **Option 3** of 29 CFR 1926.1408 is enforced with Table A minimum clearance of 10.0 ft and a hard demarcated operating radius of 140.0 ft (below the 145.0 ft maximum encroachment limit).

6. **Site-Wide Resource Profiles (All Within Caps):**
   * **Programme Completion:** Day 197 / 250 days (53 days margin).
   * **Peak Crane Hours:** 9.78 / 10.0 hours/shift.
   * **Peak Active Gangs:** 6 / 8 gangs.
   * **Peak Shoring Yard Stock:** 3,577.7 / 3,600.0 sf.
   * **Peak Scaffold Face:** 105.0 / 120.0 ft.
   * **Peak Laydown Staging:** 13 / 16 units.
   * **Peak Concurrent Shored Stair Cores:** 1 / 1 zone.