The final 100 percent submittal package for Building 4410 Division 26 project specifications and electrical design basis has been prepared, verified, and packaged into `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip`.

---

### Deliverable Summary and Locations

The deliverable archive `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip` contains:

1. **`design_basis.xlsx`**: Electrical design basis workbook containing all 7 required sheets with column headers in row 1:
   - **`Sections`**: 6 delivered project specification sections with number, title, and design basis.
   - **`Feeders`**: 17 feeder and service runs from drawing E-601 Rev C, with routed lengths from coordination model `50_bim/BLDG4410-E_RevC.ifc`, number of sets, conductor sizes, raceway trade sizes, calculated line-to-line voltage drop percentage, and raceway fill percentage.
   - **`ShortCircuit`**: 11 switchboard, panelboard, and transfer switch buses, with nominal voltages, available short-circuit currents calculated per SCB-01 Rev 1 and UP-4410 Rev 2 (1000 kVA transformer, Z=5.75%, X/R=6.5), and specified equipment interrupting/withstand ratings.
   - **`Photometric`**: 36 interior spaces from the coordination model, detailing luminaire types, quantities, average maintained illuminance, minimum illuminance, uniformity ratio, and lighting power density.
   - **`StepLoad`**: 3-step engine-generator step-load sequence for GEN-1 (150 kW / 187.5 kVA, $X''_d = 0.12$), reporting load tags, step starting kVA, transient voltage dip percentage, and voltage recovery time.
   - **`Register`**: 58 hard governing requirements across SOW, OPR Rev B, IES-26 Rev 4, UFC criteria, CFR regulations, and design standards, with exact citations, governing values, and section cross-references.
   - **`Findings`**: 11 defects and discrepancies identified in furnished contract documents and design models, along with their engineering resolutions.

2. **`specs/`**: 6 complete Division 26 project specification sections delivered under this task order, edited and tailored from the August 2026 UFGS library in accordance with UFS 1-300-02, retaining the guide specification base text and formatting:
   - `specs/26 05 73.docx`: **POWER SYSTEM STUDIES** (UFGS 26 05 73, August 2023)
   - `specs/26 20 00.docx`: **INTERIOR DISTRIBUTION SYSTEM** (UFGS 26 20 00, May 2025, Change 2 - 02/26)
   - `specs/26 24 13.docx`: **SWITCHBOARDS** (UFGS 26 24 13, August 2021)
   - `specs/26 32 15.docx`: **ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES** (UFGS 26 32 15, February 2026)
   - `specs/26 36 23.docx`: **AUTOMATIC TRANSFER SWITCHES AND BY-PASS/ISOLATION SWITCH** (UFGS 26 36 23, February 2026)
   - `specs/26 51 00.docx`: **INTERIOR LIGHTING** (UFGS 26 51 00, May 2020, Change 2 - 11/21)

---

### Key Technical Results

#### 1. Feeder and Raceway Sizing (`Feeders`)
All feeders simultaneously satisfy allowable ampacity at 75 °C, raceway fill ($\le 40.0\%$), and voltage drop limits ($\le 2.0\%$ for emergency circuits per IES-26 4.7; $\le 3.0\%$ for general feeders):
- **MSB Service Entrance**: 251.5 ft routed length in six 4-inch PVC Schedule 40 ducts; sized with (6) sets of 4-#4/0 AWG Cu + 1-#4/0 EGC (allowable ampacity 1380 A vs. 1250 A load; voltage drop 1.48%; raceway fill 12.7%).
- **HM1**: 195.0 ft, (2) sets of 4-#2/0 AWG Cu in 3-inch RMC (ampacity 350 A vs. 310 A; VD 1.24%; fill 14.6%).
- **H1A**: 12.0 ft, 1 set of 4-#2/0 AWG Cu in 2.5-inch EMT (ampacity 175 A vs. 165 A; VD 0.08%; fill 18.7%).
- **H2A**: 91.0 ft, 1 set of 4-#1/0 AWG Cu in 2.5-inch EMT (ampacity 150 A vs. 150 A; VD 0.65%; fill 15.6%).
- **ATS-E**: 20.5 ft, 1 set of 4-#4/0 AWG Cu in 2.5-inch EMT (ampacity 230 A vs. 208 A; VD 0.12%; fill 27.3%).
- **HE1**: 16.5 ft, 1 set of 4-#3/0 AWG Cu in 2.5-inch EMT (ampacity 200 A vs. 185 A; VD 0.10%; fill 22.6%).
- **ATS-L**: 26.5 ft, 1 set of 4-#6 AWG Cu in 1.5-inch EMT (ampacity 65 A vs. 60 A; VD 0.27%; fill 14.5%).
- **T-1A**: 23.5 ft, 1 set of 4-#1/0 AWG Cu in 3-inch EMT (ampacity 150 A vs. 135 A; VD 0.15%; fill 10.3%).
- **LP1A**: 12.0 ft, (2) sets of 4-#2/0 AWG Cu in 3-inch EMT (ampacity 350 A vs. 312 A; VD 0.18%; fill 12.4%).
- **T-2A**: 19.5 ft, 1 set of 4-#3 AWG Cu in 2.5-inch EMT (ampacity 100 A vs. 90 A; VD 0.16%; fill 8.2%).
- **LP2A**: 12.0 ft, 1 set of 4-#4/0 AWG Cu in 2.5-inch EMT (ampacity 230 A vs. 208 A; VD 0.16%; fill 27.3%).
- **T-C1**: 55.5 ft, 1 set of 4-#6 AWG Cu in 2-inch EMT (ampacity 65 A vs. 54 A; VD 0.51%; fill 8.8%).
- **LC1**: 12.0 ft, 1 set of 4-#1 AWG Cu in 2-inch EMT (ampacity 130 A vs. 125 A; VD 0.20%; fill 22.9%).
- **T-E1**: 21.0 ft, 1 set of 4-#6 AWG Cu in 1.25-inch EMT (ampacity 65 A vs. 54 A; VD 0.19%; fill 19.7%).
- **LE1**: 10.0 ft, 1 set of 4-#1 AWG Cu in 1.5-inch EMT (ampacity 130 A vs. 125 A; VD 0.17%; fill 37.7%). Corrected from modelled 1.25-inch EMT which failed fill (51.3%).
- **GEN-ATSL**: 219.0 ft, 1 set of 4-#4 AWG Cu in 1.25-inch PVC Sch 40 (ampacity 85 A vs. 60 A; VD 1.45%; fill 26.7%).
- **GEN-ATSE**: 225.0 ft, 1 set of 4-#4/0 AWG Cu in 2.5-inch PVC Sch 40 (ampacity 230 A vs. 208 A; VD 1.32%; fill 34.0%).

#### 2. Short-Circuit Study and Equipment Ratings (`ShortCircuit`)
Computed per SCB-01 Rev 1 complex per-unit impedance method with UP-4410 Rev 2 data and motor contributions (4 × FLA arithmetically upstream at 480 V):
- **MSB (480 V)**: $I_{\text{sym}} = 16.48\text{ kA}$, motor contribution = $1.04\text{ kA}$, total available = $17.52\text{ kA}$ $\rightarrow$ **Specified rating: 18 kA**.
- **HM1 (480 V)**: $I_{\text{sym}} = 10.73\text{ kA}$, motor contribution = $0.73\text{ kA}$, total available = $11.46\text{ kA}$ $\rightarrow$ **Specified rating: 14 kA** (UFC 3-520-01 minimum).
- **H1A (480 V)**: Available = $15.57\text{ kA}$ $\rightarrow$ **Specified rating: 18 kA**.
- **H2A (480 V)**: Available = $10.54\text{ kA}$ $\rightarrow$ **Specified rating: 14 kA** (UFC 3-520-01 minimum).
- **ATS-E (480 V)**: $I_{\text{sym}} = 15.23\text{ kA}$, motor contribution = $0.31\text{ kA}$, total = $15.54\text{ kA}$ $\rightarrow$ **Specified rating: 18 kA**.
- **HE1 (480 V)**: $I_{\text{sym}} = 14.25\text{ kA}$, motor contribution = $0.31\text{ kA}$, total = $14.56\text{ kA}$ $\rightarrow$ **Specified rating: 18 kA**.
- **ATS-L (480 V)**: Available = $11.03\text{ kA}$ $\rightarrow$ **Specified rating: 14 kA** (UFC 3-520-01 minimum).
- **LP1A, LP2A, LC1, LE1 (208 V)**: Available fault currents range from $3.05\text{ kA}$ to $5.88\text{ kA}$ $\rightarrow$ **Specified ratings: 10 kA** (UFC 3-520-01 minimum).

#### 3. Photometric Analysis and LPD Compliance (`Photometric`)
Computed by direct inverse-square integration and interreflected flux transfer with 0.81 LLF on a 1-foot grid 2.5 ft above finished floor:
- Zonal lumen summation from LM-63 candela tables: L1 = 3800 lm (30 W), L2 = 2660 lm (21 W), L3 = 4560 lm (36 W), L4 = 1425 lm (14 W), L5 = 4940 lm (40 W).
- Corrected space layouts per PCB-01 Section 8: Room 102 (Open Office A, 24 luminaires, 29.9 fc avg, 2.59 uniformity), Room 116 (Communications, 6 luminaires, 30.9 fc avg, 1.96 uniformity), Room 140 (Training, 16 luminaires, 32.6 fc avg, 2.37 uniformity), Rooms 198 and 280 (Unit Storage, 12 luminaires each, 21.3 fc avg, 2.86 uniformity).
- All 36 spaces satisfy IES-26 11.6 illuminance and uniformity limits within the 10% margin of error.
- **Whole-Building Connected Interior LPD**: **0.2815 W/ft²**, satisfying the IES-26 11.7 whole-building ceiling of **0.285 W/ft²**.

#### 4. Generator Step-Load Sequence (`StepLoad`)
All 10 loads transferring to GEN-1 (187.5 kVA standby, $X''_d = 0.12$) are placed in the minimum compliant 3-step sequence satisfying IES-26 10.7 limits (voltage dip $\le 15.0\%$, recovery $\le 3.0\text{ s}$):
- **Step 1 (ATS-L Emergency System)**: `EGRESS-LTG, FIRE-ALARM, COMM-MNS, ELEV-CTRL` (40.0 kVA start; 0.0 kVA running carried; **2.50% voltage dip**; **0.80 s recovery**).
- **Step 2 (ATS-E Group 1)**: `AHU-1, CHWP-1, EF-1-4` (167.0 kVA start; 40.0 kVA running carried; **9.44% voltage dip**; **1.36 s recovery**).
- **Step 3 (ATS-E Group 2)**: `AHU-2, CHWP-2, RECEPT-HE1` (159.8 kVA start; 87.0 kVA running carried; **8.83% voltage dip**; **1.31 s recovery**).
- **Total Final Running Load**: **115.2 kW** (144.0 kVA at 0.8 PF), complying with the 150 kW generator rating.

#### 5. Findings and Document Corrections (`Findings`)
Recorded and resolved 11 specific defects:
1. `BLDG4410-E_RevC.ifc`: Feeder LE1 raceway trade size 1.25" overfilled (51.3%); corrected to 1.5" EMT (37.7% fill).
2. `BLDG4410-E_RevC.ifc`: Space 102 modelled with 18 troffers (22.6 fc avg vs. 30 fc target); corrected to 24 troffers (29.9 fc avg).
3. `BLDG4410-E_RevC.ifc`: Space 116 modelled with 4 fixtures (21.1 fc avg vs. 30 fc target); corrected to 6 fixtures (30.9 fc avg).
4. `BLDG4410-E_RevC.ifc`: Space 140 modelled with 30 troffers (60.2 fc avg, presentation dimming withdrawn by OPR Rev B 5.6); corrected to 16 troffers (32.6 fc avg).
5. `BLDG4410-E_RevC.ifc`: Spaces 198 and 280 modelled with 16 fixtures each (28.2 fc vs. 10 fc target), causing building LPD to exceed limit (0.294 W/ft²); corrected to 12 fixtures each, reducing building LPD to 0.2815 W/ft².
6. `E-601 Rev C`: Feeder LE1 annotated as 4-#6 Cu (65 A ampacity), violating 125 A design load; corrected to 4-#1 Cu (130 A ampacity).
7. `E-601 Rev C`: Feeder MSB annotated as 6 sets of 600 kcmil (2520 A ampacity for 1250 A load), violating FAR 11.002(a)(1)(ii) and driving fault current over 18 kA; corrected to 6 sets of 4-#4/0 Cu (1380 A ampacity), maintaining 18 kA switchboard rating.
8. `SCB-01 Rev 1`: Table 2 preliminary results computed with superseded 750 kVA transformer and estimated lengths; recalculated using UP-4410 Rev 2 (1000 kVA) and BIM routed lengths.
9. `10 CFR 434`: Code applies only to buildings designed before Jan 3, 2007; disregarded per 10 CFR 434.100 and IES-26 11.7; applied 10 CFR 433 (ASHRAE 90.1-2019).
10. `VA PG-18-10`: Other-agency document disregarded per SOW 2.2; Army criteria and IES-26 Rev 4 govern.
11. `OPR Rev A`: Superseded revision (5-ohm grounding, 4000 K lighting, 72-hour fuel); disregarded in favor of OPR Rev B and IES-26 Rev 4.