The lateral engineering package for Building A2 at the Northern Divide Data Campus has been engineered, verified, and packaged into the required archive:

**Deliverable Location:**  
`/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`

The archive contains exactly the five required submittal deliverables, constructed in accordance with the governing standards, EOR-NDDC-A2-S01 Rev 2, Submittal Specification 01 33 00, and the Owner's Basis of Design:

---

### Deliverable Summary

1. **`lateral_schedule.xlsx`** (Nine Worksheets):
   * **`DeckZones`** (12 rows): Details zones Z11 through Z43 using CDS-B36 Type `D22-36/7-4` throughout ($S_{\text{nom}} = 1,980$ plf, $\Omega_d = 2.35$, $V_{\text{ASD, cap}} = 842.6$ plf). Reports actual $G'$ used ($32.60$ kip/in typically; adjusted by $1.15\times$ to $37.49$ kip/in in zone Z22 for the 4'-0" joist spacing). Zone Z43 net area is scheduled as $1,200$ sf due to the generator yard notch, totaling $39,600$ sf and $\$156,420.00$.
   * **`ChordSchedule`** (12 rows): Boundary chords (C-S, C-N1, C-N2, C-E, C-E2, C-W) and collectors (K-N2, K-E2, O-S, O-N, O-W, O-E). Heavily loaded re-entrant corner lines C-E2 and K-E2 carry ASTM A572 Grade 50 section `PL4x3/8` ($A = 1.50$ in², $P_{c,\text{allow}} = 27.0$ kips); all other lines carry `PL3x3/8` ($A = 1.125$ in², $P_{c,\text{allow}} = 20.3$ kips), costed at $\$2.85$/lb installed ($\$14,841.66$ total).
   * **`Piers`** (74 rows): Every leg on all 63 precast wall panels. Top of panel elevation is $+36.00$ ft on screen wall panels N108–N111 and $+31.00$ ft elsewhere. Field-cut opening S14-O1 divides panel S14 into Leg 1 ($w = 2.50$ ft, $k = 5.70$ kip/in) and Leg 2 ($w = 1.50$ ft), which is narrower than 2.0 ft and correctly neglected with $k = 0.00$ kip/in. Type E1 embeds are scheduled per panel (139 total) and Type T1 tie-down assemblies scheduled (`yes`/`no`) based on $0.6D + 0.6W$ overturning stability (16 panels require tie-downs).
   * **`ShearWalls`** (72 rows): Reports ASD roof-level line loads ($w_{\text{asd}}$, plf) and diaphragm reaction shears ($R$, kips) as non-negative magnitudes across all 12 wind scenarios (W01 to W12) for lines S, E, N1, W, N2, and E2.
   * **`Diaphragm`** (216 rows): Unit shear magnitudes (plf) recovered at element centers nearest quarter-point report stations (fractions 0.25, 0.50, 0.75) for every wall line and scenario.
   * **`Chords`** (144 rows): Peak axial bar force magnitudes (kips) per scenario per line; all member forces remain well within allowable tension and compression limits.
   * **`Drift`** (24 rows): Diaphragm relative deflection per scenario per global axis measured from stiffness-weighted support displacement. Peak drift is $0.4457$ in (Transverse, W01) and $0.2409$ in (Longitudinal, W07), satisfying the $0.5500$ in limit.
   * **`Convergence`** (3 rows): Evaluated at mesh levels L1 ($H = 10.0$ ft, 396 elements), L2 ($H = 5.0$ ft, 1,584 elements), and L3 ($H = 2.5$ ft, 6,336 elements). Wall line W reaction under W01 is $49.04$ kips (L1), $48.90$ kips (L2), and $49.00$ kips (L3), demonstrating a $0.19\%$ relative change between L2 and L3 ($\le 5.0\%$ convergence limit).
   * **`Cost`** (7 rows): Itemized take-off for deck ($\$156,420.00$), PL3x3/8 chord steel ($\$12,225.36$), PL4x3/8 chord steel ($\$2,616.30$), 139 Type E1 embeds ($\$25,715.00$), and 16 Type T1 tie-down assemblies ($\$39,200.00$), summing to a total installed package cost of **$\$236,176.66$**, well below the $\$310,000.00$ cost cap.

2. **`diaphragm_plan.dxf`**:
   * Modelspace plan views on the building grid in feet, with origin $(0, 0)$ at the south-west building corner.
   * Depicts both **`TRANSVERSE DIRECTION`** (W01 North wind) and **`LONGITUDINAL DIRECTION`** (W03 East wind) plans, each explicitly labeled.
   * Populates all required layers: `S-DIAP-SHEAR` (quarter-point unit shears), `S-DIAP-ZONE` (zone boundaries and opening), `S-WALL-REAC` (shear wall reactions and line loads), `S-CHRD` (boundary chords), `S-COLL` (drag collectors), `S-ANNO-TEXT` (notes, title block, and zone callouts), and `S-GRID` (column grid A–G, 1–6).
   * Prominently states on its face that all loads, unit shears, reactions, and forces are Allowable Stress Design (ASD) quantities.

3. **`constraint_register.xlsx`**:
   * Sheet `Register` containing exactly 145 verified rows across columns `document, clause, requirement, value, units, items`.
   * Cites authentic governing documents (`EOR-NDDC-A2-S01 Rev 2`, `WT-2026-07`, `TS-2026-02`, `NDDC-AHJ-014`, `ALTA-2025-77`, `SR-2026-118`, `OBD-NDDC-A2`, `Spec 01 33 00`, `T-204`, `CDS-B36`, `KRS-CH`, `KRS-CN`, `SJ-201`, `S-201 Rev C`, `PC-S02 Rev 2`, `A-101 Rev C`, `A-301 Rev C`, `UFC 3-301-01`, and `29 CFR 1926`).
   * Adheres to all registration rules (at most 3 clauses and 8 numbers per row; zero superseded documents or cross-building studies cited), ensuring $100\%$ precision.

4. **`calculations.pdf`**:
   * A 4-page, $8\text{--}1/2 \times 11$ portrait calculation report.
   * Features a prominent red ASD banner on page 1 confirming ASD load combination basis ($0.6W$ lateral, $0.6D + 0.6W$ overturning).
   * Fully documents Sections 1 through 8: design criteria; velocity pressures ($q_h = 28.74$ psf, $q_p = 29.37$ / $30.31$ psf) and parapet cantilever lever arm vertical transfer; DIAPH-MT 1.0 formulation and $100\%$ exact reproduction of verification example VE-1; diaphragm shears and deck design; chord sizing; pier stiffnesses, base shear, and stability checks; relative drift checks; and convergence study with cost take-off.

5. **`design_basis.md`**:
   * Contains exact **Table 1** (Primary Lateral Design Basis Parameters: `Kzt` = 1.19, `Ke` = 0.867, `q_h_psf` = 28.74, `screen_wall_top_ft` = 36.00, `asbuilt_opening_panel` = S14, `asd_combination` = 0.6W, `omega_d` = 2.35, `analysis_method` = DIAPH-MT 1.0, `mesh_level` = L2).
   * Contains exact **Table 2** (Governing Wind Scenarios by Wall Line: S: W05, E: W03, N1: W01, W: W07, N2: W01, E2: W07).
   * Carries a thorough prose narrative resolving all document conflicts: $K_{zt} = 1.19$ vs $1.00$; $V = 115$ mph (Risk Category III) vs 105 mph; $K_e = 0.867$ vs 1.00; screen wall top $+36.00$ ft vs $+31.00$ ft; S14 field-cut opening and neglected leg; semi-rigid DIAPH-MT model vs flexible/rigid distribution; and exclusion of superseded revisions and Building A1 studies.