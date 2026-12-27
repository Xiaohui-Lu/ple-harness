### Project Deliverable Summary

The complete electrical device takeoff, location distribution matrix, priced bill of materials, requirements register, and basis of estimate for **Data Hall 1 (Meridian Data Center Phase 1, Project No. MDC-2026-014)** have been assembled, verified against all governing contract documents, and packaged into:

**Deliverable Archive:** `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`

---

### Archive Contents & Summary of Key Results

The deliverable `.zip` archive contains exactly the five required files:

1. **`takeoff.csv`** (17 device types, matching legend E-001):
   - **Schema:** `type_mark, description, quantity`
   - **Summary of Device Quantities:**
     - `R1` (Duplex Receptacle, 20 A, 125 V): **52** (drawn across parent and enlarged plans, less 3 deleted by Addendum 02 Item 02-1 in grid bay A1).
     - `R2` (Quadraplex Receptacle, 20 A, 125 V): **8** (2 added by Addendum 02 Item 02-1 in grid bay A1, 3 on E-232, 3 on E-233).
     - `R3` (GFCI Duplex Receptacle, 20 A): **8** (3 on E-231, 3 on E-232, 2 on E-233).
     - `R4` (Isolated Ground Duplex Receptacle, 20 A, 125 V): **6** (4 on E-202, 2 on E-233).
     - `R5` (Weather-Resistant Duplex Receptacle w/ While-In-Use Cover): **8** (4 drawn in E-201 Entry Vestibule; 4 required by Keynote <2> for perimeter cooling units CRAH-01 to CRAH-04).
     - `R6` (Emergency Branch Duplex Receptacle, 20 A, 125 V): **4** (1 each on E-201, E-203, E-231, E-233).
     - `R7` (Floor Box, Two-Gang, In Access Floor): **6** (Keynote <3> at each of the 6 PDUs: PDU-01 to PDU-03 on E-202, PDU-04 to PDU-06 on E-204).
     - `R8` (Single Receptacle, 50 A, 250 V): **0** (scheduled legend entry with zero instances in set).
     - `J1` (Concealed Junction Box, 100 mm Square): **38** (11 on E-201, 7 on E-202, 7 on E-203, 8 on E-204, 4 on E-231, 1 on E-232).
     - `P1` (Surface Pull Box, 300 x 300 x 150 mm): **6** (1 each on E-201, E-202, E-203, E-231, E-232, E-233).
     - `F1` (Visible Notification Appliance, Wall-Mounted): **12** (8 required by Keynote <1> at column bays on north/south walls; 4 required by Keynote <4> at egress doors D-01, D-02, D-04, D-05).
     - `F2` (Audible-Visible Notification Appliance, Wall-Mounted): **4** (1 on E-211, 2 on E-231, 1 on E-233).
     - `F3` (Manual Fire Alarm Station, Wall-Mounted): **3** (2 on E-211, 1 on E-233).
     - `F4` (Ceiling Photoelectric Smoke Detector): **6** (on ceiling grid on E-211).
     - `F5` (Access Floor Photoelectric Smoke Detector): **37** (32 on access floor grid on E-211, 2 on E-232, 3 on E-233).
     - `F6` (Projected Beam Smoke Detector): **0** (scheduled legend entry with zero instances in set).
     - `D1` (Duct Smoke Detector, Div 23 Furnished / Div 26 Install): **27** (25 on E-211, 1 on E-231, 1 on E-232).
     - **Total Scheduled Devices in Work:** **225**

2. **`locations.csv`** (144 aggregated location rows):
   - **Schema:** `sheet, type_mark, grid_bay, condition, count`
   - Aggregated by structural column grid bay (lettered bottom-to-top A–D, numbered west-to-east 1–4) and condition per sheet, with exact agreement against `takeoff.csv` totals.

3. **`bom.csv`** (53 total lines: 26 attribution rows + 27 purchase rows):
   - **Schema:** `line_item, description, for_type_mark, condition, quantity, unit, unit_price, extended_price`
   - **Two Distinct Row Types:**
     - *Attribution Rows:* Quantity required by each `(for_type_mark, condition)` pair based on device counts and assembly item multiplicities. Unit rates correspond strictly to the earned volume band for each item's total required quantity.
     - *Purchase Rows:* Defined with `for_type_mark = (PURCHASE)` and `condition = (STOCK)` for all 27 catalogue items, incorporating the Owner's mandatory 5% spare stock rounded up to the nearest whole carton (zero deficit).
   - **Work Basket Total:** **$18,001.77** (exact sum of all attribution line items).
   - **Procurement Total:** **$20,290.99** (sum of purchase rows).

4. **`register.csv`** (23 requirement rows):
   - **Schema:** `family, document, clause, value, how_satisfied`
   - Covers all 23 verification clauses from Section 5 of the Takeoff Criteria Manual (E-01 through E-22), detailing governing documents, applied values, and compliance rationale.

5. **`basis.md`**:
   - Comprehensive narrative documenting:
     - Counting conventions applied (C1–C9) with corresponding clauses.
     - Drawing sheet sources per mark and governing issue (Addendum No. 02 dated 2026-08-07).
     - Identification and exclusion of unscheduled symbols (square with inscribed diamond at E-232 Bay A4 and E-233 Bay C4).
     - Condition split origin (E-002 mounting/branch precedence, A-102 DAMP zones, nearest wall centerline distances, and keynote governing wall rules).
     - Specific catalogue item assemblies selected per condition under Divisions 07 84 00, 26 05 33, 26 20 00, and 28 31 76.
     - Omission of the while-in-use hood line item per instructions (as the project catalogue carries no hood item).
     - Spare stock calculation methodology (5% surplus rounded up to whole cartons) and final basket total reconciliation ($18,001.77).