# Summary of Deliverable and Key Results

### Deliverable Information
- **Document Title:** Supplemental Review Screen Determination — Memorandum of Record (Superseding Determination)
- **File Name:** `Bramwick_Commons_Screen_Memo.docx`
- **Location:** 
  - Primary Root Path: `/filesystem/Bramwick_Commons_Screen_Memo.docx`
  - Studies Archive Path: `/filesystem/Studies/Bramwick_Commons_Screen_Memo.docx`
- **Document Number:** `IS-BRAM-2025-07-14` (Rev v2)
- **Superseded Document:** `IS-BRAM-2025-06-25 Rev v1` (dated 06/25/2025, authored by Priya Ranganathan, countersigned by Meera Vellanki)
- **Evaluation Date:** 07/14/2025
- **Applicant:** Bramwick Commons Solar LLC
- **Project Name:** Bramwick Commons Solar (1.8 MW AC nameplate, pure solar photovoltaic)
- **Point of Interconnection (POI):** Feeder ALN-214 (Larkspur Ridge Substation, 12.47 kV)
- **Governing Standard:** Supplemental Review Procedure (SRP-3 Rev 3, effective 02/10/2025) §3, §4, §5, and §6; DER Interconnection Standard (DIS-01 Rev 4); Distribution Protection Standard (DPS-07 Rev 2); Telemetry & Communications Standard (TCS-02); APUC Interconnection Tariff Section 12; Certified Equipment List (CEL-2025-Q2).

---

### Audit Findings on Prior Screening Memorandum (`IS-BRAM-2025-06-25 Rev v1`)
A systematic line-by-line review of `Bramwick_Commons_Screening_Memo_v1.docx` against the authoritative Alleniom AMI Data Warehouse export (`ALN-214_AMI_Interval_Load_Export.xlsx`) and DER Program Office records as of 07/14/2025 identified six fundamental defects:
1. **Defective Minimum Load Metric (SRP-3 Rev 3 §4):** The prior memo erroneously extracted an absolute overnight minimum load of **1.1 MW (1,100 kW)**, which occurred at 03:45 AM on Sunday, 2025-03-23. SRP-3 Rev 3 §4 explicitly mandates that the absolute overnight minimum load shall **NOT** be used for solar DER, but rather the minimum load within the daytime window 10:00–16:00 local clock time.
2. **Invalid Interval Cadence (SRP-3 Rev 3 §4):** The prior memo evaluated data at an unauthorized sixty (60) minute cadence instead of the mandatory fifteen (15) minute interval cadence aligned to feeder AMI collection.
3. **Truncated Data Window (SRP-3 Rev 3 §4):** The prior memo used a partial-month window (06/24/2024–06/24/2025) rather than the most recent complete twelve (12) calendar months (07/01/2024–06/30/2025; 365 consecutive days, 35,040 total 15-minute intervals).
4. **Omission of Interval Accounting (SRP-3 Rev 3 §6(c)):** The prior memo omitted the count of evaluated intervals. Under the governing standard, exactly **9,125 fifteen-minute daytime intervals** (25 intervals per day) were evaluated, with zero (0) exclusions for outages, load transfers, or switching.
5. **Incomplete Screen Suite (SRP-3 Rev 3 §3, §6(b)):** The prior memo evaluated Screen D in isolation and omitted mandatory sequential evaluations of Screen A (penetration), Screen B (voltage/flicker), Screen C (short-circuit), and Screen E (substation reverse power).
6. **Inverted Result & Defective Disposition (SRP-3 Rev 3 §4, §6(d)):** Comparing 1.8 MW requested capacity against the true daytime minimum load of **2.4 MW (2,400 kW)** demonstrates a +600 kW forward load margin. Screen D **PASSES**. The prior finding of failure and the mandate requiring a System Impact Study Agreement and placing a hold on the PXA record were erroneous and are formally vacated.

---

### Supplemental Review Screen Determinations (SRP-3 Rev 3 §3)
All five ordered supplemental review screens were evaluated sequentially and conclusively **PASSED**:

| Screen | Technical Focus | Governing Rule & Threshold | Observed Feeder Value / Engineering Basis | Call |
| :--- | :--- | :--- | :--- | :---: |
| **Screen A** | Aggregate DER Penetration | Total nameplate DER $\le$ published available feeder capacity (DIS-01 §3, SRP-3 §3) using queue as of 07/14/2025 | ALN-214 available capacity is **4.9 MW** (HCM-2024-Q2, 12/2023 study). Existing DER = 0 kW; Queued DER = 0 kW; Requested = 1.8 MW. Feeder aggregate DER is **1.8 MW** (**36.73% penetration**, leaving 3.1 MW headroom). | **PASS** |
| **Screen B** | Voltage Regulation & Flicker | Voltage rise $\le 5.0\%$ (ANSI C84.1 Range A); rapid voltage change / flicker $P_{st} \le 0.8$ (IEEE 1547-2018) | Most recent planning study (12/2023, within 24 mo) confirms 12.47 kV primary conductor accommodates 4.9 MW. At 1.8 MW, calculated steady-state voltage rise is $<1.8\%$ and flicker is well within limits. | **PASS** |
| **Screen C** | Short-Circuit Contribution | Fault contribution must not cause protective devices to exceed 87.5% interrupting rating or impair DPS-07 margins | Inverter fault injection is solid-state limited to 1.1–1.2 pu (~100 A at 12.47 kV) extinguishing in 1–2 cycles. Feeder devices operate at $<65\%$ of interrupting rating. DPS-07 coordination margins intact. | **PASS** |
| **Screen D** | 100% Minimum Load for Solar | Requested DER capacity $\le$ daytime-window (10:00–16:00) minimum feeder load (SRP-3 §4) | Authoritative AMI Data Warehouse export (07/01/2024–06/30/2025; 9,125 daytime 15-min intervals; 0 exclusions) establishes daytime minimum load of **2.4 MW (2,400 kW)** on 2025-02-12 at 11:30 AM. **1.8 MW $\le$ 2.4 MW** (+600 kW load margin). | **PASS** |
| **Screen E** | Reverse Power Flow at Substation | Aggregate DER must not exceed certified transformer reverse-power capability or lack settings (SRP-3 §3) | Coincident daytime minimum feeder load (2.4 MW) exceeds maximum solar generation (1.8 MW) by $\ge 600\text{ kW}$. Net feeder power flow remains forward from Larkspur Ridge substation at all times; zero reverse flow across substation transformer. | **PASS** |

---

### Final Recommended Disposition & Implementation Next Steps
- **Screening Disposition (SRP-3 Rev 3 §6(d)):** **ADVANCE WITHOUT STUDY AGREEMENT**.
- **Administrative Actions on Record:**
  - Memorandum `IS-BRAM-2025-06-25 Rev v1` is marked **SUPERSEDED**, with a cross-reference linking to `IS-BRAM-2025-07-14`.
  - The failed-screen flag on Feeder ALN-214 is purged from the ICQ database.
  - The hold on the Bramwick Commons Solar application record is released; the requirement for a System Impact Study Agreement is cancelled.
- **Advancement to ISA Drafting:** The project file advances directly to Interconnection Agreements for drafting of the Standard Interconnection Service Agreement (ISA) incorporating:
  - **Category 3 Protective Requirements (DIS-01 Table 5-1 & DPS-07 Rev 2):** Utility-owned POI recloser with ANSI functions 50/51, 50N/51N, 27/59, 81U/81O, 25, 32, and 79; customer-owned lockable visible-break disconnect accessible to utility crews 24/7; dedicated protection relay; and anti-islanding trip coordination ($\le 2.0\text{ s}$).
  - **Telemetry and SCADA Mandates (TCS-02 & DIS-01 §6):** Mandatory utility-owned RTU (Model YOT-8963, YOT-8856, or YOT-7963) with 72-hour local buffering, customer dedicated 120 VAC branch backed by 4-hour UPS, DNP3 protocol over utility-managed transport with $\ge 99.5\%$ availability, analog polling $\le 4\text{ s}$, and enforcement of the non-waivable SOC PTO gating rule (live telemetry confirmed prior to Permission to Operate).
  - **Tariff & Queue Governance:** APUC Tariff Section 12 precedence; strict adherence to post-execution material change rules (DIS-01 §7 / Tariff §12.6 requiring withdrawal and reapplication for capacity/POI changes); and equipment allocation under Operating Guideline OG-17.