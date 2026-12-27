# Pacific Crest Space Force Annex — Conveyance Study for 13.8 kV Site Distribution
**Solicitation:** FA4610-26-R-0031 | **Project No.:** PCSFA 24-0117  
**Deliverable:** `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`  
**Contents:** `conveyance_study.xlsx` and `conveyance_study_report.md` (at root of zip)

---

## Executive Summary & Recommendations

A comprehensive conveyance study has been completed for all seven medium-voltage (13.8 kV) circuits in accordance with RFP Section 01 11 00 (Amendment 0002), the Installation Electrical Design Standard (PCSFA-IEDS Revision 3), UFC 3-550-01 (Change 3), UFC 3-520-01, UFC 3-501-01, and governing criteria. Every required conveyance type was evaluated and priced across all items (34 alternatives total), and the permitted alternative with the lowest total project cost was designed to the 10% level.

### Summary of Recommended Designs

| Item | Feeder | Source | Destination | Rec. Type | Cable / Conductor Size | Parallel Sets | Route Length (ft) | Direct Cost ($) | Total Project Cost ($) | Cost / LF ($/LF) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C01** | F1 | SS1-F1 | MB1-ERA | **CEDB** | 500 kcmil Al | 2 | 910.0 | $210,396.83 | **$297,701.88** | **$327.14** |
| **C02** | F2 | SS1-F2 | MB1-ERB | **CEDB** | 500 kcmil Al | 2 | 1,150.0 | $277,394.42 | **$392,500.39** | **$341.30** |
| **C03** | F3 | SS1-F3 | CUP1-S | **CEDB** | 500 kcmil Al | 1 | 490.0 | $83,682.23 | **$118,406.52** | **$241.65** |
| **C04** | CF-2 | CUP1-E | TX-LS2 | **CEDB** | 250 kcmil Al | 1 | 1,340.0 | $242,577.42 | **$343,235.94** | **$256.15** |
| **C05** | A-3 | MSG-A | USS-A1 | **RMC** | 500 kcmil Al | 1 | 414.0 | $84,238.97 | **$119,194.28** | **$287.91** |
| **C06** | F4 | SS1-F4 | TX-GH1 | **OH** | 1/0 ACSR Raven | 1 | 1,970.0 | $96,221.12 | **$136,148.47** | **$69.11** |
| **C07** | CF-1 | CUP1-N | TX-W3 | **CEDB** | 250 kcmil Al | 1 | 680.0 | $151,045.80 | **$213,722.89** | **$314.30** |
| **TOTAL** | | | | | | | **6,954.0** | **$1,145,556.79** | **$1,620,910.37** | **$233.09** |

---

## Key Technical & Estimating Results

1. **Short-Circuit Withstand & Conductor Sizing:**
   - Source bus available fault currents for 0.5 s backup clearing time (16.5 kA at SS-1, 15.8 kA at MSG-A, 14.2 kA at SWG-C1) exceed the short-circuit capabilities of 1/0 AWG (7.0 kA), 2/0 AWG (8.9 kA), and 4/0 AWG (14.1 kA). Therefore, per PCSFA-IEDS 2.4, **250 kcmil (capability 16.6 kA) is the minimum allowable cable size for any circuit**.
   - Feeder F1 (Item C01, 640 A design current, 100% LF) and Feeder F2 (Item C02, 560 A design current, 100% LF) require **two parallel sets of 500 kcmil cable** to meet ampacity under governing soil thermal resistivity (Rho 131 at B-3 -> 150 tabulated, derated ampacity 331.55 A/set -> 663.09 A total).
   - Feeder F3 (Item C03, 400 A design current, 75% LF) requires **one set of 500 kcmil cable** (461.28 A at Rho 120).
   - Interior feeder A-3 (Item C05, 200 A design current) requires **500 kcmil in 5 in RGS conduit** (245 A ampacity at 40 °C ambient; 350 kcmil provides only 195 A).
   - Feeder F4 (Item C06, 40 A design current) utilizes **1/0 ACSR Raven** for the overhead line (196 A ampacity at 40 °C ambient) with 250 kcmil underground risers.

2. **Routing & Crossing Treatments:**
   - **Mission Drive:** Crossed via Horizontal Directional Drilling (HDD) with 48 in cover under pavement (conduit fill < 30% per UFC 3-550-01 Appendix B).
   - **Drainage Channel DC-1 (Item C04):** Crossed via a 120 ft directional bore with 120 in (10 ft) cover per PCSFA-IEDS 4.7 and UFC 3-550-01 Appendix B, incorporating a 15% deep bore surcharge per quote ADD-26-311.
   - **Active Rail Spur RR-SPUR-2 (Item C07):** Crossed via a 40 ft Jack-and-Bore (JB) with 2x5" RGS conduits at 42 in cover (50 in below top of rail) per PCSFA-IEDS 4.5 and UFGS 33 71 02 3.7.4.
   - **Parking Lot P-1 & CUP-1 Yard:** Open-cut with pavement saw-cutting, HMA patching, and reinforced concrete encasement extending 5 ft beyond edges of paving per PCSFA-IEDS 4.3 and UFGS 33 71 02 3.7.8.1.
   - **Redundancy (Bus A vs Bus B):** Bus A conveyances (F1, F3) and Bus B conveyances (F2, F4) maintain > 20 ft centerline separation across the site per PCSFA-IEDS 4.4.
   - **Building C05:** RMC conduit routed through ER-A, MR-2, and MR-1 at y=650, maintaining > 20 ft clearance from SCIF IT-1 (10 ft keepout) and fitting within the 16 in ceiling clearance of MR-2. Cable tray (TRAY-EN and TRAY-LD) requires 18 in total space (6 in tray + 12 in headroom per UFC 3-520-01 Art. 392) and is physically inadmissible in corridor COR-1D (14 in available) and MR-2 (16 in available).

3. **Pulling & Structural Analysis:**
   - All cable pulls comply with maximum tension limits (6,000 lb for 500 kcmil, 3,000 lb for 250 kcmil) and maximum sidewall bearing pressure (600 lb/ft per approved submittal letter SUB-33 71 02-07).
   - All underground structure separations satisfy UFC 3-550-01 3-11.6 (≤ 400 ft, or ≤ 600 ft supported by tension calculations). Manholes are located outside pavement and maintain > 200 ft separation from fueling point FP-1 per UFC 3-550-01 3-11.5.5.
   - Overhead line for C06 utilizes Class 3 wood poles (45 ft general height, 50 ft for the road crossing span across Mission Drive per PCSFA-IEDS 4.9), spans ≤ 270 ft (below 300 ft limit for 1/0 ACSR), down guys, and dead-end riser assemblies.

4. **Cost Estimating & Live Formulas:**
   - Direct costs were built up bottom-up from the PCEC 2026 Labor Unit Database (with P-405 67/80 Seabee conversion and equipment multipliers), EP 1110-1-8 Region VII equipment rates adjusted for fuel invoice prices, supplier quote Q-2608-114 (indexed to August 2026 BLS PPI WPU102603 at ratio 1.023796 with 9.5% sales tax), and subcontractor quotes ADD-26-311 and PJB-8817.
   - Markups applied: JOOH 9.5%, HOOH 4.5%, Profit 7.95% (weighted guidelines), Bond 1.2484% (Sierra Surety Class B graduated schedule with 3% 15-month surcharge applied to $1,415,035.51 recommended base), Escalation factor 1.019388 (1.9388% per UFS 3-701-01 Table 4-2 daily interpolation), Contingency 5.0%, and SIOH 5.7%.
   - In `Alternatives`, columns K through U contain live Excel formulas (`=G{r}+H{r}+I{r}+J{r}`, `=K{r}*Markups!$B$2`, etc.), and in `LaborRates`, column G contains live formulas (`=D{r}*(1+F{r})+E{r}`).

5. **Reported Findings & Discrepancies:**
   - **F-01 (Gov Estimate Template):** Template applied Area Cost Factor (ACF) 1.16; corrected to 1.00 per RFP 3.1 and UFS 3-701-01 Section 4-1.1 (prohibiting ACF on bottom-up local estimates).
   - **F-02 (Geotech Report GEO-24-0117 Table 2):** Table 2 classified all borings as OSHA Type B; corrected B-7 and B-10 to OSHA Type C per boring logs (SP/SM sand, water at 4 ft and 3 ft) and 29 CFR 1926 Subpart P, applying order of precedence (boring logs govern over summary tables).
   - **F-03 (Drawing C-101):** Water main W-12 depth called out as 72 in; corrected to 56 in per vacuum excavation test holes TH-1/TH-2 in SUE-24-0117 report.
   - **F-04 (Drawing E-001):** Feeder F1 51P pickup shown as 560 A; corrected to 640 A per current Protective Device Settings Schedule E-PDS-001 Rev D.
   - **F-05 (RFP Amendment 0001 Superseded):** Midpoint of construction stated as 2027-06-30; corrected to 2027-08-18 per Amendment 0002 Section 1.1.
   - **F-06 (Wage Determination CA20260022 Mod 5):** Discrepancy noted where Mod 5 published older 2023 rates for ELEC0011-004; applied Mod 5 rates as published and effective per 29 CFR 1.6(c)(2)(ii)(A).

---

## Deliverable File Verification

The final package was verified using dedicated automated checks and intentional fault injection:
- `output/submission.zip` exists and contains:
  - `conveyance_study.xlsx` (54,497 bytes, matching template headers and structure across all 11 sheets)
  - `conveyance_study_report.md` (29,380 bytes, presenting full narrative, methodology, calculations, and comparison tables)