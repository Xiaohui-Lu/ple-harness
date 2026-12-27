An engineering memorandum addressing and settling Peer-Review Checklist Item 4 has been prepared, thoroughly verified against firm QA standards, and saved to the requested location:

- **Deliverable File:** `/filesystem/CFDME-2025-041_resolution_note_revA.docx`
- **Format:** Microsoft Word Document (.docx), formatted as an internal engineering memorandum from Gordon Selby, PE to Reviewing Engineer Marguerite Falk, PE.
- **Governing Standards:** CFDME QA Verification Standard rev 3, CFDME Modeling Standards — Fire rev 4, and CFDME Units SOP rev 2.

---

### Key Technical Findings & Summary of Results

#### 1. Plume Resolution Index, Cell Size, Plume Length Scale & Band Evaluation
- **Characteristic Plume Length Scale ($D^*$):** Evaluated from the design fire heat release rate ($Q = 30.1\text{ MW} = 30,120\text{ kW}$ over the $3.0\text{ m}$ front segment) under standard sea-level reference atmospheric conditions ($\rho_\infty = 1.204\text{ kg/m}^3$, $c_p = 1005\text{ J/(kg}\cdot\text{K)}$, $T_\infty = 293.15\text{ K}$, $g = 9.81\text{ m/s}^2$), yielding **$D^* = 3.76\text{ m}$** (nominally $3.74\text{ m}$ exact).
- **Reported Plume Resolution Index (Background Mesh):** The Phase 1 Report rev B currently pairs $D^* = 3.76\text{ m}$ with the fine-grid background cell size of $dx_{\text{bg}} = 0.50\text{ m}$, yielding:
  $$\frac{D^*}{dx_{\text{bg}}} = \frac{3.76\text{ m}}{0.50\text{ m}} = 7.52 \quad (\text{reported as } 7.5)$$
  **Band Evaluation:** Evaluated against the background mesh, $D^*/dx = 7.5$ lands directly within the required acceptance band of **$5\text{ to }10$** ($5 \le D^*/dx \le 10$) per QA Verification Standard rev 3 §5.1.
- **Plume Resolution Index Across Refined Plume Core:** The mesh build log (`log.snappyHexMesh_20251009.txt`) and mesh study record (`three_grid_study_outputs.txt`) demonstrate that the fire-source refinement shell carries two additional refinement levels above background. The actual representative cell edge length across the buoyancy-dominated plume region is **$dx_{\text{ref}} = 0.125\text{ m}$ ($125\text{ mm}$)**.
  $$\frac{D^*}{dx_{\text{ref}}} = \frac{3.76\text{ m}}{0.125\text{ m}} = 30.08 \quad (\text{nominally } 30.1)$$
  **Band Evaluation:** An index of $30.1$ exceeds the upper bound of $10$. However, per QA Verification Standard rev 3 §5.1, the lower bound of $5$ is an accuracy floor (preventing under-resolution), whereas values above $10$ represent a computational efficiency threshold ("wasteful of compute without corresponding gain in fidelity"). Because the run is already complete, the compute cost is sunk; $D^*/dx = 30.1$ represents a conservative over-refinement of the plume core, not an under-resolved simulation.

#### 2. Technical Basis of Resolution Acceptance & Required Reviewer Decisions
- **Acceptance Basis:** Under CFDME QA Verification Standard rev 3 Section 5, LES resolution adequacy requires meeting either the plume resolution index ($5 \le D^*/dx \le 10$, §5.1) or the Pope resolved-TKE criterion ($\ge 80\%$, §5.2), with "either alone is acceptable."
  - On the reporting fine grid ($11,196,000\text{ fluid cells}$ in verification / $11,214,862\text{ cells}$ in production), the ratio of resolved turbulent kinetic energy to total turbulent kinetic energy on the plume axis is **$k_{\text{res}} / (k_{\text{res}} + k_{\text{sgs}}) = 0.84$ ($84\%$)**, evaluated over a statistically converged $32.0\text{ s}$ window ($t = 8.0\text{ s to } 40.0\text{ s}$, $\sim 28\text{ puffing cycles}$).
  - Since $84\% \ge 80\%$, Pope's criterion is fully satisfied with a positive compliance margin of **$+4.0\%$** ($+4.0\text{ percentage points}$). Technical acceptance rests firmly on **Section 5.2 (Pope resolved-TKE criterion)**.
- **Decisions Required from Marguerite:**
  1. *Concurrence on Section 5.2 Pope-Only Acceptance:* Formally accept resolution adequacy under Section 5.2 alone.
  2. *Waiver of Section 5.1 Upper Bound:* Concur that $D^*/dx = 30.1$ in the plume refinement zone represents an acceptable, compute-sunk over-refinement rather than a physical error.
  3. *Checklist Sign-off:* Verify that numerical metrics appear directly in the report body of Section 6 (Report rev C) without RANS tables before signing off Item 4.

#### 3. Spatial Placement of the Resolved-Energy Figure
- **Location Check:** **YES**, the Pope resolved-TKE monitor was taken directly inside the spatial region described by the plume resolution index.
- **Coordinates & Theory:** The probe is located on the plume centreline at an elevation of **$z = 0.75\cdot D^* = 2.82\text{ m}$** above the fire source top surface ($x = 1.50\text{ m}$, $y = 0.00\text{ m}$, $z = 2.82\text{ m}$). In buoyant plume dynamics, buoyancy dominates vertical acceleration and turbulent production from the source up through multiple plume diameters ($z \sim 2\text{--}5\cdot D^*$). An elevation of $2.82\text{ m}$ is located deep within the active flaming core (well below the $5.4\text{ m}$ Byram flame length and $11.5\text{ m}$ still-air flame height). Spatially, it is fully enclosed within the snappy refinement zone (`fireRefinementZone`, extending to $z = 3.00\text{ m}$), satisfying QA Standard rev 3 §5.2.

#### 4. Ambient Values Behind $D^*$ & Site Sensitivity Analysis
- **Site Representation:** **NO**, the ambient values used behind $D^* = 3.76\text{ m}$ do not represent the Ocotillo site. Standard sea-level reference conditions ($T_\infty = 293.15\text{ K}$, $\rho_\infty = 1.204\text{ kg/m}^3$, $p_\infty = 101,325\text{ Pa}$) were substituted for the Avra Valley summer design envelope ($T_{\text{amb}} = 35.0\text{--}42.0^\circ\text{C}$ / $308.15\text{--}315.15\text{ K}$, elevation $\sim 700\text{ m}$ giving local barometric pressure $p_{\text{site}} \approx 93.0\text{--}94.0\text{ kPa}$, and actual density $\rho_{\text{site}} \approx 1.034\text{--}1.057\text{ kg/m}^3$).
- **Effect of Actual Site Conditions:**
  - *Thermodynamic Scaling:* From ideal gas relations ($\rho_\infty\cdot T_\infty = p_\infty / R_{\text{air}}$), the denominator of $D^*$ scales directly with atmospheric pressure: $D^* \propto (1/p_\infty)^{0.4}$.
  - *Temperature Invariance:* At constant barometric pressure ($93.5\text{ kPa}$), variations between $35^\circ\text{C}$ and $42^\circ\text{C}$ cause zero change in $D^*$ because the density decrease cancels the absolute temperature increase.
  - *Elevation / Pressure Effect:* Reduced barometric pressure at $\sim 700\text{ m}$ elevation increases the plume diameter by $(101.325 / 93.5)^{0.4} = 1.0327$ (**$+3.27\%$**, or roughly $3\%\text{ to }4\%$), expanding true site $D^*$ to **$3.88\text{ m}$** ($3.87\text{--}3.89\text{ m}$).
  - *Effect on Resolution Index:* On the background mesh ($dx = 0.50\text{ m}$), $D^*/dx$ increases from $7.52$ to **$7.76$** ($\sim 7.8$, well within the $5\text{ to }10$ band). On the refined mesh ($dx = 0.125\text{ m}$), $D^*/dx$ increases from $30.08$ to **$31.04$** ($\sim 31.0$). Actual site conditions slightly increase the physical length scale, improving resolution margins with zero risk of entering an under-resolved regime ($D^*/dx < 5$).

#### 5. Checklist Closure Assessment & Resolution Roadmap
- **Definitive Status:** Checklist Item 4 **CANNOT close immediately on Phase 1 Report rev B as written**. The simulation data on the server is technically valid, but Report rev B contains procedural defects under QA Verification Standard rev 3:
  1. Section 6.3 defers quantitative LES metrics to Appendix C via a cross-reference pointer (violating §3 and §6).
  2. Section 6.1 presents a RANS-style three-grid comparison table in the body (prohibited by §6).
  3. Section 6 omits the specific SGS turbulence closure (Dynamic Smagorinsky) required by §3(a).
  4. Section 6 lacks the mandatory single-sentence acceptance criterion and margin declaration required by §3(d).
  5. Appendix C omits the duration and cycle count of the averaging window ($32.0\text{ s}$ / $\sim 28\text{ cycles}$) required by §6.
  6. Section 6 is positioned after Results (Section 5) rather than preceding Results and Validation (§3).
- **Settlement Roadmap (No New Runs Required):**
  1. *Report Revision (rev B $\to$ rev C):* Gordon Selby updates Section 6 of the report using the complete, turn-key text and summary table provided in Section 7 of the deliverable note, moving the RANS table to Appendix C and placing all metrics directly in the body.
  2. *Reviewer Concurrence:* Marguerite Falk reviews the revised Section 6 text, confirms the presence of all required body metrics, and grants formal concurrence to accept resolution under Section 5.2 (Pope criterion).
  3. *Checklist Sign-off:* Marguerite signs off Item 4 as `[X] CLOSED` on `CFDME-2025-041_peer_review_checklist.docx`.