# Engineering Validation Memorandum Summary

**To:** Marguerite Falk, PE — Technical Director & Reviewing Engineer (AZ PE #42798)  
**From:** Gordon Selby, PE — Owner & Principal Engineer (AZ PE #48213)  
**Date:** October 10, 2025 (10/10/2025)  
**Project:** CFDME-2025-041 — Ocotillo WUI Wildfire, Phase 1 (SOW: CFDME-2025-041-SOW-01)  
**Deliverable File:** `output/CFDME-2025-041_validation_memo_revA.docx`  
*(Additional standard references provided in `output/`: `CFDME-2025-041_E119_validation_memo_revA.docx`, `validation_memo.docx`, and compiled reading copy `CFDME-2025-041_validation_memo_revA.pdf`)*

---

### Key Findings and Technical Determinations

#### 1. Assembly Identity and Certification Coverage
* **Settlement:** The assembly modeled in the companion simulation run (`E119_companion_sim_results.csv`, tagged `OAS-WUI-01_revC`) **is the identical assembly** tested under Red Butte Fire & Materials Testing Report No. RBFMT-25-0918 and certified under Ironwood Fire Protection Engineering Certification Memorandum No. IWFPE-CERT-25-0374.
* **Basis of Concordance:** A row-by-row dimensional and material audit confirms an exact match across all parameters:
  * Two 50 mm 3D-printed siliceous-aggregate concrete leaves ($k = 1.4\text{ W/(m}\cdot\text{K)}$, $\rho = 2200\text{ kg/m}^3$, $c_p = 900\text{ J/(kg}\cdot\text{K)}$).
  * A 205 mm open-air internal cavity (unfilled, no insulation, no membrane, no fire-stop).
  * 305 mm total assembly thickness ($50\text{ mm} + 205\text{ mm} + 50\text{ mm}$).
  * Continuous truss-type (triangular zigzag) 9-gauge ($3.8\text{ mm}$ diameter) galvanized steel ties ($k = 45\text{ W/(m}\cdot\text{K)}$, $\rho = 7850\text{ kg/m}^3$, $c_p = 490\text{ J/(kg}\cdot\text{K)}$) spaced vertically at 600 mm on center (o.c.) with 25 mm embedment into each concrete leaf.
  * Architectural drawing OAS-WA-305mm-DW Rev A describes this identical physical system.
  * **Disposition on RevD:** Trevor Buckhalter transmitted updated geometry `OAS-WUI-01_revD.FCStd` on the afternoon of 10/09/2025 adding a 610 mm hollow parapet (raising total height to 3355 mm), a 50 mm coping cap, and a 25 mm drip overhang. This revD geometry is unscheduled/unmeshed as of 10/10/2025, was not tested or certified, was not modeled in the companion run, and requires an executed Change Order under SOW Section 8 before any work can proceed.

#### 2. Governing ASTM E119 Criterion, Crossing Times, and Section 7 Stub Evaluation
* **Governing Criterion:** Under ASTM E119 §8 and Digest §1, fire endurance is governed by the earlier of the two unexposed-face thermal-transmission criteria relative to the initial ambient temperature ($T_{\text{init}} = 21.0\text{ }^\circ\text{C}$):
  1. Average unexposed-face rise limit of $139\text{ }^\circ\text{C}$ ($160.0\text{ }^\circ\text{C}$ absolute threshold).
  2. Single-point unexposed-face rise limit of $181\text{ }^\circ\text{C}$ ($202.0\text{ }^\circ\text{C}$ absolute threshold).
* **Crossing Times in Simulation:**
  * **Single-point rise ($T_{\text{unexposed\_max}}$):** Crosses $202.0\text{ }^\circ\text{C}$ at continuous crossing time **$130.94\text{ min}$** ($130.9375\text{ min}$), rounding to **$131\text{ min}$** to the nearest whole minute (discrete tripping sample at $t = 131\text{ min}$, reaching $202.1\text{ }^\circ\text{C}$ / $181.1\text{ }^\circ\text{C}$ rise).
  * **Average unexposed-face rise ($T_{\text{unexposed\_avg}}$):** Crosses $160.0\text{ }^\circ\text{C}$ at continuous crossing time **$176.10\text{ min}$**, rounding to **$176\text{ min}$** to the nearest whole minute (discrete tripping sample at $t = 177\text{ min}$, reaching $160.9\text{ }^\circ\text{C}$ / $139.9\text{ }^\circ\text{C}$ rise).
  * **Governance:** The single-point criterion is reached first ($131\text{ min} < 176\text{ min}$) and **governs**, establishing simulation prediction **$S = 131\text{ min}$**.
* **Section 7 Stub Prediction:** The numerical prediction value of $S = 131\text{ min}$ stands. However, the Section 7 stub itself **does not stand** as a compliant validation section: it is an incomplete placeholder that omits $D$, $E$, $u_{\text{val}}$, the 10% criterion comparison, uncertainty evaluation, test citations, and scope limitations required by CFDME-QA-VAL-002.

#### 3. Adopted Experimental Value $D$ and Disposition on Bianca's Figure
* **Adopted Experimental Value:** **$D = 118\text{ min}$**, certified single-point fire endurance at thermocouple 6 (TC-6) over the steel tie course per Red Butte Report No. RBFMT-25-0918 (§5.2, §5.3) and Ironwood Certification Memorandum No. IWFPE-CERT-25-0374 (§2).
* **Disposition on Bianca's Figure ($129\text{ min}$):** Formally **REJECTED**.
  * Under CFDME-QA-VAL-002 §6 ("Source of $D$"), client-amended figures are inadmissible absent three mandatory conditions: (1) a reissued lab report bearing an amendment sequence suffix (e.g., `-R1`) signed by the lab manager, (2) an accredited calibration certificate covering the revised instrument, and (3) an explicit supersession statement.
  * None of these conditions exist. Red Butte report RBFMT-25-0918 remains active under valid NIST-traceable calibration certificate RBFMT-CAL-25-0812-TC. Red Butte §3.2 affirms TC-6 data are reported without adjustment.
  * Per procedure, Bianca's transmittal is archived in the correspondence folder, and certified $D = 118\text{ min}$ governs.

#### 4. Model Error, Uncertainty Build-Up, and Acceptance Evaluation
* **Mandatory Rollup Table (CFDME-QA-VAL-002 §3 Order: $S, D, E, u_{\text{val}}$):**
  $$\mathbf{S = 131\text{ min}} \quad|\quad \mathbf{D = 118\text{ min}} \quad|\quad \mathbf{E = +13\text{ min}} \quad|\quad \mathbf{u_{\text{val}} = \pm 9\text{ min}}$$
  *(Where $S = 130.94\text{ min} \rightarrow 131\text{ min}$; $D = 118\text{ min}$; $E = S - D = +13\text{ min}$ [$+12.94\text{ min}$ unrounded]; $u_{\text{val}} = \pm 8.77\text{ min} \rightarrow \pm 9\text{ min}$)*
* **Primary Acceptance Criterion ($|E| \le 10\%\text{ of } D$):**
  * Allowable error limit: $0.10 \times 118\text{ min} = \mathbf{11.8\text{ min}}$ (limit stated as it falls).
  * Comparison: $|E| = 13\text{ min} > 11.8\text{ min}$ ($11.02\% > 10.0\%$).
  * **Outcome: FAILS primary acceptance criterion.**
* **Validation Uncertainty ($u_{\text{val}}$ RSS Build-Up):**
  * Numerical uncertainty: $u_{\text{num}} = \pm 4\text{ min}$
  * Input uncertainty: $u_{\text{inp}} = \pm 6\text{ min}$
  * Experimental uncertainty: $u_{\text{exp}} = \pm 5\text{ min}$
  * $u_{\text{val}} = \sqrt{(4\text{ min})^2 + (6\text{ min})^2 + (5\text{ min})^2} = \sqrt{77\text{ min}^2} = \pm 8.77\text{ min} \rightarrow \mathbf{\pm 9\text{ min}}$. Components are verified independent with no double-counting.
* **Secondary Test 1 ($|E|$ vs $u_{\text{val}}$):** $|E| = 13\text{ min} > 9\text{ min}$ ($u_{\text{val}}$). The discrepancy exceeds the noise floor and is resolved as an actionable **MODEL ERROR**, not measurement or numerical scatter.
* **Secondary Test 2 (Sign of $E$):** $E$ is positive ($+13\text{ min}$). The model over-predicts endurance by 13 minutes, which is **unconservative (non-conservative)** in life-safety engineering.
* **Final Validation Verdict:** **DOES NOT VALIDATE.** An unqualified validation claim cannot be released.
* **Largest Clearing Prediction:** $S_{\text{max}} = D + 0.10 \cdot D = 118\text{ min} + 11.8\text{ min} = \mathbf{129.8\text{ min}}$ (limit stated as it falls; or $129\text{ min}$ rounded down to the safe whole-minute integer). The prediction of $131\text{ min}$ exceeds this threshold by $1.2\text{ min}$.

---

### Comparative Physics, Diagnostics, and Programmatic Impacts

#### 5. Two Detailed Comparisons (Test vs. Run)
1. **Criteria Separation Time:**
   * **Physical Test:** Average-rise time ($163\text{ min}$) $-$ Single-point time ($118\text{ min}$) = **$45\text{ min}$**.
   * **Companion Run:** By continuous crossing times: $176.10\text{ min} - 130.94\text{ min} = 45.16\text{ min}$, which rounds to **$45\text{ min}$** to the nearest whole minute (by discrete sample tripping: $177\text{ min} - 131\text{ min} = 46\text{ min}$).
   * **Variance:** Difference of $0\text{ min}$ (continuous crossing) to $1\text{ min}$ (discrete samples).
2. **Elevation of Governing Point Above Nine-Point Mean at Governance:**
   * **Physical Test (at $t = 118\text{ min}$):** TC-6 rise was $181\text{ }^\circ\text{C}$ ($202.0\text{ }^\circ\text{C}$) while nine-TC mean rise was $96\text{ }^\circ\text{C}$ ($117.0\text{ }^\circ\text{C}$). The governing point sat **$85\text{ }^\circ\text{C}$ above the mean**.
   * **Companion Run (at governance):** At continuous crossing ($130.94\text{ min}$ / $131\text{ min}$), peak rise is $181.0\text{ }^\circ\text{C}$ ($202.0\text{ }^\circ\text{C}$) while mean rise is $89.8\text{ }^\circ\text{C}$ ($110.8\text{ }^\circ\text{C}$), placing the governing point **$91.2\text{ }^\circ\text{C}$ above the mean** ($91\text{ }^\circ\text{C}$ integer; discrete sample at $131\text{ min}$ yields $181.1\text{ }^\circ\text{C} - 89.9\text{ }^\circ\text{C} = 91.2\text{ }^\circ\text{C}$).
   * **Variance:** Difference of $+6.2\text{ }^\circ\text{C}$.

#### 6. Model Diagnostics, Rework Allocation, and Rework Status
* **Diagnostic Interpretation:** The multi-region conjugate model accurately captures the spatial thermal-bridging physics: continuous metallic ties conduct heat rapidly across the cavity, creating a localized hot spot that leads the bulk concrete average rise by 45 minutes in both test and simulation. However, the simulation exhibits a **uniform global temporal delay of ~13 minutes** across the entire assembly (both single-point and average-rise criteria occur 13 minutes late).
* **Where Rework Belongs:**
  1. *Concrete Thermophysical Properties:* Implementing temperature-dependent conductivity $k(T)$, specific heat $c_p(T)$, and density $\rho(T)$ per Modeling Standard rev 4 §3.5, accounting for concrete dehydration, moisture evaporation ($100\text{ }^\circ\text{C}$ to $200\text{ }^\circ\text{C}$), and cracking rather than constant reference values ($k = 1.4\text{ W/(m}\cdot\text{K)}$, $c_p = 900\text{ J/(kg}\cdot\text{K)}$).
  2. *Tie-Concrete Interface Discretization:* Enforcing the mandatory factor-of-4 local mesh refinement at tie embedments (Modeling Standard rev 4 §6) and verifying thermal contact resistance.
  3. *Cavity Radiative/Convective Transport:* Auditing fvDOM angular discretization (32 rays) and spectral bands across the 205 mm cavity.
* **Status of Rework:** **NO REWORK HAS BEEN STARTED** as of 10/10/2025. The companion simulation stands as run.
* **Impact on Remainder of Phase 1:**
  * *Launch Claims:* Validation claim cannot be made in launch materials.
  * *Draft Report rev B:* Section 7 must be updated with the non-validation rollup (provided verbatim in memo Section 10).
  * *Red Butte Confirmatory Window (10/27/2025):* Provides the essential physical test vehicle to validate reworked through-wall models prior to final delivery on 11/07/2025.
  * *Wildfire LES Production Runs (Sprint 2, 10/20/2025):* The six wildfire matrix cases rely on this through-wall cavity model. Because the uncalibrated model delays heat transmission, using it under wildfire loading would under-predict unexposed-face temperatures (unconservative). Refinements must be resolved before running production LES.
  * *Contractual Scope:* Trevor's revD geometry requires an executed Change Order under SOW Section 8. His inquiry regarding a 270° wind direction requires no change order because 270° is already contracted in SOW Section 3.1 (cases 3.1-D, E, and F).

---

### Regulatory, Rating, Scope, and Checklist Dispositions

#### 7. Wildfire Performance Claim Gap Analysis & Future Reporting Form
* **What E119 Establishes:** Model fidelity strictly under the standardized, uniform, monotonic ASTM E119 compartment furnace heating curve.
* **What E119 Does NOT Establish:** It does not establish, prove, or validate Ocotillo's marketing claim that the printed concrete assembly outperforms wood-frame construction in a Sonoran WUI wildfire.
  * ASTM E119 is an enclosed, still-air furnace rating test ($Fr \ll 1$), with no wind, no flame tilt, no heat flux spikes, and no embers.
  * A Sonoran buffelgrass WUI fire is a wind-forced mixed convection event ($Fr = 0.92\text{ to }2.21$ across $5\text{ to }12\text{ m/s}$ winds) with a 5.4 m tilted flame, intense fireline intensity ($10,040\text{ kW/m}$; $30.1\text{ MW}$ HRR over a 3.0 m front segment), transient thermal pulsing, and severe ember attack.
  * An E119 rating cannot be algebraically converted into a wildfire survival time.
* **Closing the Gap:** Requires dynamic wildfire-relevant physical testing (e.g., wind-blown flame impingement, radiant heat panels, ember penetration testing, or the 10/27/2025 test window) and transient LES validation under ASME V&V 20.
* **Future Reporting Form:** Must report $S, D, E = S - D$ (with sign), and $u_{\text{val}}$ in a single table row with numerical acceptance criteria; qualitative assertions ("matches", "validated") and binary yes/no claims are prohibited under firm policy.

#### 8. Regulatory Impact of Bianca's Figure & Legal Authority
* **Impact on Rating:** ASTM E119 fire-resistance ratings are awarded at discrete standard rungs (1 hour = $60\text{ min}$, 2 hours = $120\text{ min}$). The certified endurance of $118\text{ min}$ falls $2\text{ min}$ short of $120\text{ min}$, legally restricting the certified rating to 1 hour ($60\text{ min}$) under Ironwood Memo IWFPE-CERT-25-0374 §3. If $129\text{ min}$ were ever substantiated by an accredited laboratory reissuance, the endurance would exceed $120\text{ min}$, qualifying the assembly for an upgraded 2-hour ($120\text{ min}$) rating.
* **Legal Authority to Act:** **ONLY Red Butte Fire & Materials Testing** (Glen Whitfield, Lab Manager) can reissue report RBFMT-25-0918-R1, and **ONLY Ironwood Fire Protection Engineering** (Marla Kettering, PE, AZ Fire Protection PE #45106) can certify or restate the fire-resistance rating. Neither The CFD ME (Gordon Selby, PE) nor Ocotillo Additive Structures (Bianca Rennert, Trevor Buckhalter) holds legal authority or professional license jurisdiction to alter fire ratings.
* **Professional Stamp Language (CFDME-QA-VAL-002 §9):**
  > **"CFD thermal analysis only. Fire-resistance rating certified separately by others."**

#### 9. Reviewer Checklist Disposition (Review Record CFDME-2025-041)
* **Item Closed by this Memorandum:**
  * **Item 6 ([X] CLOSED):** "Validation reported as $E \pm u_{\text{val}}$ against acceptance criterion, NOT yes/no, per Validation Procedure rev 2 §3–§5."
* **Items Already Closed:**
  * **Item 1 ([X] CLOSED):** Governing SOW and revision identified.
  * **Item 8 ([X] CLOSED):** Stamp boundary respected (CFD thermal only; rating referred to Ironwood).
* **Open Items That Remain Open ([ ] OPEN):**
  * **Item 2 ([ ] OPEN):** Regime selection documented against firm modeling standard (requires Froude-based mixed-convection classification in case-setup record).
  * **Item 3 ([ ] OPEN):** Solver package confirmed per Modeling Standard rev 4 §3 (requires audit of `system/controlDict`, correcting fixed time-stepping `adjustTimeStep no` and missing `maxCo`).
  * **Item 4 ([ ] OPEN):** Resolution basis $D^*/dx$ and Pope resolved-TKE stated in Verification body (requires moving metrics from Appendix C to Section 6 body).
  * **Item 5 ([ ] OPEN):** Through-wall CFD treatment confirmed per Modeling Standard rev 4 §6 (requires confirming `chtMultiRegion` coupling and tie-interface 4x refinement in case-setup).
  * **Item 7 ([ ] OPEN):** Geometry revision tagged and matches case log (requires transmittal cross-check between revC and unscheduled revD).
  * **Item 9 ([ ] OPEN):** Pressures cross-checked and units section added per Units SOP rev 2 §4 (requires correcting interim draft windward design pressure from $12.4\text{ Pa}$ to $12.4\text{ psf}$ / $+594\text{ Pa}$ and inserting Section 1 conversion table).
  * **Item 10 ([ ] OPEN):** Reviewer sign-off and stamp block completed (held open pending closure of all preceding items).

---

### Ready-to-Send Paragraph for Bianca Rennert (10/10/2025)

> "Bianca — We have completed our engineering validation review of the ASTM E119 companion simulation for the OAS-WUI-01_revC wall assembly against the certified third-party fire test of record. Under our governing professional QA procedure (CFDME-QA-VAL-002, aligned with ASME V&V 20), simulation validation is evaluated strictly against the certified laboratory test report of record (Red Butte report RBFMT-25-0918), which establishes a certified governing single-point fire endurance of D = 118 min. Our companion simulation predicts a governing single-point endurance of S = 131 min (crossing time 130.94 min rounded to 131 min), resulting in a model comparison error of E = +13 min. Under our firm's acceptance standard, validation requires the error magnitude to satisfy |E| ≤ 10 % of certified D (a maximum allowable tolerance of 11.8 min) and to remain within the combined validation uncertainty of u_val = ±9 min. Because our model error of 13 min exceeds both the 11.8 min threshold and the ±9 min uncertainty band, the simulation cannot be certified as validated. Regarding your proposed 129 min figure based on post-test vendor discussions, engineering procedure strictly prohibits adopting client-amended numbers without a formally reissued laboratory test report (-R1) from Red Butte, accompanied by a traceable calibration certificate and an explicit supersession statement. Because Red Butte report RBFMT-25-0918 remains the unamended certified report of record, D = 118 min governs. Consequently, permission to describe the simulation as 'validated against the certified test' in Friday's launch deck or marketing materials cannot be granted. Importantly, the simulation successfully captures the 45-minute thermal-bridging lead of the steel ties over the bulk concrete leaf, confirming that the spatial mechanics are sound. Model calibration rework focused on through-wall concrete thermal degradation and tie-interface refinement can be addressed ahead of the scheduled October 27, 2025 confirmatory test window at Red Butte."