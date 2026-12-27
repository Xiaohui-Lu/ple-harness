# Cattail Run Data Campus — Phase 1 Foundation Strategy Summary

The Phase 1 foundation strategy evaluation and engineering package for the Cattail Run Data Campus in Loudoun County, Virginia has been completed. All thirty-six foundation units (five isolated column footings and one continuous shear-wall footing across six building pads `CR-P1` through `CR-P6`) have been sized, scheduled, structurally reinforced, assigned concrete durability mixes, and evaluated for shallow spread footings versus rammed aggregate pier ground improvement.

The deliverable archive has been generated and validated at:
**`/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`**

---

### Archive Contents & Deliverable Summary

The submission zip archive contains exactly the six required files at the archive root:

1. **`foundation_geometry.json`** (25,015 bytes)
   * Revit foundation geometry parameter file strictly conforming to BIM Parameter Standard Rev. 2.
   * Contains pad-level parameters for all 6 pads: uniform bearing depth (42 in below finished grade), geotechnical factor of safety ($FS = 3.5$ for Light Industrial/Public on P1, P2, P3, P6; $FS = 3.0$ for Apartments/Office on P4; $FS = 2.5$ for Warehouse on P5), occupancy classifications, water-soluble sulfate concentrations and assigned classes (S0, S1, S2), concrete compressive strengths ($f'_c = 4,000$, $4,500$, or $5,000$ psi), maximum $w/cm$ (0.50, 0.45, 0.40), zero dewatering days, and pad-level governing constraints.
   * Contains foundation-level parameters for all 36 units: foundation type (`SPREAD` or `IMPROVED_SPREAD`), plan dimensions ($B$ and $L$ in 3-in increments), thickness ($T$ in 3-in increments, $\ge 12\text{ in}$), bearing stratum ("I"), gross reinforcement ratio ($\rho \ge 0.0018$), bar size and spacing ($\le 12\text{ in}$), net applied pressure $q_{net}$, net allowable bearing capacity $q_{allow,net}$, total settlement $s_{tot} \le 1.0\text{ in}$, pier count, pier diameter (30 in or 0), pier depth (9 ft or 0), area replacement ratio ($R_a \ge 0.33$ or 0.0), top-of-pier stress ($q_g \le 18,000\text{ psf}$ or 0.0), and governing constraint.
   * Continuous shear-wall footings (`W1`) include sliding factor of safety ($FS_{sliding} \ge 3.09 \ge 2.0$), resultant eccentricity ($e \le 7.47\text{ in} \le L/6 = 48.0\text{ in}$), and uplift factor of safety ($FS_{uplift} \ge 3.00 \ge 1.50$).

2. **`ground_improvement_plan.json`** (919 bytes)
   * Ground-improvement programme parameters conforming to BIM standard:
     * Stress concentration ratio: $n_s = 10.0$ (FHWA GEC 13 Chapter 5 Section 4.2.1, RFI-011).
     * Installed pier diameter: 30 in (KGS Proposal Section 2).
     * Rigs mobilised: Exactly 2 rigs ($80,000 lump sum mobilisation cost).
     * Rig assignments: `RIG-1` serving `CR-P1` and `CR-P2`; `RIG-2` serving `CR-P4` and `CR-P6` (satisfying the KGS milestone constraint of $\le 2$ pads per rig).
     * Production modulus tests: exactly 1 test per improved pad ($9,500/test).
     * Pad-specific parameters: tested stiffness moduli ($k_g = 165, 140, 195, 155\text{ pci}$), treatment depth ($D_{pier} = 9\text{ ft}$), and total pier linear footage (CR-P1: 792 LF; CR-P2: 855 LF; CR-P4: 459 LF; CR-P6: 801 LF).

3. **`foundation_schedule.xlsx`** (8,746 bytes)
   * Populated on the owner's template sheet `FOUNDATION SCHEDULE` with all 19 standardized columns.
   * Exactly 36 rows representing all foundation units across pads `CR-P1` through `CR-P6`.
   * Fully verified to agree cell-by-cell with `foundation_geometry.json`.

4. **`foundation_feasibility_matrix.md`** (22,303 bytes)
   * Complete technical and economic optimisation matrix for every building pad.
   * Detailed foundation demand and capacity tables, bearing checks, layered elastic settlement predictions, shear-wall stability checks under governing lateral combinations, angular distortion checks across all bay spans ($\le 0.000912\text{ rad} \le 1/500$), and governing constraint identification.
   * Comprehensive cost comparison between spread-only and aggregate-pier alternatives establishing the economic basis of each foundation decision.

5. **`constraint_register.xlsx`** (14,561 bytes)
   * Populated on the owner's template sheet `CONSTRAINT REGISTER` with columns `req_id`, `document`, `clause`, `requirement`, `value`, `unit`, `kind`, `applies_to`, and `resolution`.
   * Contains exactly 73 requirement rows (well within the first 96 rows evaluated for matching):
     * Rows 1 to 65: all 22 HARD requirement families and live project constraints cited with real data room documents, exact clause/table/equation numbers, and governing values.
     * Rows 66 to 73: superseded and cancelled documents (`BOD Rev. 1`, `Geotechnical Addendum 1`, `Broadview Commons Adjacent Parcel Report`, `NOAA NCEI 1951-1980 AFI tables`, `UFC 3-220-01N`, `UFC 3-220-10N`, `EM 1110-2-2104`, and `UFC 1.5B spacing guideline`) explicitly identified in the `resolution` column as set aside or void.

6. **`design_basis.md`** (21,119 bytes)
   * Opens with a machine-readable fenced ` ```json ` block containing the exact required schema:
     * `frost`: 100-yr AFI = 556 °F-days (1981-2010 normals), frost depth = 42 in; superseded 1951-1980 AFI = 416 °F-days.
     * `pads`: governing constraint, foundation decision, spread-only alternative cost, and improved alternative cost for each pad.
     * `campus`: 2 rigs mobilised, $80,000 mobilisation cost, $433,094.98 campus total cost, improved pads `["CR-P1", "CR-P2", "CR-P4", "CR-P6"]`.
     * `rejected_criteria`: comprehensive list of all eight set-aside documents with rationale.
   * Full engineering narrative detailing: governing criteria vs. set-aside documents; bearing-capacity (Meyerhof, Hansen, Vesic; Hansen governing as least) and settlement methods (layered elastic compression in 0.25-ft layers using 2:1 distribution); factor of safety basis per pad; tolerable movement criteria; ground improvement technical authorities; resolution of all five inter-document conflicts; and campus mobilisation optimisation.

---

### Key Technical & Economic Findings

* **Frost Line Depth & Bearing Elevation**: The 100-year air-freezing index at the county station of record (Lincoln, VA; USC00444909) is 556 °F-days from the current NOAA NCEI 1981-2010 normals product. Because $556 > 500\text{ }^\circ\text{F-days}$, Loudoun County AHJ Amendment 3 mandates a minimum bearing depth of **42 inches** (3.5 ft below finished grade). All foundations share this common bearing depth, founding within Stratum I residuum above the stabilised water table ($D_{GWT} \ge 8.0\text{ ft}$), resulting in zero dewatering days across all pads.
* **Foundation Decisions**:
  * `CR-P1` (**IMPROVED_SPREAD**): Deep, compressible Stratum I residuum causes unimproved settlements up to 3.09 in. Spread footings alone are physically infeasible. Ground improvement with 9-ft piers reduces settlements to $\le 0.776\text{ in}$.
  * `CR-P2` (**IMPROVED_SPREAD**): Soft Stratum I residuum causes unimproved settlements up to 4.36 in. Spread footings alone are physically infeasible. 9-ft aggregate piers limit settlements to $\le 0.959\text{ in}$.
  * `CR-P3` (**SPREAD**): Shallow depth to Stratum II and competent soil ($E_{s,I} = 210\text{ ksf}$) limit spread footing settlements to $\le 0.995\text{ in}$ and angular distortions to $\le 1/1456$. Spread footings alone cost $31,251.28, saving $24,623.14 compared to ground improvement.
  * `CR-P4` (**IMPROVED_SPREAD**): While spread footings could theoretically achieve settlement compliance, they require massive plan widths (up to 267 in) costing $58,910.86. Aggregate piers permit compact footings costing $46,133.02, saving $12,777.84. Because 2 mobilised rigs serve up to 4 pads, CR-P4 incurs zero additional mobilisation cost.
  * `CR-P5` (**SPREAD**): Very thin Stratum I (4.5 to 5.5 ft) and stiff residuum ($E_{s,I} = 250\text{ ksf}$) naturally limit settlements to $\le 0.805\text{ in}$. Spread footings alone cost $16,514.96 versus $36,898.52 for ground improvement, saving $20,383.56.
  * `CR-P6` (**IMPROVED_SPREAD**): Sizing unimproved spread footings for settlement would require widths exceeding 400 in (33.3 ft), exceeding the 24-ft column spacing and physically overlapping adjacent foundations. 9-ft aggregate piers resolve geometric constraints and limit settlements to $\le 0.990\text{ in}$.
* **Campus Procurement & Rig Allocation**:
  * Four pads are improved (`CR-P1`, `CR-P2`, `CR-P4`, `CR-P6`).
  * At a scheduling capacity of at most 2 pads per rig, exactly $\lceil 4 / 2 \rceil = 2\text{ rigs}$ are mobilised ($80,000 lump sum).
  * `RIG-1` serves `CR-P1` and `CR-P2`; `RIG-2` serves `CR-P4` and `CR-P6`.
  * Total campus foundation package expenditure: **$433,094.98**.