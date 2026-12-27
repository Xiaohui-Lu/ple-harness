# Executive Engineering Summary: Package A Register Item 048 Verification

**Deliverable Generated and Saved:**  
`/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx`  
*Format:* Microsoft Word (.docx) on the formal Thelbridge Project Management Services memorandum template, retaining all original letterhead elements, metadata fields, and numbered sections (`1. PURPOSE`, `2. DOCUMENTS REVIEWED`, `3. BASIS OF REVIEW`, `4. FINDINGS`, `5. CONCLUSION AND RECOMMENDATION`), concluding with the mandatory Owner’s Representative sign-off block.

---

### Key Verification Determinations

1. **Item Disposition & Register Status:**
   - **Disposition:** **`NOT VERIFIED`** (In accordance with Thelbridge review conventions, the word "approved" is strictly avoided as approval authority belongs exclusively to the Engineer of Record).
   - **Register Status:** **`Open`** (Item 048 must remain Open until all technical deficiencies, prerequisite submittals, and regulatory permits are resolved and verified).
   - **Signatory & Date:** Adrian Vance, Project Engineer (Structural/Geotechnical), Owner's Representative, dated **07/20/2026**.

2. **Evaluation of Kesterline Revision 2 Supplement (KE-L-2026-0713):**
   - **Withdrawal of Dry Excavation:** Kesterline properly withdrew the Rev. 1 unwatered excavation assumption. Review of the Contractor's Dewatering Plan (*Submittal 31-DW-A Rev. 1*, Articles 1.2 and 4) confirmed that dewatering was contractually and physically restricted to the Block A basement footprint and explicitly prohibited from being relied upon for Block B shoring, dry excavation, or artesian pressure relief.
   - **Base Heave Verification (Controlled vs. Natural Head):**
     - Under the natural artesian piezometric head of **El. 738.0 ft** measured in the deep sand and gravel aquifer (Stratum 3, top at **El. 720.0 ft**), the upward hydrostatic pressure acting on the base of the residual 6.0 ft clay plug (subgrade **El. 726.0 ft** to **El. 720.0 ft**) is $u = (738.0 - 720.0) \times 62.4 = 1,123.2\text{ psf}$. Against the factored resisting weight of the saturated clay plug ($0.90W = 0.90 \times 6.0\text{ ft} \times 120.0\text{ pcf} = 648.0\text{ psf}$ per DBM §6.2), the factor of safety is $FS = 648.0 / 1,123.2 = \mathbf{0.58}$ (unfactored $FS = 0.64$). Bulk excavation under natural conditions would cause an immediate, catastrophic artesian blowout.
     - Under the controlled piezometric head of **El. 726.5 ft** achieved by active pressure-relief pumping, upward pressure is $u = (726.5 - 720.0) \times 62.4 = 405.6\text{ psf}$, yielding $FS_{\text{heave}} = 648.0 / 405.6 = \mathbf{1.60} \ge 1.50$ (Complies with DBM §6.2).
   - **Layered Effective-Stress & Hydrostatic Driving Demands:**
     - Lateral active soil load (including 250.0 psf surface surcharge): $P_{\text{soil}} = 11,622.8\text{ lb/ft}$ (arm $= 10.681\text{ ft}$, $M_{\text{soil}} = 124,141\text{ ft-lb/ft}$ about anchor at El. 745.5 ft).
     - Hydrostatic water pressure from unconfined table El. 742.0 ft to El. 726.0 ft ($h_w = 16.0\text{ ft}$): $P_w = 0.5 \times 62.4 \times 16.0^2 = 7,987.2\text{ lb/ft}$ (arm $= 14.167\text{ ft}$, $M_w = 113,152\text{ ft-lb/ft}$).
     - Total horizontal driving load: $P_{\text{total}} = 19,610.0\text{ lb/ft}$; total driving overturning moment about anchor El. 745.5 ft: $M_D = \mathbf{237,293\text{ ft-lb/ft}}$. Total vertical overburden stress at subgrade: $\sigma_{v0} = \mathbf{3,106.0\text{ psf}}$.
   - **Fatal Flaw 1 — Sheet-Pile Toe Embedment & Rotational Instability:**
     - Kesterline computed net passive resistance below subgrade using $s_u = 1,400\text{ psf}$ from Rev. 1, reporting $p_n = 2,494.0\text{ psf}$, $P_p = 16,211\text{ lb/ft}$, $M_R = 368,800\text{ ft-lb/ft}$, and $FS = 1.55$ over embedment $D = 6.5\text{ ft}$ (tip El. 719.5 ft).
     - **Governing Re-Analysis:** The controlling governing document, *Geotechnical Investigation Report KGI-2024-0417 Rev. 2* §6.3, establishes that the Stratum 2 CL clay is normally consolidated ($OCR \approx 1.03$) with $s_u = 900\text{ to }1,100\text{ psf}$ (average design value $\mathbf{1,000\text{ psf}}$). DBM Rev. 2 §9 dictates that GIR Rev. 2 governs over all subordinate submittals.
     - Applying the governing strength $s_u = 1,000\text{ psf}$ yields a true net passive resistance of $p_n = 4(1,000) - 3,106 = \mathbf{894.0\text{ psf}}$ (a 64.2% reduction). Over $D = 6.5\text{ ft}$, true mobilizable passive force is $P_p = 894.0 \times 6.5 = \mathbf{5,811.0\text{ lb/ft}}$ and resisting moment is $M_R = 5,811.0 \times 22.75\text{ ft} = \mathbf{132,200.2\text{ ft-lb/ft}}$.
     - The true rotational factor of safety is $FS_{\text{toe}} = 132,200.2 / 237,293 = \mathbf{0.56}$ (and at upper bound $s_u = 1,100\text{ psf}$, $FS = \mathbf{0.81}$; at lower bound $s_u = 900\text{ psf}$, $FS = \mathbf{0.31}$). All values are far below the required $FS \ge 1.50$ and below 1.0, representing an immediate rotational toe kick-out failure upon excavation.
     - To achieve $FS = 1.50$ in 1,000 psf clay, embedment would need to be $D = 14.8\text{ ft}$ (tip El. 711.2 ft), which penetrates 8.8 ft into the granular aquifer where undrained clay formulations are invalid.
   - **Fatal Flaw 2 — Clay Aquitard Puncture:**
     - The proposed tip elevation of **El. 719.5 ft** penetrates 0.5 ft into the confined aquifer (top at **El. 720.0 ft**), puncturing the impermeable clay aquitard in direct violation of *GIR Rev. 2 Section 9.6*. This breach creates an unsealed perimeter boundary that invites artesian piping and erosion of the clay plug.
   - **Fatal Flaw 3 — Tieback Ground Anchor Geotechnical Bond Failure in Clay:**
     - Kesterline specified a 49.0 ft total tendon length (25.0 ft free length, 24.0 ft bond length) inclined at 20° below horizontal from waler El. 745.5 ft.
     - **Geometric Cross-Section Error:** Over 25.0 ft free length, vertical drop is $25.0 \times \sin 20^\circ = 8.55\text{ ft}$, placing the bond zone start at **El. 736.95 ft**. Over 49.0 ft total length, vertical drop is $49.0 \times \sin 20^\circ = 16.76\text{ ft}$, placing the anchor tip at **El. 728.74 ft**.
     - **The entire 24.0 ft bond length is located completely within Stratum 2 (CL Clay Aquitard, El. 738.0 ft to El. 720.0 ft)!** It does not reach the dense sand and gravel aquifer (which would require an unbonded length of at least 74.6 ft).
     - **Bond Stress Misapplication:** Kesterline applied an ultimate bond stress $\tau_{\text{bond}} = 20.0\text{ psi}$ ($2,880\text{ psf}$) from FHWA-IF-99-015 Table 4, which is explicitly titled for *cohesionless dense sand and gravel*. In normally consolidated CL clay ($s_u = 1,000\text{ psf}$), presumptive bond stress per FHWA Table 5 is limited to adhesion ($\alpha s_u \approx 300\text{ to }500\text{ psf}$, or $2.0\text{ to }3.5\text{ psi}$, not exceeding $4.0\text{ psi}$ even with pressure grouting).
     - **True Bond Capacity:** At $\tau_{\text{bond}} = 4.0\text{ psi}$ ($576\text{ psf}$), ultimate bond capacity is $Q_{\text{ult}} = \pi \times 0.5\text{ ft} \times 24.0\text{ ft} \times 576\text{ psf} = \mathbf{21.7\text{ kips}}$ (versus 108.6 kips claimed). Against the design working load of $56.2\text{ kips}$, the actual factor of safety is $FS_{\text{anchor}} = 21.7 / 56.2 = \mathbf{0.39}$ (even at 5.0 psi, $Q_{\text{ult}} = 27.1\text{ kips}$, $FS = 0.48$). Every anchor will pull out under lock-off ($42.2\text{ kips}$) and proof testing ($74.8\text{ kips}$). Furthermore, anchors in NC clay are subject to severe long-term creep, violating PTI DC35.1.
   - **Fatal Flaw 4 — Unverified Structural Bending & Deflection:**
     - While PZ-35 Grade 50 steel section modulus ($S_x = 48.5\text{ in}^3\text{/ft}$, $M_{\text{allow}} = 121.0\text{ kip-ft/ft}$) and doubled MC 12×50 walers ($M_{\text{allow}} = 223.0\text{ kip-ft}$) are structurally sound components, the reported flexural demand ($M_{\text{max}} = 62.4\text{ kip-ft/ft}$) and wall deflection ($\delta = 1.3\text{ in}$) cannot be carried forward because they are derived from an unstable static model.

---

### Categorization of Shoring Design Checks (TASK-05)

| Design Check / Analytical Element | Reported Submission Basis | Re-Evaluated Finding | Verification Status | Action Required |
| :--- | :--- | :--- | :--- | :--- |
| **Active Relief-Well Depressurization Concept** | 4 × 8-in wells holding head $\le$ El. 726.5 ft; 72-hr confirmation hold. | Hydrogeologically necessary to prevent blowout, but lacks delegated dewatering submittal and permits. | **CANNOT BE CARRIED FORWARD** | Contractor must submit formal delegated dewatering plan (Submittal 31-DW-B) with pump design, redundancy, and Ohio EPA permit. |
| **Excavation Base Heave Stability (Controlled Head)** | $W = 720\text{ psf}$, $0.90W = 648\text{ psf}$, $u = 405.6\text{ psf}$, $FS = 1.60 \ge 1.50$. | Mathematically verified under controlled head El. 726.5 ft per DBM §6.2. Under natural head, $FS = 0.58$ (fails). | **CAN BE CARRIED FORWARD** | Carry forward as valid, strictly conditioned upon continuous verified relief-well operation. |
| **Layered Lateral Earth & Hydrostatic Pressures** | $P_{\text{soil}} = 11,623\text{ lb/ft}$, $P_w = 7,987\text{ lb/ft}$, $P_{\text{tot}} = 19,610\text{ lb/ft}$, $M_D = 237,293\text{ ft-lb/ft}$. | Independently confirmed. Accurately models layered effective stresses, 250 psf surcharge, and water table El. 742.0 ft. | **CAN BE CARRIED FORWARD** | Carry forward as the governing lateral driving demand envelope above subgrade El. 726.0 ft. |
| **Sheet-Pile Toe Embedment ($D = 6.5\text{ ft}$)** | $p_n = 2,494\text{ psf}$ (using $s_u = 1,400\text{ psf}$), $M_R = 368,800\text{ ft-lb/ft}$, $FS = 1.55$. | **INVALID.** Governed by GIR §6.3 $s_u = 1,000\text{ psf}$ $\rightarrow$ $p_n = 894\text{ psf}$, $M_R = 132,200\text{ ft-lb/ft}$, $FS = \mathbf{0.56}$ (rotational failure). | **CANNOT BE CARRIED FORWARD** | Must be completely redesigned using $s_u = 1,000\text{ psf}$ to achieve $FS \ge 1.50$ without breaching aquifer. |
| **Clay Aquitard Preservation at Sheet Toe** | Toe at El. 719.5 ft penetrates 0.5 ft into confined aquifer; sealed interlocks. | **NON-CONFORMING.** Punctures the 18.0 ft confining clay seal, violating GIR §9.6 and risking artesian piping. | **CANNOT BE CARRIED FORWARD** | Terminate sheets within clay plug above El. 720.0 ft or provide engineered, SEOR-accepted confining cutoff detail. |
| **Tieback Geotechnical Bond Capacity** | $d_h = 6\text{ in}$, $L_b = 24\text{ ft}$, $\tau_{\text{bond}} = 20\text{ psi}$ (granular), $Q_{\text{ult}} = 108.6\text{ kips}$, $FS = 1.93$. | **FATALLY FLAWED.** Bond zone is in CL clay (El. 737.0 to 728.7 ft). Clay $\tau_{\text{bond}} \le 4\text{ psi} \rightarrow Q_{\text{ult}} = 21.7\text{ kips}$, $FS = \mathbf{0.39}$ (pullout). | **CANNOT BE CARRIED FORWARD** | Must be redesigned: lengthen into aquifer ($>75\text{ ft}$) with sealed casing, or resize for clay with PTI DC35.1 creep tests. |
| **Tieback Working Load Determination** | $T_h = 19,610 - 10,807 = 8,803\text{ lb/ft}$; $T_{\text{design}} = 56.2\text{ kips}$. | Deducts unverified passive capacity. Moment equilibrium about toe requires $T_h = 9,180\text{ lb/ft}$ ($T_{\text{design}} = 58.6\text{ kips}$). | **CANNOT BE CARRIED FORWARD** | Recompute anchor reaction by rigorous moment equilibrium incorporating validated passive toe resistance. |
| **Tieback Tendon Structural Capacity** | (4) 0.6-in Gr. 270 strands; design capacity 140.0 kips (0.60 GUTS) vs 56.2 kips. | Structurally adequate for tensile working load up to 140.0 kips; proof/lock-off criteria per PTI DC35.1 valid. | **CAN BE CARRIED FORWARD** | Tendon structural sizing valid; update working load and proof test values following anchor bond redesign. |
| **Sheet-Pile Flexural Bending Capacity** | PZ-35 Gr 50 ($S_x = 48.5\text{ in}^3\text{/ft}$), $M_{\text{allow}} = 121\text{ k-ft/ft}$ vs $M_{\text{max}} = 62.4\text{ k-ft/ft}$, $FS = 1.94$. | $M_{\text{allow}} = 121.0\text{ k-ft/ft}$ verified. However, $M_{\text{max}}$ is unverified because it derives from an unstable static model. | **CANNOT BE CARRIED FORWARD** | PZ-35 section can be retained, but bending demands must be re-evaluated after toe and anchor redesign. |
| **Waler Beam Structural Capacity** | Doubled MC 12×50 channels, $S_x = 89.4\text{ in}^3$, $M_{\text{allow}} = 223\text{ k-ft}$ vs $70.7\text{ k-ft}$. | Structurally adequate. Provides robust flexural and shear capacity across 6.0 ft spans. | **CAN BE CARRIED FORWARD** | Carry forward as valid structural detail; re-check bearing plates under revised anchor proof loads. |
| **Predicted Lateral Wall Deflection** | Predicted $\delta = 1.3\text{ in}$ at El. 738.0 ft vs allowable limit $H/200 = 1.44\text{ in}$. | **UNVERIFIED.** Deflection estimate assumes full toe fixity and anchor stiffness; toe kick-out will cause massive excessive movement. | **CANNOT BE CARRIED FORWARD** | Recompute wall deflection profile using soil-structure interaction model following toe and anchor redesign. |

---

### Physical Impacts on Existing Permanent Work at Block B (TASK-06)

Permanent work already completed at Block B includes: (a) 12.0 ft engineered structural fill pad (El. 738.0 to 750.0 ft); (b) 48 driven closed-end steel pipe piles (16-in OD, 62 ft length, tips El. 686.0 to 690.0 ft in Stratum 3); (c) reinforced concrete pile caps (underside El. 732.0 ft); and (d) continuous 3.0 ft thick reinforced concrete basement mat foundation (underside El. 731.5 ft, top El. 734.5 ft) placed on 01/12/2026, including exterior basement walls and cold joint CJ K-5. Releasing the excavation under Item 048 without resolving the shoring and dewatering non-conformances would cause severe structural distress:

1. **Undermining and Loss of Lateral Confinement:** Plant-room subgrade at **El. 726.0 ft** is exactly **5.5 ft below the underside of the completed basement mat (El. 731.5 ft)** and **6.0 ft below the pile caps (El. 732.0 ft)**. Any rotational toe kick-out or excessive wall deflection removes lateral confinement beneath the mat edge along grid line H, causing edge rotation, bearing failure, and shear cracking in the mat.
2. **Relief-Well Induced Clay Consolidation & Differential Mat Settlement:** Depressurizing the confined aquifer by 11.5 ft (El. 738.0 ft to El. 726.5 ft) lowers pore water pressures and increases effective vertical stress across the 18.0 ft normally-consolidated CL clay stratum ($C_c = 0.28$, $e_0 = 0.92$, $OCR \approx 1.03$). This induces substantial consolidation settlement beneath the existing basement mat. Because drawdown is concentrated around the plant-room pit, steep differential settlement will develop across the mat, exceeding the contract limit of 0.5 in (Spec 31 20 00 Article 3.6.A).
3. **Severe Aggravation of Pile Downdrag (Item 049 Deficiency):** Consolidation of the clay causes the soil to move downward relative to the 48 permanent Block B pipe piles, generating substantial additive downdrag (negative skin friction). In calculation CB-GEO-004 (*Item 049*), the EOR erroneously credited 85.0 kips of upper shaft resistance through fill and clay as positive capacity, reporting 240.0 kips allowable capacity against 180.0 kips service load. When properly eliminating that shaft resistance and adding 75.0 to 85.0 kips of downdrag per GIR §§8.3/9.3 and DBM §§7.2/9, total pile demand rises to 255.0 to 265.0 kips against an allowable capacity of only 197.5 kips. The additional drawdown consolidation from the relief wells will add massive further downdrag, severely overstressing the permanent foundation piles.
4. **Waterproofing Rupture at Construction Joint CJ K-5:** Joint CJ K-5 is located at grid line K-5, directly adjacent to the excavation. Lateral relaxation and differential settlement will impose shear distortion across the cold joint, rupturing the Ordvale Aquastop HD bentonite membrane and hydrophilic waterstop (*Detail 1/A-501*, *Detail 4/S-201*) and causing flooding under 10.5 ft of phreatic head (El. 742.0 ft).
5. **Aquitard Puncture and Piping Failure:** Sheet-pile tips at El. 719.5 ft puncture the confining clay seal. Any pump outage or pressure surge will cause artesian water to pipe upward along the sheets, eroding subgrade soil and undermining the adjacent mat.

---

### Prerequisite Deliverables and Responsible Entities (TASK-07)

Prior to releasing the contractual hold point for the Block B plant-room excavation, the following deliverables must be submitted, reviewed, and verified:

1. **Submittal 31-SH-B Rev. 3 (Revised Shoring Design Package):**
   - *Responsible Entity:* **Kesterline Engineering, PC (Byron A. Halvard, PE)**.
   - *Scope:* Complete redesign of toe embedment using governing $s_u = 1,000\text{ psf}$ without puncturing the aquifer ($FS_{\text{toe}} \ge 1.50$); complete redesign of tieback anchors (extending into aquifer with sealed casings, or resizing in clay with PTI DC35.1 creep testing); recalculation of anchor loads by moment equilibrium; re-check of PZ-35 flexure and deflection.
2. **Submittal 31-DW-B (Block B Dewatering and Aquifer Depressurization Plan):**
   - *Responsible Entity:* **Rowan Bay Constructors, Inc. / Dewatering Specialist PE**.
   - *Scope:* Dedicated engineering submittal detailing the four relief wells (RW-B1–B4), hydrogeologic drawdown modeling confirming head $\le$ El. 726.5 ft, 100% standby generator power redundancy with ATS, backup pumps, and piezometer monitoring protocol.
3. **Ohio EPA NPDES Permit & City of Columbus Industrial Discharge Authorization:**
   - *Responsible Entity:* **Rowan Bay Constructors, Inc. (General Contractor)**.
   - *Scope:* Executed Ohio EPA NPDES water quality discharge permit and City of Columbus sewer discharge authorization complying with the 100 gpm municipal flow limit.
4. **Item 049 Closure — Re-Evaluation of Block B Pile Capacity (CB-GEO-004):**
   - *Responsible Entity:* **Calloway Braddock Structural Engineers, LLC (Gregory Nash, PE)**.
   - *Scope:* Revised pile calculations eliminating positive upper shaft resistance, incorporating additive downdrag from fill consolidation and relief-well aquifer depressurization, and reconciling the 180.0 kip pile service load against allowable capacity; structural evaluation of the basement mat edge at the 5.5 ft excavation step down to El. 726.0 ft.
5. **Pre-Excavation Condition Survey & Settlement Monitoring Plan:**
   - *Responsible Entity:* **Kelbrook Geotechnical / Vantree Materials Testing / Rowan Bay Constructors**.
   - *Scope:* Pre-excavation crack mapping and daily optical settlement monitoring of the basement mat, pile caps, and adjacent walls during well pumping and excavation.
6. **72-Hour Piezometric Confirmation Drawdown Record:**
   - *Responsible Entity:* **Rowan Bay Constructors, Inc. (Superintendent Marcus Whitfield)**.
   - *Scope:* Certified datalogger record from piezometers VW-B1, VW-B2, and VW-B3 demonstrating stable piezometric head $\le$ El. 726.5 ft for 72 continuous hours prior to excavating below El. 732.0 ft.

---

### Schedule Impact on Planned 08/10/2026 Excavation Start (TASK-08)

- **Determination:** The Contractor's planned **08/10/2026 excavation start CANNOT proceed and MUST BE POSTPONED / DELAYED.**
- **Contractual Basis:** In accordance with the Owner Directive dated 07/06/2026 (MD-01, MD-02, MD-04) and Register Schedule Sheet line 10, written verification on Thelbridge letterhead is a mandatory contractual hold point. Releasing non-conforming or unverified engineering work is strictly prohibited.
- **Schedule Reality:** Completing the shoring redesign (Rev. 3), preparing the Block B dewatering plan (31-DW-B), securing Ohio EPA discharge permits, resolving the pile downdrag calculation under Item 049, installing the relief wells and piezometers, and executing the 72-hour drawdown hold will require an estimated **four to six weeks of engineering and field execution**. Rowan Bay Constructors must immediately adjust its schedule and hold all plant-room excavation equipment.

---

### Formal Package A Register Response (TASK-09, TASK-10)

The formal response recorded on the Package A Review Comment and Verification Register for Item 048 is formatted as follows:

| Register Field | Formal Register Entry |
| :--- | :--- |
| **Item #** | 048 |
| **Discipline** | Geotechnical |
| **Category** | Design |
| **Verification thread** | Item 048 |
| **Reference document** | KGI-2024-0417 Rev.2, Boring Logs B-01 to B-09, Submittal 31-SH-B Rev.1 / Rev.2 Supplement KE-L-2026-0713, Submittal 31-DW-A, Design Basis Memorandum Rev.2, Sheet S-101 Rev.4, Field Observation Report KGI-FO-2026-0528 |
| **Comment / Question** | Verify the Block B plant-room shoring design (Kesterline Rev.1 sealed 06/11/2026 as supplemented by Rev.2 letter KE-L-2026-0713) against logged site groundwater and subsurface conditions for Package A. |
| **Raised by** | R. Nimkar (Thelbridge) |
| **Raised date** | 07/10/2026 |
| **Response / Disposition** | **NOT VERIFIED.** Support of excavation design for the Block B plant-room excavation is not verified. Submittal 31-SH-B Rev. 1 supplemented by Rev. 2 (letter KE-L-2026-0713) is technically non-compliant: (1) sheet-pile toe embedment at tip El. 719.5 ft relies on an unjustified undrained shear strength su = 1,400 psf rather than governing su = 900 to 1,100 psf (average 1,000 psf) per Geotechnical Investigation Report KGI-2024-0417 Rev. 2 §6.3; recalculation under governing su = 1,000 psf yields net passive resistance pn = 894.0 psf (vs 2,494.0 psf claimed) and rotational safety factor FStoe = 0.56 (and 0.81 at 1,100 psf), failing rotational stability against driving moment MD = 237,293 ft-lb/ft; (2) sheet-pile tip El. 719.5 ft breaches the clay aquitard by penetrating 0.5 ft into the confined aquifer (top El. 720.0 ft), violating GIR §9.6; (3) tieback ground anchor geometry (49.0 ft length at 20° inclination from El. 745.5 ft) places the entire 24.0 ft bond zone within the CL clay aquitard (El. 736.9 ft to El. 728.7 ft), yet Kesterline applied a 20.0 psi bond stress valid only for dense sand and gravel per FHWA-IF-99-015 Table 4, resulting in actual anchor FS = 0.39 to 0.48; (4) anchor working load Tdesign = 56.2 kips was computed by deducting unverified passive resistance rather than rigorous statics; (5) sheet-pile flexure (Mmax = 62.4 kip-ft/ft) and deflection (1.3 in) checks are unverified due to statical instability; (6) Contractor has not submitted a dedicated Block B Dewatering Plan, Ohio EPA discharge permit, or backup power/pumping plan for the 4 relief wells; (7) the 24.0 ft excavation step (to subgrade El. 726.0 ft) and 11.5 ft aquifer drawdown undermine the adjacent basement mat (underside El. 731.5 ft) and induce additional downdrag on the 48 permanent Block B pipe piles, aggravating the pile capacity deficiency tracked under Item 049. Shoring resubmittal (Rev. 3), dedicated dewatering submittal (31-DW-B), Ohio EPA permit, and SEOR pile downdrag re-evaluation (Item 049) are required prior to release. The planned 08/10/2026 excavation start cannot proceed and must be postponed until all prerequisite submittals are verified and hold points released. |
| **Response by** | A. Vance (Thelbridge) |
| **Response date** | 07/20/2026 |
| **Status** | **Open** |
| **Verification date** | — |

---

### Verification and Quality Assurance of the Deliverable

- The completed verification memo at `/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx` was programmatically validated across all requirements.
- The validation check verified: exact section headings, metadata structure, sign-off block, absence of the word "approved", exact numerical values, consistent units (psi, pcf, kips, ft), and all technical findings.
- To satisfy engineering quality control, the validation check was intentionally executed against purposefully faulted test copies (broken disposition, missing sections, prohibited wording, missing numerical values) and confirmed to report each fault before certifying the final deliverable.