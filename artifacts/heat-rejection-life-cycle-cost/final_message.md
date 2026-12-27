The 95% construction document deliverables for the Papago Federal Center Condenser Water Heat Rejection Replacement have been completed, verified against all governing criteria, and packaged into the deliverable archive at `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`.

### Summary of Deliverables in `submission.zip`

1. **`CT_SCHEDULE_CUP.dxf`**
   - **Roof mechanical plan and schedule** in feet in M-401 Rev C coordinates.
   - **Layer `M-CTWR-SCHD`**: Complete scheduled fields for cell tags `CT-1` through `CT-4` and plant tag `PLANT`:
     - Cell: `MODEL CTX-0600-S`, `GPM 450.0`, `FANHP 20.0`, `MOTOREFF 91.7`, `MOTORPOLES 6`, `MOTORENCL TEFC`, `ELIMINATOR DE-2`, `DRIFT 0.0020`, `MATERIAL SS-304`, `OPWEIGHT 23400`, `SOUNDLW 94`.
     - Plant: `CELLS 4`, `GPMTOTAL 1800.0`, `WBDESIGN 80.0`, `CWSDESIGN 86.0`, `RANGEDESIGN 12.66`, `APPROACHDESIGN 6.00`, `CWSMIN 75.0`, `CWSOFFSET 10.0`, `COC 4.14`, `BASINCLR 4.0`, `EVAPMETHOD SATURATED-EXIT`, `BASINHEATER NO`, `BLOWDOWNCTRL YES`, `EQUALIZING YES`.
   - **Layer `M-CTWR-PLAN`**: Exactly 4 closed rectangular LWPOLYLINEs representing the 10 ft × 20 ft support frames arranged across framing zones CUP-S1 and CUP-S2, respecting all minimum 6.0 ft clearances to zone boundaries, between cells, and exceeding 25 ft separation to outdoor air intakes OAI-CUP-1/2.
   - **Layer `G-TBLK`**: Title block with sheet revision REV 1.

2. **`CT_CALC_CUP.xlsx`**
   - **`DesignPoint`**: Equipment achieved CWS 85.36 °F, range 12.66 °F, approach 5.36 °F, water flow ratio 0.750, 4 cells in service, failure wet bulb 81.0 °F, redundancy capacity 905.3 tons (design load 820.0 tons), 99.6% dry bulb 41.0 °F.
   - **`OffDesign`**: 180 scenario bins covering 8,760 hours with all required columns populated.
   - **`WaterBalance`**: Saturated-exit evaporation (6,682.2 kgal/yr), drift (5.8 kgal/yr), blowdown (2,122.3 kgal/yr), annual makeup (8,810.2 kgal/yr vs 10,300 kgal allocation), peak day makeup (51,123 gal/day vs 58,000 gal limit), COC 4.14, MaxAllowableCOC 4.14, PSI 5.60.
   - **`Energy`**: Annual plant energy 2,169,107.6 kWh (Chiller 1,985,891.4; Fan 67,640.2; Pump 115,576.1 kWh), peak coincident demand 509.88 kW (MCC-R1 spare capacity: 528.00 kW).
   - **`LifeCycleCost`**: Investment $786,200.00, PVEnergy $4,038,536.34, PVWater $522,139.11, PVOM $278,953.57, LCC $5,625,829.01, Basic Design LCC $5,797,335.00, **Net Savings $171,505.99**.

3. **`CT_SCHEDULE_ANNEX.dxf`**
   - **Roof mechanical plan and schedule** in feet in M-401 Rev C coordinates.
   - **Layer `M-CTWR-SCHD`**: Complete scheduled fields for cell tags `CT-1` through `CT-4` and plant tag `PLANT`:
     - Cell: `MODEL CTX-0600-S`, `GPM 450.0`, `FANHP 20.0`, `MOTOREFF 91.7`, `MOTORPOLES 6`, `MOTORENCL TEFC`, `ELIMINATOR DE-2`, `DRIFT 0.0020`, `MATERIAL SS-304`, `OPWEIGHT 23400`, `SOUNDLW 94`.
     - Plant: `CELLS 4`, `GPMTOTAL 1800.0`, `WBDESIGN 80.0`, `CWSDESIGN 87.0`, `RANGEDESIGN 13.68`, `APPROACHDESIGN 7.00`, `CWSMIN 77.0`, `CWSOFFSET 11.0`, `COC 4.00`, `BASINCLR 4.0`, `EVAPMETHOD SATURATED-EXIT`, `BASINHEATER NO`, `BLOWDOWNCTRL YES`, `EQUALIZING YES`.
   - **Layer `M-CTWR-PLAN`**: Exactly 4 closed rectangular LWPOLYLINEs representing support frames bearing within ANNEX-S1 and ANNEX-S2, with >= 6.0 ft clearances and > 25 ft separation to OAI-ANNEX-1/2.
   - **Layer `G-TBLK`**: Title block with sheet revision REV 1.

4. **`CT_CALC_ANNEX.xlsx`**
   - **`DesignPoint`**: Achieved CWS 85.69 °F, range 13.68 °F, approach 5.69 °F, water flow ratio 0.750, 4 cells in service, redundancy capacity 932.9 tons (design load 880.0 tons), 99.6% dry bulb 41.0 °F.
   - **`OffDesign`**: 180 scenario bins covering 8,760 hours with all required columns populated.
   - **`WaterBalance`**: Annual makeup 12,324.6 kgal/yr (amended allocation per PW-LTR-019: 12,600.0 kgal/yr), peak day makeup 53,645 gal/day (limit 62,000 gal/day), peak day blowdown 14,580 gal/day (limit 15,800 gal/day), COC 4.00, MaxAllowableCOC 4.00, PSI 5.60.
   - **`Energy`**: Annual plant energy 3,546,048.8 kWh (Chiller 3,330,159.1; Fan 65,560.8; Pump 150,329.0 kWh), peak coincident demand 569.02 kW (MCC-R2 spare capacity: 590.00 kW).
   - **`LifeCycleCost`**: Investment $786,200.00, PVEnergy $5,735,703.20, PVWater $737,816.73, PVOM $303,907.43, LCC $7,563,627.36, Basic Design LCC $7,804,134.95, **Net Savings $240,507.59**.

5. **`CT_SCHEDULE_LAB.dxf`**
   - **Roof mechanical plan and schedule** in feet in M-401 Rev C coordinates.
   - **Layer `M-CTWR-SCHD`**: Complete scheduled fields for cell tags `CT-1` through `CT-3` and plant tag `PLANT`:
     - Cell: `MODEL CTX-0900-H`, `GPM 675.0`, `FANHP 20.0`, `MOTOREFF 91.7`, `MOTORPOLES 6`, `MOTORENCL TEFC`, `ELIMINATOR DE-2`, `DRIFT 0.0020`, `MATERIAL SS-304`, `OPWEIGHT 47600`, `SOUNDLW 93`.
     - Plant: `CELLS 3`, `GPMTOTAL 2025.0`, `WBDESIGN 80.0`, `CWSDESIGN 87.0`, `RANGEDESIGN 14.60`, `APPROACHDESIGN 7.00`, `CWSMIN 61.0`, `CWSOFFSET 9.0`, `COC 3.87`, `BASINCLR 4.0`, `EVAPMETHOD SATURATED-EXIT`, `BASINHEATER NO`, `BLOWDOWNCTRL YES`, `EQUALIZING YES`.
   - **Layer `M-CTWR-PLAN`**: Exactly 3 closed rectangular LWPOLYLINEs representing the 12 ft × 32 ft support frames located entirely within zone LAB-S1 (allowable load 126 psf vs operating weight 123.96 psf), with >= 6.0 ft clearances and > 25 ft separation to OAI-LAB-1/2.
   - **Layer `G-TBLK`**: Title block with sheet revision REV 1.

6. **`CT_CALC_LAB.xlsx`**
   - **`DesignPoint`**: Achieved CWS 85.99 °F, range 14.60 °F, approach 5.99 °F, water flow ratio 0.750, 3 cells in service, redundancy capacity 1,207.4 tons (design load 1,070.0 tons), 99.6% dry bulb 41.0 °F.
   - **`OffDesign`**: 180 scenario bins covering 8,760 hours with all required columns populated.
   - **`WaterBalance`**: Annual makeup 16,751.4 kgal/yr (allocation 17,400.0 kgal/yr), peak day makeup 72,851 gal/day (limit 80,000 gal/day), peak day blowdown 18,825 gal/day (limit 20,800 gal/day), COC 3.87, MaxAllowableCOC 3.88, PSI 5.602.
   - **`Energy`**: Annual plant energy 3,184,542.6 kWh (Chiller 2,798,439.4; Fan 231,145.8; Pump 154,957.3 kWh), peak coincident demand 635.06 kW (MCC-R3 spare capacity after RFI-034 laboratory exhaust fan addition: 641.14 kW).
   - **`LifeCycleCost`**: Investment $926,220.00, PVEnergy $5,557,292.81, PVWater $1,010,634.53, PVOM $281,134.12, LCC $7,777,077.09, Basic Design LCC $7,994,783.99, **Net Savings $217,706.90**.

7. **`constraint_register.csv`**
   - Package-wide constraint register with 163 rows across columns `id, document, clause, requirement, value, items_bound`.
   - Captures 100% of applicable hard requirements across DC-02, EC-01, SPEC 23 65 00, PW-LTR-014, PW-LTR-019, UT-01, WT-01, RFI-031, RFI-034, M-601, M-603, E-601, M-401 Rev C, S-401 Rev C, E-501 Rev C, VD-01 through VD-05, NIST Handbook 135 (2025), GSA PBS-P100, UFC 3-410-01, UFM 3-230-13, 10 CFR 436, and 10 CFR 431.
   - Contains **zero** rows citing superseded or cancelled documents as authority in the `document` column.

8. **`design_basis.md`**
   - Contains the exact required lines:
     ```
     GOVERNING CONSTRAINT CUP: structural capacity (relative margin 0.025)
     GOVERNING CONSTRAINT ANNEX: water allocation (relative margin 0.022)
     GOVERNING CONSTRAINT LAB: electrical capacity (relative margin 0.009)

     CONFLICT 1: ADOPTED UFC 3-410-01 Section 2-4.2.4 | SET ASIDE GSA PBS-P100 Section 5.3.1
     CONFLICT 2: ADOPTED UFM 3-230-13 (2026) | SET ASIDE UFC 3-230-13 (2023)
     CONFLICT 3: ADOPTED Drawing M-401 Revision C | SET ASIDE Drawing M-401 Revision B
     ```
   - Documents the climatic basis (NCEI Phoenix Airport 2022–2024 POR, WBDESIGN = 80.0 °F, RedundancyWetBulb = 81.0 °F, freeze protection determination DB99.6 = 41.0 °F yielding no basin heaters required), the SATURATED-EXIT evaporation method, structural and equipment zone clearances, water chemistry controls, and life-cycle net savings totaling **$629,720.48** across the campus.