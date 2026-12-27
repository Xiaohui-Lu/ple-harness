### Engineering Review and Deliverables Summary

**To:** Imogen Strathe, Project Manager, Halbray Community Solar LP  
**From:** S. Rennick, P.E., Commissioning Coordinator, DER Program Office, Alleniom Utilities  
**Subject:** Technical Determination on Pre-PTO Backfeed Energization Request — Halbray Field Solar Site 3 (PXA-2024-0002, Feeder ALN-159)  
**Baseline Date of Review:** July 14, 2025  
**Deliverables Completed:**
1. **Formal Reply Letter:** Saved as `/filesystem/Halbray_Backfeed_Reply.docx`
2. **OpenProject Work Package:** Opened Work Package #47 under project *DER Program Backlog Review* (Project ID: 3)

---

### Key Technical Findings and Energization Determination

#### 1. Plain Determination on the Requested Energization Date (July 29, 2025)
Alleniom Utilities **cannot confirm unconditional energization for July 29, 2025** at this time based on the project records as they stand on July 14, 2025. 

However, pre-PTO backfeed energization **can proceed on July 29, 2025, conditional upon** the timely resolution and documentation of two specific items currently standing in the way on the record prior to that date. If either item remains open by 12:00 PM on Monday, July 28, 2025, switching will not be scheduled and energization on July 29, 2025 will not take place.

#### 2. Deficiencies Standing in the Way of Energization

* **Item 1: Outstanding Municipal AHJ Final Electrical Approval (Administrative / Legal Bar)**
  * **What it rests on:** Kelloway Township Electrical Permit EP-25-0418 condition (*"No permitted work shall be energized before final approval"*); NFPA 70 (National Electrical Code / NEC 2023) §90.4 and §110.2; Kelloway Township Ordinance 2024-03; and executed Interconnection Service Agreement (ISA-Halbray-Field-Site-3) Pre-PTO Backfeed Term.
  * **Record status as of 07/14/2025:** Construction completion was logged on 07/03/2025. The final electrical inspection is booked for 07/24/2025 with Graham Telford, Electrical Inspector for Kelloway Township. Because 07/14/2025 precedes the inspection date, no written certificate of approval or signed permit card is on file.
  * **Corrective action required before 07/29/2025:** Tamsworth Electrical Constructors Inc. must host the scheduled final inspection on July 24, 2025, verify that all permitted scope satisfies NEC 2023, obtain Inspector Graham Telford's signed final electrical approval, and submit a certified copy to the Alleniom DER Program Office (Commissioning) no later than **12:00 PM on Monday, July 28, 2025**.
  * **Responsible parties:** Tamsworth Electrical Constructors Inc. (Alleron Lic. #EC-11847) and Halbray Community Solar LP.

* **Item 2: Prohibited Enamel-Coated Strut in Outdoor/Wet Location (Physical Code Violation & Safety Defect)**
  * **What it rests on:** NFPA 70 (NEC 2023) Section 300.6(A)(1), *"Ferrous Metal Equipment — Protected Solely by Enamel"*, which explicitly mandates that ferrous metal raceways, boxes, cabinets, supports, and support hardware protected solely by enamel *shall be permitted only for indoor locations*; Kelloway Township Ordinance 2024-03; and Drawing E-202 Rev B (Auxiliary Power and Controls Schedule, Mounting sheet).
  * **Record defect & physical hazards:** Drawing E-202 Rev B specifies that auxiliary panelboard AUX-1 and tracker block controllers TC-1 through TC-8 are mounted on *"1-5/8 in. steel strut, green enamel finish"* at the outdoor array perimeter. Organic enamel paint deteriorates rapidly in outdoor wet environments, leading to aggressive corrosion of the ferrous channel and hardware. This defect risks mechanical structural collapse of 800 V equipment, impairs equipment grounding and bonding continuity (violating NEC 250.4(A)(5)), and would cause Inspector Graham Telford to fail the electrical installation during the scheduled 07/24/2025 inspection.
  * **Corrective action required before 07/29/2025:** Prior to the July 24, 2025 township inspection, Tamsworth Electrical Constructors Inc. must physically remove all green enamel steel strut supporting AUX-1 and TC-1 through TC-8 and replace it with approved outdoor corrosion-resistant strut—specifically hot-dip galvanized steel (per ASTM A123/A153) or stainless steel (Type 304/316) with matching corrosion-resistant hardware. Tamsworth must issue revised as-built documentation (Drawing E-202 Rev C) and provide date-stamped photographic field verification to Alleniom Utilities.
  * **Responsible parties:** Tamsworth Electrical Constructors Inc. and Halbray Community Solar LP.

---

### Scope Boundaries & Items Under Separate Review

The letter explicitly acknowledges the status of utility prerequisites and separately reviewed workstreams, confirming that none of them stand in the way of backfeed energization:
1. **Utility RTU & Point-to-Point Testing:** SCADA/EMS Engineering (Marcus Deele) completed the end-to-end point-to-point test and accepted the utility-owned RTU on 07/02/2025 per TCS-02 §3.6 (*Accepted and non-blocking*).
2. **POI Recloser Hardware & Site Acceptance:** Distribution Protection Engineering (N. Achterberg, P.E.) accepted all seven mandatory site acceptance testing activities in writing on 07/07/2025 per DPS-07 §6.2 and §6.3 (*Accepted and non-blocking*).
3. **Recloser Settings & Protection Coordination Study:** Distribution Protection Engineering (N. Achterberg, P.E.) formally issued the settings sheet and written protection coordination study on 06/16/2025 per DPS-07 §5.1 and §5.5, which is maintained outside these records (*Completed and non-blocking*).
4. **Primary Revenue Metering:** Primary 13.2 kV revenue meter RM-0002 was set at the POI by Alleniom Metering on 07/08/2025 per ISA terms and DIS-01 Table 5-1 (*Completed and non-blocking*).
5. **Backfeed Switching Operations:** Backfeed switching is assigned to Alleniom Distribution Operations under its own switching order, pursuant to the executed ISA pre-PTO backfeed term and CX-HB-03. Switching will be scheduled once the AHJ permit approval and strut replacement are verified (*Coordinated and non-blocking*).
6. **Interconnection Queue Position:** Queue position PXA-2024-0002 (queue date 01/03/2024, status "ISA executed") is tracked under weekly queue reports by Meera Vellanki (Manager, Interconnection Studies) (*Active, in good standing, and non-blocking*).
7. **System Impact Study & Conditions:** Completed and maintained outside these records by Interconnection Studies (*Satisfied and non-blocking*).
8. **Certified Equipment List (CEL) Listing:** The site's inverters (eight Nordreem Grid NG-XT-225 and four NG-XT-125) were verified listed on the active governing CEL edition, CEL-2025-Q2 (effective 04/30/2025, superseding CEL-2024-Q4), certified under UL 1741-SB (*Verified and non-blocking*).
9. **PTO-Stage Deferrals:** In accordance with Commissioning Checklist CX-HB-03 Rev 0, ENG-PRC-014 §4.1/§4.3, and TCS-02 §5, witness test determination / waiver disposition and SOC Shift Supervisor live telemetry confirmation are explicitly deferred to the formal Permission to Operate (PTO) request stage. Because all generating inverters must remain disabled and non-parallel during pre-PTO backfeed, these items do not block pre-PTO backfeed.

---

### Row-by-Row Electrical Construction Audit

The facility construction records (Drawings E-201, E-301, E-202, E-203 Rev B) were evaluated against NEC 2023, DIS-01 Rev 4, DPS-07 Rev 2, TCS-02 Rev 1, and the executed ISA:
* **Switchboard CSB-1:** 800 V, 3-phase, NEMA 3R, 2,500 A copper bus, 2,000 A main breaker, four 600 A feeder breakers, 30 A auxiliary breaker, all rated 65 kA SCCR. Exceeds calculated secondary available fault duty of 31.4 kA by 107% (NEC 110.9). For backfeed, 2,000 A main breaker provides 110.8% of transformer T-1 full-load secondary current (1,804 A), complying with NEC 450.3. *(Advisory for commercial PTO: confirm 2,000 A breaker is 100% continuous rated per NEC 705.28 / 690.8(B) for 1,659.8 A continuous export, or that individual 600 A feeder breakers provide continuous overcurrent protection).*
* **Transformer T-1 & Primary Switch PSW-1:** 2,500 kVA, 13.2 kV grounded wye to 800Y/462 V, 5.75% Z liquid-filled pad-mounted transformer close-coupled to CSB-1. Primary switch PSW-1 is a 15 kV, 600 A load-break switch with 150E fuses (137.2% of 109 A primary full-load current), complying with NEC Table 450.3(A) and DPS-07 §4.2(5).
* **Collection Feeders C-1 through C-4:** Two parallel sets of 3 x 1/C 350 kcmil Cu RHW-2 with 1 AWG Cu EGC in 2 x 4 in. HDPE conduits per feeder (900 mm burial cover). Conductor ampacity (620 A paralleled) protects full skid load (415 A) with 600 A breakers. Voltage drops (0.89% to 1.49%) are well under 3%. Compliant with NEC 240.4, 250.122(F), 300.5, and 310.10(G).
* **Inverter Skids SK-1 through SK-4 & Combiners ACP-1 through ACP-4:** Four 575 kW skids (two NG-XT-225 and one NG-XT-125 each). ACP panels rated 800 V, 600 A bus, 65 kA SCCR with dedicated branch breakers (225 A and 125 A). Branch conductors: 4/0 AWG Cu and 1 AWG Cu in rigid steel conduit on skid frame with 4 AWG Cu green EGCs. Each skid is equipped with a 600 A, 1,000 V ac fused disconnect (AD-1 to AD-4) with padlockable handle and PV system disconnect labels. *(Advisory for PTO: verify that single-conductor USE-2 specified in rigid steel conduit carries dual rating RHW-2/USE-2 for aboveground raceway compliance under NEC 338.12(B)(2) and 690.31(C)).*
* **Foundation Pads & Stub-Ups:** 300 mm concrete pads anchored to frames, 4 in. HDPE duct sweeps, and 2 in. PVC-coated rigid steel conduit stub-ups extending 600 mm below grade. Compliant with NEC 110.13(A), 300.5(D), and 344.10.
* **Grounding & Bonding:** 800Y/462 V neutral bonded at CSB-1 main bonding jumper; 4/0 AWG Cu GEC connected to 2 AWG bare Cu ground ring encircling transformer and skid pads. Measured site ground resistance is **3.1 ohms**, well below the 25-ohm threshold of NEC 250.53(A)(2).
* **Safety & Arc-Flash Labels:** Arc-flash warning labels applied on 07/02/2025 across CSB-1, AUX-1, ACP-1..4, and AD-1..4 documenting 800 V nominal voltage, 31.4 kA fault current, clearing times, and calculation dates per NEC 110.16, 110.21, and 705.10.
* **Auxiliary Power & Tracker Controls:** Panelboard AUX-1 (800 V, 100 A main lugs, NEMA 3R, fed by 30 A breaker via 3 x 10 AWG Cu RHW-2) supplying eight 15 A breakers to TC-1..8. Electrically compliant; mounting strut is non-compliant under NEC 300.6(A)(1). Tracker slew drives (48 V dc, 0.25 kW, 5.2 A) fed by 3 x 12 AWG Cu Type TC cable along piles *(advisory: verify Type TC-ER listing and support per NEC 336.10/336.12)*.

---

### Mandatory Operational Protocol During Pre-PTO Backfeed

1. **Inverter Lockout / Disabled State:** All 12 inverters must remain locked out/tagged out (LOTO) and completely disabled from generating power throughout the backfeed period.
2. **Absolute Prohibition of Parallel Operation:** Power shall flow strictly unidirectionally from feeder ALN-159 into customer facilities for contractor testing. Under no circumstances may generation parallel with the utility distribution grid prior to formal written Permission to Operate (PTO) under Tariff §12.6 and DIS-01 §5.
3. **Exclusive Utility Switching:** All switching operations at the POI recloser and primary switch PSW-1 must be performed solely by Alleniom Distribution Operations personnel under an approved switching order. Customer personnel are prohibited from operating utility devices.

---

### Summary of OpenProject Work Package

* **Project:** DER Program Backlog Review (Project ID: 3, `der-backlog-review`)
* **Work Package ID:** #47
* **Subject:** `Settle pre-PTO backfeed prerequisites for Halbray Field Solar Site 3`
* **Assignee:** S. Rennick (User ID: 31, Commissioning Coordinator)
* **Type:** Task (Type ID: 1)
* **Priority:** High (Priority ID: 9)
* **Status:** New
* **Start Date:** 2025-07-14
* **Due Date:** 2025-07-29
* **Description Summary:** Itemizes the four prerequisites Halbray must settle before backfeed: (1) Host and obtain Kelloway Township final electrical inspection approval under permit EP-25-0418 by Inspector Graham Telford on 07/24/2025; (2) Physically replace non-compliant green enamel strut on AUX-1 and TC-1..8 with hot-dip galvanized or stainless steel strut per NEC 2023 §300.6(A)(1) before 07/24/2025 and submit Dwg E-202 Rev C and photos; (3) Maintain strict generator lockout with zero grid export and utility switching exclusivity; and (4) Submit all records to Commissioning by 12:00 PM on 07/28/2025 to enable switching on 07/29/2025.

---

### Deliverable File Locations
* **Word Reply Letter:** `/filesystem/Halbray_Backfeed_Reply.docx` (53,400 bytes, formatted with professional utility letterhead, executive callouts, and structured engineering tables).