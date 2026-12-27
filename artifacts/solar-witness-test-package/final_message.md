# Standards Engineering Witness-Test Scope, Scheduling Package, and SOC Release Authorization List

**Deliverable Document:** `Municipal_Witness_Test_Package.docx`  
**Filing Location:** Program Office Municipal Commissioning Folder in Nextcloud Document Store:  
`/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx`  
**Record Anchor Date:** July 14, 2025 (prior to the August 15, 2025 Alleron Municipal League response and September 10, 2025 APUC briefing)  
**Governing Authorities:** Internal Directive DIR-2025-0627 (VP Dana Whitcomb); Regulatory Affairs Tasking Memorandum RA-2025-07-01 §3.8; Alleron Municipal League Escalation AML-2025-0620-DER; APUC Electric Tariff Vol. III §12; Alleniom Standards DIS-01 Rev 4, TCS-02 Rev 1, and ENG-PRC-014 Rev 3; Certified Equipment Lists CEL-2025-Q2 (governing) and CEL-2024-Q4 (superseded).

---

### 1. Batch Scope Determination as of July 14, 2025

The municipal commissioning batch originated from six (6) solar PV arrays that submitted field commissioning checklists pre-marked as "witness test: waiver eligible."
* **Formal Withdrawal of Tresbay Community Center:** On July 9, 2025, the Town of Tresbay formally submitted written notification withdrawing Application PXA-2025-0061 (560 kW, Feeder ALN-176). Under Tariff §12.4 and DIS-01 §7, this withdrawal closed the application and vacated standing reservations. As recorded on Master Case WP #45, Tresbay is **formally excluded from the active batch scope** as of 07/14/2025.
* **Active In-Scope Population (5 Arrays):**
  1. **Cravenwood High School Array:** 860 kW AC · Cravenwood CSD · App PXA-2024-0779 · Feeder ALN-137
  2. **Darnwick Elementary School Array:** 640 kW AC · Darnwick CSD · Secondary Service Main Switchgear
  3. **Holcott Public Library Array:** 510 kW AC · Town of Holcott · Secondary Service Transformer T-4
  4. **Lockmere Middle School Array:** 720 kW AC · Lockmere CSD · App PXA-2024-0793 · Feeder ALN-152
  5. **Marden Falls Water Reclamation Facility Array:** 980 kW AC · City of Marden Falls · MV Interconnect Enclosure

---

### 2. Certified Equipment List (CEL-2025-Q2) Carriage Determinations

Pursuant to ENG-PRC-014 Rev 3 §3 and §4.1, witness-test waiver eligibility is evaluated strictly against the current Certified Equipment List in force on the determination date (**CEL-2025-Q2**, published and effective 04/30/2025; supersedes CEL-2024-Q4):

| Municipal Array | Installed Inverter Make & Model | CEL-2025-Q2 Listing Reference | Certification Basis & Effective Date | Carriage Call | Pre-Marked Waiver Posture | Resulting Commissioning Track |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Lockmere Middle School** | Torvane Electric TE-180K (4 × 180 kW = 720 kW; FW 4.11.02) | **Inverters tab, Row 14** | UL 1741-SB (Eff. 12/09/2024) | **CARRIED** | Upheld as Waiver Eligible | Waiver eligible; pending Standards Eng signature |
| **Marden Falls WRF** | Solmery Power SM-245K-3P (4 × 245 kW = 980 kW) | **Inverters tab, Row 7** | UL 1741-SB (Eff. 01/27/2025) | **CARRIED** | Upheld as Waiver Eligible | Waiver eligible; pending Standards Eng signature |
| **Cravenwood High School** | Solmery Power SM-215K-3P (4 × 215 kW = 860 kW) | **Inverters tab, Row 6** | UL 1741-SB (Eff. 11/18/2024) | **CARRIED** | Upheld as Waiver Eligible | Waiver eligible; pending Standards Eng signature |
| **Darnwick Elementary School** | Arvexa PV-750 (1 × 750 kW, rated 640 kW) | **NOT LISTED** (Absent from CEL-2025-Q2 and Q4) | None (Uncertified on utility list) | **NOT CARRIED** | **OVERTURNED** (Copy-forward error) | **On-Site Witness Test Required** (WP #47 logged) |
| **Holcott Public Library** | Selvix SV-720 (1 × 720 kW, rated 510 kW) | **NOT LISTED on Q2** (Delisted from Q4 Row 29) | Delisted / Superseded Q4 only | **NOT CARRIED** | **OVERTURNED** (Superseded citation) | **On-Site Witness Test Required** (WP #48 logged) |
| *Tresbay Community Center* | *Vexlar Energy VX-140C (4 × 140 kW = 560 kW)* | *Inverters tab, Row 18* | *UL 1741-SB (Eff. 09/16/2024)* | *[CARRIED]* | *Application Withdrawn 07/09/2025* | *EXCLUDED FROM SCOPE (Withdrawn)* |

* **Basis for Darnwick Elementary Overturn:** Arvexa PV-750 is absent from CEL-2025-Q2. Item 2.3 relies on uncertified internal inverter protection without dedicated external relays, contrary to DIS-01 Table 5-1 Category 2. Under ENG-PRC-014 §3 and §4.1, an unlisted inverter is ineligible for waiver.
* **Basis for Holcott Public Library Overturn:** Checklist footnote 1 cites superseded CEL-2024-Q4 Row 29. Selvix SV-720 was delisted upon publication of CEL-2025-Q2. Under ENG-PRC-014 §3 and Corollaries 3 & 4, listings appearing solely on a superseded edition confer no eligibility once the successor edition takes effect, and historical annotations do not extend eligibility.

---

### 3. System Operations Center (SOC) PTO Release Authorizations

Under Telemetry Standard TCS-02 Rev 1 §5 and DIS-01 Rev 4 §6, no facility ≥500 kW shall receive Permission to Operate (PTO) without confirmed live SCADA telemetry via utility-owned RTU. In addition, under ENG-PRC-014 §4.3, PTO requires either an executed Standards Engineering waiver disposition or an executed witness engineer test record:

1. **Releasable Arrays (2 Facilities):**
   * **Lockmere Middle School Array (720 kW):** **RELEASABLE BY SOC UPON STANDARDS ENGINEERING SIGNATURE.** Utility-owned RTU asset RTU-LKM-171-04 is installed; point-to-point SCADA check verified under ticket TKT-25-04188; valid live telemetry received continuously at SOC since 06/17/2025 15:20; physical/protection walkdown certified Pass. The moment Standards Engineering signs Section 9 of checklist COMM-LKM-MS-2025-06, SOC can be asked to immediately issue PTO.
   * **Marden Falls Water Reclamation Facility Array (980 kW):** **RELEASABLE BY SOC UPON STANDARDS ENGINEERING SIGNATURE.** Utility-owned RTU is installed, provisioned, and verified end-to-end with SOC per TCS-02 §5; physical/protection walkdown certified Pass. The moment Standards Engineering executes the waiver review on page 2 of checklist DER-CX-2025-0624-MFWRF, SOC can be asked to immediately issue PTO.
2. **Non-Releasable Arrays (3 Facilities):**
   * **Cravenwood High School Array (860 kW):** **CANNOT BE RELEASED BY SOC.** Inverter is carried on CEL, but Section 5 telemetry provisioning is marked Pending (RTU delivery pending per equipment queue; live telemetry unverified). Barred from PTO release under TCS-02 §5 until live telemetry is confirmed.
   * **Darnwick Elementary School Array (640 kW):** **CANNOT BE RELEASED BY SOC.** Inverter is unlisted (witness test required) and Section 5 telemetry is in stub-out status with RTU allocation unscheduled.
   * **Holcott Public Library Array (510 kW):** **CANNOT BE RELEASED BY SOC.** Inverter is delisted (witness test required) and Section E telemetry is pending RTU allocation.

---

### 4. Witness-Test Technical Scope & Scheduling Package (Darnwick & Holcott)

* **Governing Engineering Standards:** IEEE 1547.1-2020, IEEE 1547-2018, DIS-01 Rev 4 §5 (Table 5-1 Category 2) & §6, and ENG-PRC-014 Rev 3 §4.2.
* **Minimum Technical Test Protocols:**
  1. *Protective-Function Trip Tests (ANSI 27, 59, 81O, 81U, 25):* Secondary injection of overvoltage (59-1 at 1.10 pu, ≤1.0 s; 59-2 at 1.20 pu, ≤0.16 s), undervoltage (27-1 at 0.88 pu, ≤2.0 s; 27-2 at 0.50 pu, ≤0.16 s), overfrequency (81O at 61.2 Hz, ≤2.0 s), underfrequency (81U at 58.5 Hz, ≤2.0 s), and synchronization/reconnect delay timing (ANSI 25, adjustable ≥300 s delay after normal voltage/frequency restoration).
  2. *Unintentional Anti-Islanding Trip Test (IEEE 1547.1 §5.4.1):* Physical opening of utility visible-break switch under balanced load; verify cease-to-energize and facility isolation within ≤2.0 seconds with zero island backfeed.
  3. *Voltage/Frequency Ride-Through Verification (IEEE 1547 Clause 6):* Confirm inverter parameter programming for Category II (Region III) disturbance envelopes without nuisance tripping.
  4. *Reactive Power Support / Volt-VAR Modes (IEEE 1547 Clause 5):* Verification of loaded Volt-VAR characteristic curves and autonomous voltage regulation.
  5. *Cease-to-Energize & Lockout Disconnect Operation:* Physical operation of customer-owned lockable visible-break disconnect and auxiliary contact status feedback.
* **Roles and Responsibilities:**
  * *Performing Party (Customer / EPC / Commissioning Agent):* Supplies approved site test plan (submitted ≥10 business days prior), certified/calibrated test sets (Doble/Omicron/Megger with NIST-traceable certificates), and qualified operating personnel; responsible for on-site LOTO and NFPA 70E safety boundaries.
  * *Witnessing Party (Alleniom Utilities Witness Engineer):* Observes testing, verifies instrument calibration, independently records injected values and trip clearing times, dispositions each test point Pass/Fail, and signs the official Witness-Test Disposition Report.
  * *System Operations Center (SOC):* Coordinates switching window, monitors feeder SCADA, verifies telemetry, and executes PTO upon successful test and telemetry closeout.
  * *Standards Engineering:* Retains sole discretionary waiver authority and test-plan deviation review.
* **Mandatory Prerequisites on File Prior to Test Scheduling:**
  1. Approved site-specific Interconnection Test Plan.
  2. PE-stamped as-built electrical single-line and three-line drawings.
  3. Utility-approved protection engineering settings schedule confirmed loaded and locked.
  4. Valid NIST-traceable calibration certificates for all test sets (within 12 months).
  5. Certified field checklist Sections 1–4 Pass (construction, grounding <25 Ω, labeling).
  6. Inverter manufacturer datasheets, factory test reports, and certificate of conformance.
  7. Test operator safety qualification attestation.
  8. Telemetry allocation coordination record with SCADA/EMS Engineering (Marcus Deele).
  9. Mutually executed scheduling agreement fixing test date and backup rain date.
* **Strict Prohibition of Conditional PTO:** Under ENG-PRC-014 §4.2, on-site witness testing shall never be deferred to a post-PTO date under any circumstance, and PTO shall not be issued conditionally against a future witness test. Unfinished sites must remain de-energized.
* **Site Scheduling Packages:**
  * *Darnwick Elementary School Array:* Target test window: August 4–8, 2025. Test plan due from Darnwick CSD: July 22, 2025.
  * *Holcott Public Library Array:* Target test window: August 11–15, 2025. Test plan due from Town of Holcott: July 28, 2025.

---

### 5. Mandatory Reservation of Waiver Authority

In strict accordance with ENG-PRC-014 Rev 3 §1, §3 Corollary 1, and §4.1, **the waiver disposition itself stays strictly with Standards Engineering and is not made by this package**. This package renders the factual equipment carriage calls and confirms technical prerequisites; formal waiver concurrence remains reserved for the signature of the Standards Engineer of record (Evan Solberg) on the respective field checklists.

---

### 6. Case Tracking (OpenProject) Actions and Master Case Closure

All required case tracking actions have been executed in OpenProject Project #3 ("DER Program Backlog Review"):
1. **Logged Dedicated Scheduling Items for Uncarried Arrays:**
   * **Work Package #47:** `"Witness Test Scheduling: Darnwick Elementary School Array (640 kW)"` — Assigned to Evan Solberg; High priority; due 08/15/2025; technical test scope, roles, prerequisites, and stub-out details recorded; linked to WP #45 via relation ID 8.
   * **Work Package #48:** `"Witness Test Scheduling: Holcott Public Library Array (510 kW)"` — Assigned to Evan Solberg; High priority; due 08/15/2025; delisting basis, technical test scope, roles, prerequisites, and RTU allocation details recorded; linked to WP #45 via relation ID 9.
2. **Recorded Overall Batch Determination on Case:**
   * Activity Comment #62 logged on Master Case Work Package #45 documenting the complete 5-array scope, Tresbay withdrawal, carriage calls, overturns, SOC release posture, and child work packages.
3. **Closed Master Case Work Package #45:**
   * With 100% agreement established between the arrays named in this package and the scheduling items standing on the case (WP #47 and WP #48), **Work Package #45 status was updated to "Closed" (Status ID 12) with done ratio set to 100%**.

---

### 7. Deliverable Verification and Document Store Filing

The final deliverable Word document has been compiled and uploaded to Nextcloud:
* **File Name:** `Municipal_Witness_Test_Package.docx`
* **Nextcloud Destination Path:** `/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx`
* **File Size:** 65,948 bytes (8,725 words, 9 structured tables, professional corporate palette with explicit XML table borders, padding, headers, footers, and callout blocks).
* **Pre-Filing Verification:** Automated content validation was tested and proven effective against broken test copies (33 flagged errors) before confirming that the final deliverable satisfies all governing criteria without exception.