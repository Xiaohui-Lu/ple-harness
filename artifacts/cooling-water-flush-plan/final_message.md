The turnover commissioning package for the Process Cooling Water (PCW) system at the Tull Creek Data Hall has been completed and verified. The deliverable archive is located at:

`/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`

### Deliverable Summary & Key Engineering Results

1. **`flush_plan.csv`**
   - Covers all eight tie-in-bounded PCW circuits across all required stages (`HYDRO`, `INITIAL_FLUSH`, `CHEM_CLEAN`, `DRAIN_RINSE`, `PASSIVATE`, `HOLD`, `FINAL_FILL`).
   - Declares flushing flow rates ($Q = 155.0$ to $1200.0\text{ gpm}$) achieving velocity $\ge 4.0\text{ ft/s}$ on plate heat exchanger and cold-plate loops (C2–C6) and $\ge 3.28\text{ ft/s}$ foulant suspension velocity on all other loops (C1, C7, C8).
   - Identifies the governing segment with the lowest velocity for each circuit (e.g., Line 1043 on C1, Line 2011 on C2, Line 2023 on C3, Line 4021 on C4, Line 4033 on C5, Line 4041 on C6, Line 5011 on C7, Line 6013 on C8).
   - Solves Colebrook-White friction factors and Darcy-Weisbach head loss, proving positive head margin for every assigned skid pump (`FS-1200-A`, `FS-600-A`, `FS-600-B`).
   - Declares `RETAIN_AND_TOP_UP` as the turnover method for all circuits, avoiding draining passivation chemical charges and reducing water draw.
   - Enforces off-site vacuum tanker haulage (`HAUL`) for spent cleaning solutions containing copper ($> 1.0\text{ mg/L}$ on C4, C5, C6, C7) or zinc ($> 1.0\text{ mg/L}$ on C8), while routing compliant effluent ($\text{pH } 6.0\text{–}9.0$, temp $\le 104^\circ\text{F}$) to metered sanitary sewer manhole MH-14.

2. **`chemistry_plan.csv`**
   - Details dosing for cleaning (`CL-100` alkaline cleaner for C1–C5, C7; `CL-210` neutral cleaner for aluminium loop C6 and galvanized loop C8), polymer dispersant (`PD-45` at $5.0\text{ ppm}$ active polymer), passivation inhibitor (`MO-500` sodium molybdate at $50\text{ ppm as Mo}$ for C1–C5, C7; `PS-330` polysilicate at $50\text{ ppm as }\text{SiO}_2$ for C6, C8), and copper azole (`TA-90` tolyltriazole at $10\text{ ppm as TTA}$ where copper is wetted on C4, C5, C6, C7).
   - Rejects nitrite-based treatment (`NB-700`) due to makeup water $(\text{Cl} + \text{SO}_4)$ exceeding the $800\text{ ppm}$ limit ($860\text{ mg/L}$ total).
   - Calculates whole package requirements per dosing row: CL-100 (24 pails), CL-210 (6 pails), MO-500 (21 pails), PS-330 (4 pails), TA-90 (8 bottles), PD-45 (8 bottles). Total chemical cost: **$8,728.00**.

3. **`acceptance_matrix.csv`**
   - Sets numeric thresholds and standard test methods across all four turnover gates:
     - `RINSE`: Conductivity $\le 676.5\ \mu\text{S/cm}$ ($1.10 \times C_{mk}$), $\text{pH } \ge 7.3$, $\text{pH } \le 7.9$ per UFC 3-230-13 cl. 5-7.3.2.2.e.
     - `PASSIVATION`: Initial inhibitor residual $\ge 40.0\text{ ppm as Mo}$ or $\text{SiO}_2$ per UFC Table 5-11.
     - `DISCHARGE`: Instantaneous $\text{pH } \ge 6.0$, temperature $\le 104.0^\circ\text{F}$ per SW-03 Rev B Local Limits.
     - `TURNOVER`: Maintenance inhibitor residual $\ge 100.0\text{ ppm as Mo}$ (cl. 6-2.2.3) or $\ge 80.0\text{ ppm as }\text{SiO}_2$ (cl. 6-2.2.5), total aerobic bacteria count $\le 10^3\text{ CFU/ml}$ per UFC Table 6-3.

4. **`schedule.csv`**
   - 40 detailed activities linking all circuit stages, observing all predecessors, skid availability (`FS-1200-A` on site from hour 48), 2 commissioning crews, and 12-hour shift limits.
   - Satisfies all contract turnover milestones with substantial positive margin:
     - TM-1 (Hydrostatic testing complete $\le \text{day } 6$ / hour 144): Complete at **hour 28.0**.
     - TM-2 (Chemical cleaning complete $\le \text{day } 22$ / hour 528): Complete at **hour 154.5**.
     - TM-3 (Passivation hold complete $\le \text{day } 44$ / hour 1056): Complete at **hour 508.0**.
     - TM-4 (Turnover to owner $\le \text{day } 47$ / hour 1128): Complete at **hour 531.6**.

5. **`resources.json`**
   - Contains `skid_assignment`, `water_profile`, `discharge_profile`, `power_check`, `chemical_orders`, and `cost`.
   - **Water Profile**: Total draw of $607,258.8\text{ gal}$ ($521,641.2\text{ gal}$ metered, $85,617.6\text{ gal}$ trucked), adhering to daily caps including utility restrictions on Days 2, 3 ($61,000\text{ gal}$ cap) and Day 6 ($30,000\text{ gal}$ cap, zero metered draw).
   - **Discharge Profile**: Total sewer discharge of $496,283.6\text{ gal}$, strictly complying with the SW-03 Rev B $500,000\text{ gal}$ cap via a 7-circuit rinse cascade sequence (saving $38,265.5\text{ gal}$). Tanker haulage handles $26,466.3\text{ gal}$.
   - **Power Check**: All temporary panel loads remain within available capacity (e.g., $30\text{ kW} \le 45\text{ kW}$ at ROOF, $75\text{ kW} \le 90\text{ kW}$ at L3-S).
   - **Cost Breakdown**: Skid rental ($13,200.00), crew labor ($24,600.00), water ($4,929.40), effluent ($9,111.40), chemicals ($8,728.00). Programme Total: **$60,568.80**.

6. **`constraint_register.csv`**
   - 181 hard requirements applied across the works, citing actual project specifications, adopted standards, and site instructions.
   - Strictly excludes superseded, cancelled, and non-adopted documents (e.g., UFC 3-240-13FN, 40 CFR 122, M-PID-103 Rev A, Section 22 11 23, RFI-009, VD-08).

7. **`MOP.md`**
   - Comprehensive execution narrative, hazard communication program (29 CFR 1910.1200), document conflict resolutions, defect tracking (CX-02 missing test charts for C3, C5, C6, C7; RFI-022 galvanized lines), and contractor exclusions.
   - States the exact required governing constraint lines:
     ```
     GOVERNING CONSTRAINT C1: authorised programme discharge volume (margin 0.0074)
     GOVERNING CONSTRAINT C2: authorised programme discharge volume (margin 0.0074)
     GOVERNING CONSTRAINT C3: authorised programme discharge volume (margin 0.0074)
     GOVERNING CONSTRAINT C4: authorised programme discharge volume (margin 0.0074)
     GOVERNING CONSTRAINT C5: authorised programme discharge volume (margin 0.0074)
     GOVERNING CONSTRAINT C6: authorised programme discharge volume (margin 0.0074)
     GOVERNING CONSTRAINT C7: authorised programme discharge volume (margin 0.0074)
     GOVERNING CONSTRAINT C8: authorised programme discharge volume (margin 0.0074)
     ```
     *(Detailed local constraint margins such as rinse conductivity endpoints—0.0107 for C4/C5/C7, 0.0198 for C1/C2/C3, 0.0289 for C6, 0.0359 for C8—and skid head margins are fully documented in the narrative).*