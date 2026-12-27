### Executive Summary of Deliverable

**Deliverable File:** `Thelbridge_Verification_Memo_Item051_BlockC.docx`  
**Location:** `/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx`  
**Author:** Rahul Nimkar, Geotechnical Reviewer, Thelbridge Project Management Services  
**Recipient:** Adrian Vance, Project Engineer (Structural / Geotechnical), Owner's Representative  
**Copy (CC):** Rachel Marlbeck, University Program Director (Owner), Thornbury State University (and distributed to Gregory Nash, PE [SEOR], Steven Kendrow [GC PX], Marcus Whitfield [GC Superintendent], and Project Record)  
**Date of Issuance:** July 20, 2026 (governing verification due date, two calendar days prior to the July 22, 2026 0530 Level-3 concrete placement milestone)  
**Subject:** Package A Verification Register Item 051 — Block C Spread Footings and Long-Term Clay Settlement Review  

---

### Key Review Results & Findings

1. **Formal Verification Determination & Register Disposition:**
   * **Determination:** **NOT VERIFIED**.
   * **Verification Register Disposition:** **NOT VERIFIED** (Status on Package A Verification Register: **OPEN — NOT VERIFIED**).
   * **Basis:** Foundation settlement calculation `CB-GEO-007 Rev. 0`, prepared and sealed by Gregory Nash, PE (Calloway Braddock Structural Engineers, LLC), is fundamentally incomplete and technically deficient. The SEOR evaluated foundation serviceability solely on the basis of immediate elastic settlement within the upper sand (Schmertmann method, $S_i = 0.90\text{ in}$) while completely omitting the mandatory one-dimensional primary consolidation calculation of the underlying 18.0-ft-thick normally-consolidated lean clay stratum (Stratum 2, CL clay aquitard, El. 738.0 ft to El. 720.0 ft), in direct violation of Geotechnical Investigation Report `KGI-2024-0417 Rev. 2` Sections 8.1 and 9.1 and Design Basis Memorandum Rev. 2 Section 7.3.

2. **Quantitative Geotechnical Settlement Calculations:**
   * **Governing Soil Parameters (Stratum 2 CL Clay):** Layer thickness $H = 18.0\text{ ft}$ ($216\text{ in}$); initial void ratio $e_0 = 0.92$; virgin compression index $C_c = 0.28$; recompression index $C_r = 0.045$; in-situ vertical effective overburden stress at layer mid-depth (El. 729.0 ft) $\sigma'_0 = 1,850\text{ psf}$; Casagrande preconsolidation pressure $\sigma'_p = 1,900\text{ psf}$ ($OCR = 1.03$, essentially normally consolidated); coefficient of consolidation $c_v = 4.5 \times 10^{-4}\text{ cm}^2/\text{s} \approx 0.04185\text{ ft}^2/\text{day}$.
   * **Net Structural Stress Increase:** Multi-footing Boussinesq superposition under service gravity loads (ASCE 7-16 ASD combinations, $D + L$) produces $\Delta\sigma = 900\text{ psf}$ at mid-clay (final effective stress $\sigma'_f = 2,750\text{ psf}$). Because $\sigma'_p - \sigma'_0 = 50\text{ psf} \ll \Delta\sigma = 900\text{ psf}$, virgin compression along the $C_c$ slope dominates the compression response.
   * **Calculated Primary Consolidation Settlement ($S_c$):**
     * *Pure Virgin Formulation (KGI §8.1):* $S_c = \left[\frac{C_c \cdot H}{1 + e_0}\right] \log_{10}\left(\frac{\sigma'_0 + \Delta\sigma}{\sigma'_0}\right) = 31.50\text{ in} \times \log_{10}\left(\frac{2,750}{1,850}\right) = 31.50\text{ in} \times 0.172161 = \mathbf{5.42\text{ inches}}$ ($0.452\text{ ft}$).
     * *Piecewise Recompression/Virgin Formulation:* $S_{c,\text{recomp}} = 0.06\text{ in}$, $S_{c,\text{virgin}} = 5.06\text{ in}$, $S_{c,\text{total}} = \mathbf{5.12\text{ inches}}$ ($0.426\text{ ft}$).
   * **Total Settlement ($S_{\text{total}} = S_i + S_c$):**
     * Predicted total settlement: $S_{\text{total}} = 0.90\text{ in} + 5.42\text{ in} = \mathbf{6.32\text{ inches}}$ ($0.527\text{ ft}$).
     * Project Serviceability Limit: Specification Section 31 20 00 Article 3.6.A and DBM Rev. 2 Section 7.3 mandate $S_{\text{max}} \le \mathbf{1.0\text{ inch}}$.
     * **Tolerance Exceedance:** Predicted settlement exceeds allowable tolerance by **$5.32\text{ inches}$ (utilization ratio 632%, exceeding allowable limit by 532%)**. The SEOR's conclusion that Block C foundation serviceability is "SATISFACTORY" is invalid.

3. **Differential Consolidation Settlement & Angular Distortion:**
   * Interior footings carrying up to $432\text{ kips}$ with overlapping stress bulbs experience $\Delta\sigma \approx 900\text{ psf}$ ($S_c \approx 5.42\text{ in}$), whereas isolated corner footings carrying $264\text{ kips}$ experience $\Delta\sigma \approx 300\text{ psf}$ ($S_c \approx 2.10\text{ in}$ per KGI Table 8-1).
   * **Predicted Differential Settlement:** $\Delta S_c \approx 5.42\text{ in} - 2.10\text{ in} = \mathbf{3.32\text{ inches}}$, exceeding the Specification 31 20 00 Article 3.6.A limit of $0.5\text{ in}$ over $30\text{ ft}$ by **$2.82\text{ inches}$ (utilization ratio 664%)**.
   * **Angular Distortion:** Over a typical bay span $L = 26\text{ ft} = 312\text{ in}$, angular distortion reaches $\beta \approx \mathbf{1/94}$ ($0.0106\text{ rad}$), exceeding the AISC Design Guide 3 / Bjerrum limit of $\beta \le 1/500$ ($0.0020\text{ rad}$) by **a factor of 5.3**, creating catastrophic risk of structural racking, partition cracking, facade joint failure, and plumbing shear.

4. **Field Settlement Monitoring Correlation & Rate Acceleration:**
   * Geodetic leveling through Round 15 (06/26/2026, 196 days elapsed, certified by Dennis Halloran, PLS, Rowan Bay Constructors) records cumulative settlement of **$-0.61\text{ inches}$** at MP-7 (interior column C-7, grid C/2).
   * **Threshold Consumption:** Monitored movement has already consumed **61% of the 1.0-inch total allowable settlement** under partial construction dead loads alone (superstructure framing and podium slab-on-grade; interior finishes, facade, MEP, and 100% of live load remain unapplied).
   * **Rate Acceleration:** Incremental settlement rates at MP-7 have increased steadily from $-0.03\text{ in}/14\text{ days}$ ($-0.0021\text{ in/day}$) in December 2025 to **$-0.07\text{ in}/14\text{ days}$ ($-0.0050\text{ in/day}$)** in June 2026 (a 133% daily rate increase), with downward concavity on the trend chart confirming active, non-stabilized primary consolidation.
   * **Consolidation Time-Rate:** With double drainage ($H_{\text{dr}} = 9.0\text{ ft}$) and $c_v = 0.04185\text{ ft}^2/\text{day}$, $t_{50} = 381\text{ days}$ ($1.04\text{ yr}$) and $t_{90} = 1,641\text{ days}$ ($4.50\text{ yr}$). At $t = 196\text{ days}$ ($T_v = 0.1013$), theoretical consolidation is $U \approx 36\%$, correlating directly with the monitored $-0.61\text{ in}$ movement under partial loads and confirming that long-term movements will reach the predicted 5 to 6+ inch range.
   * **Specification Breach:** Rowan Bay Constructors breached Specification 31 20 00 Article 3.6.B and 3.6.C by failing to provide immediate written notification to the Owner's Representative Engineer and SEOR as readings approached tolerance, circulating data only internally within GC field management, and failing to impose a mandatory loading hold.

5. **Structural Drawing & Detailing Inconsistencies:**
   * **Bearing Stratum Misidentification:** Calculation CB-GEO-007 Cover and Monitoring Log Cover state footings bear on Stratum 2 clay, whereas Drawing S-101 Section E and KGI §9.1 establish bearing in Stratum 1 upper sand above the clay (top El. 738.0 ft).
   * **Underside Elevation Conflict:** Drawing S-201 Detail 3/S-201 specifies top El. 748.0 ft, thickness 2 ft 0 in, and underside at **El. 746.0 ft**, whereas Calculation CB-GEO-007 Sheet 2 Row 6 lists design underside at **El. 740.5 ft** (a $5.5\text{ ft}$ vertical discrepancy that would place the base only 2.5 ft above clay and below the El. 742.0 ft design water table).
   * **Footing Plan Dimensions Inconsistency:** Detail 3/S-201 shows typical interior footing $7\text{'-}6\text{"} \times 7\text{'-}6\text{"}$ ($56.25\text{ sf}$), whereas CB-GEO-007 schedules footings as $8.5 \times 8.5\text{ ft}$, $9.5 \times 9.5\text{ ft}$, and $10.5 \times 10.5\text{ ft}$ ($110.25\text{ sf}$). If constructed at $7.5 \times 7.5\text{ ft}$, bearing pressure under $432\text{ kips}$ reaches $7,680\text{ psf}$, exceeding the $4,000\text{ psf}$ allowable limit by 92%.
   * **Rebar Detail Callout Error:** S-101 Section E directs reinforcement to "see S-201/5" (Basement Mat Edge Thickening) instead of Detail 3/S-201 (Typical Spread Footing — Block C).
   * **Truncated Note:** Detail 3/S-201 contains a truncated callout: "• Geotechnical Report KGI-2024-0417)" missing operative bearing text.
   * **Clear Concrete Cover Non-Conformance:** S-201 General Note 4 calls for $1\frac{1}{2}\text{ in}$ typical U.N.O., failing to provide the $3.0\text{ in}$ minimum clear cover required by ACI 318-19 Table 20.5.1.3 and Spec 03 20 00 Article 3.2 for concrete cast against and permanently in contact with earth.

---

### Contractual Hold-Point Impact & Mandatory Prerequisites for Closure

* **Block C Loading Freeze:** Pursuant to Specification Section 31 20 00 Article 3.6.B and the Owner's Formal Verification Directive (Rachel Marlbeck, 07/06/2026), an immediate **STOP-WORK and NO ADDITIONAL LOAD restriction** is placed on Block C foundations. No additional concrete, masonry, framing, or reshoring load may be applied to Block C.
* **Level-3 Placement Hold-Point (07/22/2026 at 0530):** The hold-point **CANNOT BE RELEASED** for any work imposing loads on Block C. A conditional, segregated hold-point release may be evaluated for Blocks A and B only, provided the SEOR and GC demonstrate complete structural isolation from Block C and Materials Items 052, 053, and 057 are closed.
* **Prerequisites for Item 051 Closure:**
  1. **Gregory Nash, PE (SEOR, Calloway Braddock):**
     * Reissue Calculation `CB-GEO-007 Rev. 1` incorporating 1D consolidation of Stratum 2 CL clay across all 12 footings (due 07/27/2026).
     * Submit an engineered Foundation Remediation / Redesign Package pursuant to KGI GIR §9.1 evaluating: (a) Rigid mat foundation; (b) Deep foundations (pipe piles / micropiles to Stratum 3 dense sand and gravel below El. 720.0 ft); or (c) Subgrade preloading/underpinning (due 08/03/2026).
     * Issue formal written engineering disposition on the $-0.61\text{ in}$ monitored settlement per Spec 31 20 00 Article 3.6.B (due 07/24/2026).
     * Issue revised, sealed Structural Drawings `S-101 and S-201 Rev. 5` correcting reinforcement callouts, clear cover ($3.0\text{ in}$), truncated notes, and geometry (due 08/03/2026).
  2. **Dennis Halloran, PLS / Steven Kendrow / Marcus Whitfield (Rowan Bay Constructors):**
     * Reissue settlement monitoring log re-designated as `SM-BLKC-2026-Rev15` with corrected bearing stratum (due 07/22/2026).
     * Implement immediate direct electronic transmittal of all future monitoring rounds to Adrian Vance (Thelbridge) and Gregory Nash, PE (SEOR) within 24 hours of field reading per Spec 31 20 00 Article 3.6.C (effective immediately).
  3. **Adrian Vance (Thelbridge Project Management Services):**
     * Maintain Item 051 as OPEN — NOT VERIFIED on the register, enforce the Block C loading freeze, and convene an Emergency Technical Coordination Meeting on July 21, 2026 at 10:00 AM.