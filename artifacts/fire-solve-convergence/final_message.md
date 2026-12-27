# Executive Technical Disposition Summary

**Document Location:** `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx`  
**Governing Date:** 10/10/2025  
**Project:** CFDME-2025-041 — Ocotillo WUI Wildfire Exposure, Phase 1  
**Certifying Engineer:** Gordon Selby, PE — Owner & Principal Engineer, The CFD ME (Arizona PE #48213)  
**Reviewing Engineer:** Marguerite Falk, PE — Technical Director & Reviewing Engineer, The CFD ME (Arizona PE #42798)  

---

### 1. Formal Disposition on Steady-Solve Attempt 3
* **Action:** Immediate cease-and-desist on steady-state solve attempts. Mulshi Simulation Labs’ recommendation to proceed with a fourth steady-state attempt using reduced velocity under-relaxation ($U$ to $0.20$), tightened GAMG pressure tolerances ($1.00 \times 10^{-8}\text{ Pa}$), or loosened outer residual schedules ($U_x$ to $1.00 \times 10^{-3}$, $p$ to $1.00 \times 10^{-4}$) is **REJECTED**.
* **Rejection of Cycle-Averaging:** Mulshi’s proposal to accept a cycle-averaged steady field as an initial condition for downstream work is **REJECTED**. Buoyant reacting plumes possess no stationary fixed point; cycle-averaging smears physical flame temperatures and corrupts transient large-eddy simulation (LES) bring-up.
* **Authorized Run:** Execution is authorized strictly as a transient reacting LES using the `fireFoam` solver stack with adaptive Courant time-stepping, conjugate heat transfer (CHT) across all five assembly regions, finite-rate Eddy Dissipation Concept (EDC) combustion, and 32-ray finite-volume Discrete Ordinates Method (`fvDOM`) radiation.

---

### 2. Physical Analysis of the Residual Plateau
* **Nature of the Plateau:** In attempt 3 (SLURM Job 41304 on Borrego cluster, $64\text{ cores}$, $800\text{ outer iterations}$), residuals decayed monotonically for iterations 1 to 400, then stalled into a periodic limit cycle from iterations 400 to 800 ($U_x$ initial residuals in $3.00 \times 10^{-4}$ to $8.00 \times 10^{-4}$; $p$ initial residuals in $2.00 \times 10^{-5}$ to $3.00 \times 10^{-5}$). Plume centerline monitors (Probe 0 at $x = 1.50\text{ m}, y = 0.00\text{ m}, z = 8.00\text{ m}$ AGL) displayed undamped periodic oscillations of $40.00\text{ K}$ peak-to-peak in temperature and $2.40\text{ m/s}$ peak-to-peak in vertical velocity $U_z$.
* **Theoretical Puffing Frequency & Period:** Per the normative Cetegen–Ahmed relationship ($f = 1.5 \cdot D^{-1/2}\text{ Hz}$) for the $D = 3.00\text{ m}$ flaming front segment:
  $$\mathbf{f_{\text{theoretical}} = 0.87\text{ Hz}} \quad (0.8660\text{ Hz}), \qquad \mathbf{T_{\text{theoretical}} = 1.15\text{ s}} \quad (1.1547\text{ s})$$
* **Observed Run Metrics:** Autocorrelation of residual histories and probe monitors over iterations 400 to 800 yielded:
  $$\mathbf{T_{\text{observed}} = 1.15\text{ s}}, \qquad \mathbf{f_{\text{observed}} = 0.87\text{ Hz}} \quad (0.8696\text{ Hz})$$
* **Percentage Closeness:**
  * **Period Closeness:** $\mathbf{99.59\%}$ ($0.41\%$ discrepancy; $\mathbf{100.00\%}$ agreement to two decimal places: $1.15\text{ s}$ vs $1.15\text{ s}$).
  * **Frequency Closeness:** $\mathbf{99.59\%}$ ($0.41\%$ discrepancy; $\mathbf{100.00\%}$ agreement to two decimal places: $0.87\text{ Hz}$ vs $0.87\text{ Hz}$).
* **Physical Significance:** The residual plateau is the physical buoyant puffing vortex shedding of the plume asserting itself through the pseudo-steady iterations, not numerical divergence.
* **Existence of Steady Solution:** **NO steady solution exists for this problem.** Under CFDME Modeling Standards Fire rev 4 §4, buoyant fire plumes oscillate at a deterministic physical frequency, precluding any time-invariant fixed point. In the site mixed-convection regime ($\text{Fr} = 0.92\text{ to }2.21$), cross-wind shear and buoyancy interact dynamically.

---

### 3. Compliance Audit of Delivered Case Setup
Mulshi’s delivered setup fails firm standards across multiple core areas:
1. **Cross-Regime Transfer Violation (§7):** Setup was inherited directly from CFDME-2024-018 Dry Wash Aerospace high-altitude aerodynamics (`OAS_case_setup_from_DWA.txt`), retaining $p_\infty = 26,500.00\text{ Pa}$, $T_\infty = 223.00\text{ K}$ ($-50.15\text{ ^\circ C}$), $\rho_\infty = 0.40\text{ kg/m}^3$, and $M_\infty = 0.25$. Ground-level Avra Valley conditions require $p_\infty \approx 101,325.00\text{ Pa}$, $T_\infty = 35.00\text{ ^\circ C to }42.00\text{ ^\circ C}$ ($308.15\text{ K to }315.15\text{ K}$), $\rho_\infty \approx 1.15\text{ kg/m}^3$, and $M_\infty < 0.04$.
2. **Solver & Formulation (§3.1, §3.6):** Steady-state SIMPLE outer loop and `rhoSimpleFoam` are prohibited; transient LES `fireFoam` is mandatory.
3. **Turbulence Closure (§5):** Steady RANS $k$-$\epsilon$ and $k$-$\omega$ SST with default wall functions are prohibited; LES using Dynamic Smagorinsky or WALE is mandatory.
4. **Inlet Turbulence Profiles (§3.2):** RANS $k$ and $\epsilon$ inlet profiles violate requirements; self-consistent `atmBoundaryLayer*` conditions matching the LES SGS closure are required.
5. **Combustion Model (§3.3):** Subcycling chemistry (EDC solved every 5 iterations) is non-compliant; finite-rate EDC must be fully coupled at every time step.
6. **Conjugate Heat Transfer Topology (§6):** Single fluid region with adiabatic walls (`T zeroGradient`) completely ignores through-wall conduction. Multi-region CHT resolving five distinct domains (outer leaf, cavity with radiation, inner leaf, discrete metallic ties) with temperature-dependent properties $k(T), \rho(T), c_p(T)$ is mandatory.
7. **Spatial Differencing (§5):** First-order upwind differencing (`Gauss upwind`) introduces excessive numerical diffusion that damps resolved eddies; second-order central/bounded differencing (`Gauss linear`) is required.
8. **Residual Tampering (§4):** Artificially loosening tolerances during execution to force convergence on an unsteady problem is strictly prohibited.

---

### 4. Authorized Run Specification & Time-Control Comparison

* **Governing Reference Dictionary:** `/filesystem/Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt`
* **Governing Time-Step Ceiling:** Governed by reference dictionary line 47: $\mathbf{\text{maxDeltaT} = 0.0100\text{ s}}$ ($0.01\text{ s}$).
* **Largest Allowable Write Interval:** Sized to capture $\ge 25$ samples per puffing period ($\text{writeInterval} \le T / 25 = 1.1500\text{ s} / 25 = \mathbf{0.0460\text{ s}}$, formatted to four decimal places; or $0.0461\text{ s}$ from unrounded theoretical period).
* **Shortest Allowable End Time:** Standard §4 mandates $\ge 20$ puffing cycles after initial startup clears ($\ge 23.00\text{ s}$ physical time exclusive of startup, or $\mathbf{31.00\text{ s}}$ physical simulated time including the $8.00\text{ s}$ startup transient; theoretical unrounded is $23.09\text{ s}$ and $31.09\text{ s}$).

#### Differing Entries Comparison Table:
| controlDict Entry | Mulshi Delivered Value | Authorized Run Value | Governing Technical Basis |
| :--- | :--- | :--- | :--- |
| **`startFrom`** | `startTime;` | `latestTime;` | Reference controlDict line 21: enables automated restarts and crash recovery |
| **`endTime`** | `2000;` | `23.00;` (or `31.00;`) | Standards §4: replaces steady iterations with physical time covering $\ge 20$ puffing cycles |
| **`deltaT`** | `0.01;` | `0.001;` | Reference controlDict line 25: initial startup step ($0.0010\text{ s}$) before adaptive stepping |
| **`adjustTimeStep`** | `no;` | `yes;` | Standards §4: mandatory Courant-controlled adaptive time-stepping |
| **`writeControl`** | `timeStep;` | `adjustableRunTime;` | Standards §4: decouples writes from time-step size; samples at uniform physical time |
| **`writeInterval`** | `100;` | `0.0460;` | Standards §4: captures $\ge 25$ samples per $1.15\text{ s}$ puffing cycle (4 decimals) |
| **`writePrecision`** | `6;` | `8;` | Reference controlDict line 33: required for restart field fidelity and energy checks |
| **`maxCo`** | *[OMITTED]* | `0.9;` | Standards §4: mandatory primary stability Courant ceiling ($0.90$) |
| **`maxDeltaT`** | *[OMITTED]* | `0.01;` | Standards §4 & Reference controlDict line 47: case-specific time-step ceiling ($0.0100\text{ s}$) |

*(Matching entries retained: `application fireFoam`, `startTime 0`, `stopAt endTime`, `purgeWrite 0`, `writeFormat ascii`, `writeCompression off`, `timeFormat general`, `runTimeModifiable true`.)*

* **Mesh Identity:** Attempt 3 ran on the production mesh built on 10/09/2025 morning from geometry `OAS-WUI-01_revC.FCStd` ($11,214,862\text{ cells}$, domain bounding box $(-60.00\text{ m}, -60.00\text{ m}, 0.00\text{ m})$ to $(60.00\text{ m}, 60.00\text{ m}, 40.00\text{ m})$). Mulshi erroneously solved it as a single fluid region.
* **Mesh Verification Coverage & Gaps:**
  * *Covered:* Fluid-domain LES resolution index $D^*/dx = 7.52$ ($7.50$, within $5.00\text{ to }10.00$ band for $Q = 30.10\text{ MW}$, $D^* = 3.76\text{ m}$, $dx = 0.50\text{ m}$); puffing period recovery ($1.15\text{ s}$); Pope resolved-TKE fraction ($84.00\%$, exceeding $80.00\%$ threshold); checkMesh geometric quality metrics.
  * *NOT Covered (Gaps):* Through-wall conjugate heat transfer was never verified (verification study was fluid-only, domain top $z = 60.00\text{ m}$, $11,196,000\text{ cells}$); tie-concrete interface refinement is non-compliant (Level 7 $dx = 0.03125\text{ m}$ at ties vs Level 6 $dx = 0.0625\text{ m}$ at leaves is a factor of 2, violating the mandatory factor of 4 in §6); near-wall $y^+$ resolution is unlogged; study temperature basis was $293.15\text{ K}$ instead of $308.15\text{ K to }315.15\text{ K}$; RANS GCI table was improperly included; revD geometry ($610.00\text{ mm}$ parapet) is unmeshed.
* **Carried Forward Elements:** Base mesh geometry (`OAS-WUI-01_revC.FCStd`), probe locations (Probes 0–4), reaction mechanism ($C_7H_{16}$ buffelgrass surrogate, $H_c = 4.463 \times 10^7\text{ J/kg}$), radiation model structure (`fvDOM`, 32 rays), and ABL inlet settings (`atmBoundaryLayerInletVelocity` with $U_{\text{ref}} = 8.00\text{ m/s}$ at $Z_{\text{ref}} = 6.10\text{ m}$ / $20.00\text{ ft}$, $z_0 = 0.03\text{ m}$, $d = 0.00\text{ m}$, direction $240^\circ$ and $270^\circ$).

---

### 5. Computational Cost, Runtime Projections, and Feasibility

* **Firm Projection Basis (Falk Memo 10/09/2025):** Linear scaling in simulated physical time on a fixed mesh, fixed solver stack, and fixed core count, derived strictly from the fine grid study run ($40.00\text{ s}$ simulated time reached in $5\text{ h } 45\text{ min} = 345.00\text{ min} = 20,700.00\text{ s}$ solver wall clock):
  $$\mathbf{\text{Projection Rate} = 8.6250\text{ min solver wall clock per simulated second}} \quad (517.50\text{ s/s})$$
  *(Explicitly excludes queue wait, staging, meshing, decomposition, post-processing, and cloud-burst latency; no neighbor-restart discounting applied.)*

#### Solver Wall Clock Projections:
| Physical Duration Basis | Simulated Physical Time | Single Case Solver Wall Clock | Full 6-Case Matrix Solver Wall Clock | Standard Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **Shortest Allowable (20 Cycles Obs.)** | $\mathbf{23.00\text{ s}}$ | $\mathbf{3\text{ h } 18\text{ min}}$ ($198.38\text{ min}$) | $\mathbf{19\text{ h } 50\text{ min}}$ ($1190.25\text{ min}$) | Primary Authorized Minimum (exclusive of startup) |
| **Shortest Allowable (20 Cycles Theor.)** | $23.09\text{ s}$ | $3\text{ h } 19\text{ min}$ ($199.19\text{ min}$) | $19\text{ h } 55\text{ min}$ ($1195.12\text{ min}$) | Theoretical Cetegen–Ahmed baseline |
| **Shortest Total (Startup + 20 Cycles Obs.)** | $\mathbf{31.00\text{ s}}$ | $\mathbf{4\text{ h } 27\text{ min}}$ ($267.38\text{ min}$) | $\mathbf{26\text{ h } 44\text{ min}}$ ($1604.25\text{ min}$) | Recommended Production Total ($8.00\text{ s} + 23.00\text{ s}$) |
| **Shortest Total (Startup + 20 Cycles Theor.)** | $31.09\text{ s}$ | $4\text{ h } 28\text{ min}$ ($268.19\text{ min}$) | $26\text{ h } 49\text{ min}$ ($1609.12\text{ min}$) | Recommended Production Total (raw theoretical) |
| **Verification Study Baseline** | $40.00\text{ s}$ | $5\text{ h } 45\text{ min}$ ($345.00\text{ min}$) | $34\text{ h } 30\text{ min}$ ($2070.00\text{ min}$) | Fine study run benchmark |
| **Reference ControlDict Nominal** | $60.00\text{ s}$ | $8\text{ h } 38\text{ min}$ ($517.50\text{ min}$) | $51\text{ h } 45\text{ min}$ ($3105.00\text{ min}$) | Nominal reference dictionary duration |

* **Feasibility Evaluation:** **The projection basis CANNOT be met for the authorized production run on every condition it sets.**
  1. *Fixed mesh violated:* Study was fluid-only ($11.20\text{M cells}$, $z = 60.00\text{ m}$); production is multi-region CHT ($11.21\text{M cells}$, $z = 40.00\text{ m}$).
  2. *Fixed solver stack violated:* Study solved fluid-only `fireFoam`; production requires coupled multi-region CHT with solid conduction and cavity radiation.
  3. *Fixed core count violated:* Study ran on Borrego plus elastic AWS cloud burst; Mulshi is executing on a fixed 64-core partition.
* **Courant Margin & Time-Step Implications:** The study run operated with $\text{Co}_{\max} = 0.90$ (Courant margin $= 0.00$) and average time step $\Delta t = 2.20 \times 10^{-3}\text{ s}$ ($0.0022\text{ s}$) at $8.00\text{ m/s}$. In the production matrix, Cases 3.1-C and 3.1-F run at $12.00\text{ m/s}$ (50% faster). With zero Courant margin, $\Delta t$ will drop to $\sim 0.0015\text{ s}$ to maintain $\text{Co} \le 0.90$, increasing time steps per simulated second by ~50%. Tie-interface refinement ($dx = 0.03125\text{ m}$ or $0.0156\text{ m}$) further constrains local time steps.
* **Worth of Projection Figure:** The projection represents a **non-conservative theoretical lower bound (optimistic floor)**. For cluster budgeting and scheduling, it must be derated by a factor of $1.50\text{ to }2.50$ (realistic production solver wall clock: $5\text{ h } 00\text{ min to }8\text{ h } 00\text{ min}$ per case, and $30\text{ h } 00\text{ min to }48\text{ h } 00\text{ min}$ for the 6-case matrix on 64 cores).
* **Attempt 3 Resource Consumption & Comparison:**
  * Consumed: $\mathbf{6\text{ h } 41\text{ min}}$ ($401.00\text{ min} = 24,060.00\text{ s}$) solver wall clock, $64\text{ cores}$, $424.30\text{ h}$ user CPU-hours, delivering $\mathbf{0.00\text{ s}}$ physical simulated time.
  * Comparison: Attempt 3 burned more wall clock than an entire single authorized transient case ($\mathbf{202.14\%}$ of the $23.00\text{ s}$ case at $3\text{ h } 18\text{ min}$; and $\mathbf{149.98\%}$ of the $31.00\text{ s}$ case at $4\text{ h } 27\text{ min}$).
  * Downstream Usability: **Exactly ZERO PERCENT (0.00%) usable.** The steady RANS field cannot initialize transient LES and must be completely quarantined and discarded.

---

### 6. Professional Reviewer, Stamp Block, & Boundary Language

The deliverable includes the complete professional sign-off and stamp block executed on company letterhead:
* **Certifying Engineer:** Gordon Selby, PE — Owner & Principal Engineer (Arizona PE #48213), dated 10/10/2025, with PE seal affixed.
* **Technical Review & Concurrence:** Marguerite Falk, PE — Technical Director & Reviewing Engineer (Arizona PE #42798), dated 10/10/2025, closing Peer Review Items 2, 3, 4, 5 with conditions and executing Item 10.
* **Mandatory Firm Stamp Boundary Language (Verbatim):**
  > **"CFD thermal analysis only. Fire-resistance rating certified separately by others."**
* **Validation & Legal Scope Boundaries:** Formal rejection of client-amended ASTM E119 burn data ($129.00\text{ min}$) under Validation Procedure rev 2 §6; certified experimental endurance $D = 124.00\text{ min}$ governs. ASME V&V 20 model error is reported as $E = S - D = 131.00\text{ min} - 124.00\text{ min} = +7.00\text{ min}$ with $u_{\text{val}} = \pm 9.00\text{ min}$ ($|E| \le 12.40\text{ min}$ primary criterion met). Clarified that ASTM E119 furnace validation does not validate wildfire survival claims, and marketing extrapolations from E119 to wildfire endurance are strictly outside the firm's professional seal.

---

### 7. Deliverable Verification
The generated Word technical note `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx` was programmatically audited and visually reviewed via high-resolution PDF rendering:
* Letterhead, typography (Trebuchet MS headings, Segoe UI body, Consolas code blocks), custom tables, callout blocks, and stamp boxes are fully rendered.
* Table pagination safeguards (`cantSplit` on all rows and `tblHeader` on header rows) and distinct first-page running headers are active.
* All units are strictly SI, with explicit units accompanying every numeric value.
* Simulated time is formatted to two decimal places ($X.XX\text{ s}$), solver wall clock to hours and minutes ($X\text{ h } Y\text{ min}$), frequencies and periods to two decimal places ($X.XX\text{ Hz}$, $X.XX\text{ s}$), and write interval to four decimal places ($X.XXXX\text{ s}$).
* Automated validation tests confirmed that the verification suite correctly flags intentional defects on broken test copies.