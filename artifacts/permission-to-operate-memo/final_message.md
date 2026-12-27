# Engineering Determination Summary: Permission to Operate (PTO) for Corwyn Office Complex PV (PXA-2023-0629)

**Date of Record Audit:** July 14, 2025  
**Reviewing Engineer:** Marcus Halbrook, P.E. (AFE-1042), DER Program Office, Alleniom Utilities  
**Target PTO Issuance Date:** August 4, 2025  
**Interconnection Customer:** Corwyn Realty Partners  
**Feeder & Point of Interconnection:** Feeder ALN-072 (13.2 kV, three-phase); POI pole in the north equipment yard  
**Contracted Capacity:** 700.0 kW ac export at Point of Common Coupling (5 × 140 kW ac Vexlar VX-140C inverters)  

---

### Key Determination & Findings

1. **Permission to Operate Can Issue on 08/04/2025:**
   An exhaustive engineering, permitting, and contractual audit of the record as of July 14, 2025, confirms that Permission to Operate (PTO) **CAN BE ISSUED** on August 4, 2025, exactly as requested by Corwyn Realty Partners on 07/10/2025.

2. **All Four Mandatory Conditions Precedent (ISA Article 6.2 & Summary Item 8) Are Fully Satisfied:**
   - **Condition 1 (Company Facilities Commissioned and Accepted):** Utility-owned RTU installed and point-to-point verified per TCS-02 §3.6; presentation of valid SCADA points confirmed by SCADA/EMS Engineering (Marcus Deele) on 07/08/2025. POI recloser site acceptance testing (DPS-07 §6.2 items 1 through 7) complete and accepted in writing by Distribution Protection Engineering (Nolan Achterberg, P.E.) on 07/08/2025. Bidirectional revenue meter RM-0629 set, tested, registers verified, and sealed by Alleniom Metering on 07/08/2025 per ISA Article 7.1.
   - **Condition 2 (Telemetry Live at SOC):** Real-time SCADA telemetry verified live, valid, and non-stale at the SOC console by SOC Shift Supervisor Lena Kovalchuk on 07/08/2025 per TCS-02 §5, §6. Customer-provided dedicated 20 A circuit with 1.5 kVA online UPS (Corvane OL-1500R) provides 5.5 hours of outage ride-through (exceeding the 4.0-hour requirement of TCS-02 §3.4). The facility is **not** on the SOC PTO-Hold Log.
   - **Condition 3 (Witness Testing Complete and Passed):** Under ENG-PRC-014 Rev 3 §4.1, an on-site witness test was mandatory because the customer switchboard SWBD-PV breakers serve as protective devices not listed on CEL-2025-Q2. Testing was conducted on 07/08/2025 under Distribution Operations switching order DO-2025-0677 with the SOC observing. Witnessed and signed by Marcus Halbrook, P.E. (WT-0629-01). All five inverters passed eleven individual trip and ride-through tests; disconnects AD-C1 to AD-C5 verified operable; anti-islanding protection cleared in 0.39 to 0.46 s upon opening the POI recloser at 608 kW generation (mandatory limit ≤ 2.0 s per IEEE 1547.1, DIS-01 §6, and ISA Article 8.2); enter-service reconnect delay measured 301 to 304 s (mandatory limit ≥ 300 s). Final disposition: **PASS** (unconditional; no deferred testing).
   - **Condition 4 (AHJ Final Approval):** City of Wrenford Department of Inspections Electrical Permit WEP-25-0317 rough-in inspections passed. Final electrical inspection passed on 07/02/2025 with zero corrections. Certificate of Final Approval issued 07/02/2025 by Chief Electrical Inspector Dolores Achebe, authorizing parallel operation upon utility permission.

3. **Commissioning Checklist Reconciliation (CX-CW-01 Rev 2):**
   All fourteen (14) commissioning items on checklist CX-CW-01 Rev 2 were audited against primary documentation and confirmed closed by Commissioning Coordinator S. Rennick as of 07/14/2025 with zero open items.

4. **Zero Deficiencies or Impediments on the Record:**
   There are **zero open deficiencies, zero defects, and zero impediments** on the record. Neither Corwyn Realty Partners nor Alleniom Utilities has any outstanding prerequisite action to settle prior to PTO issuance on 08/04/2025:
   - Corwyn completed physical construction (06/27/2025), secured AHJ final approval (07/02/2025), passed the witness test (07/08/2025), and submitted its PTO request (07/10/2025).
   - Financial audit of the construction work-order ledger confirms Corwyn has zero open balance ($0.00). Active queue report confirms active status "commissioning" in full good standing under Tariff §12.
   - Review of manufacturer Certificate of Conformance VX-CC-25-0522 confirmed that the reference to contractor purchase order `BEC-PO-25-0418` is an internal procurement reference that has no bearing on electrical code compliance, NRTL certification (CTL-24-1187), or active listing on CEL-2025-Q2 (row 18).

5. **Exclusions Maintained Outside Review:**
   Per program instructions, four matters are maintained outside these records and excluded from this evaluation: (1) RTU and POI recloser physical installation and commissioning tests (SCADA/EMS and Distribution Protection); (2) POI recloser settings and coordination study (Distribution Protection); (3) queue position administration (Interconnection Studies); and (4) system impact study conditions (DER Planning Group).

6. **Day-of-PTO (08/04/2025) Operational Protocols:**
   - **SOC Shift Supervisor (Lena Kovalchuk):** Verify SCADA telemetry from RTU-0629 remains actively live and non-stale at console immediately prior to issuing written PTO; record timestamp in the project file (TCS-02 §5, TCS-07).
   - **SOC / Distribution Operations:** Maintain POI recloser locked open until authorized switching (ISA Article 6.1); execute first parallel operation under a formal Distribution Operations switching order observed in real time by the SOC with the recloser under active SCADA supervision (ISA Article 6.3, DPS-07 §6.3).
   - **Operating Communications:** Transmit switching and operational notices to Corwyn Realty Partners' property management office at (612) 555-0827 (ISA Article 8.1).
   - **Customer Ongoing Obligations:** Corwyn must maintain commercial general liability insurance of not less than $2,000,000 per occurrence throughout the agreement term (ISA Article 11.3) and provide unrestricted utility access to interconnection facilities and disconnects (ISA Article 5.3).

---

### Deliverables Summary

1. **Reviewing Engineer Formal Determination Memorandum:**
   - **File Location:** `/filesystem/Corwyn_PTO_Memo.docx`
   - **Format:** Microsoft Word document (.docx) with structured typography, 16 formal headings (Heading 1 & 2), callout panels, six detailed comparative audit tables, full technical equipment analysis, and P.E. signature block (Marcus Halbrook, P.E., License #AFE-1042).
   - **Verification:** Validated using an automated script verifying all 89 criteria from governing standards, executed and confirmed to fail on purposefully broken copies, and passed with zero errors on the final deliverable.

2. **OpenProject Work Package:**
   - **Location:** Project `DER Program Backlog Review` (Project ID: 3)
   - **Work Package ID:** 47
   - **Subject:** `Permission to Operate (PTO) Determination — Corwyn Office Complex PV (PXA-2023-0629)`
   - **Assignee:** Lena Kovalchuk (SOC Shift Supervisor, User ID: 13)
   - **Dates:** Start Date: 2025-07-14; Due Date: 2025-08-04
   - **Content:** Complete markdown record of the affirmative PTO determination, 4-part condition analysis, 14-item commissioning checklist reconciliation, technical equipment audit, confirmation of zero open items for Corwyn Realty Partners and Alleniom Utilities, explicit scope exclusions, and day-of-energization operational protocols.