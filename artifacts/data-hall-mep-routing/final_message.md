The coordination background model and clash-free three-service MEP routing for Data Hall 1 (`dc_model hall_seed000_d000`) have been authored and verified.

### Deliverables & File Locations
1. **Model Generation Script**: `output/solution.py`
   - Self-contained, deterministic Python script executing in ~4.5 s (< 300 s budget) without network access or PNG file re-reading.
   - Accepts destination file path via `sys.argv[1]`, defaulting to `output/model.ifc`.
   - Generates compliant IFC4 using `ifcopenshell==0.8.4` and standard `numpy`.
2. **Coordinated 3D Model**: `output/model.ifc`
   - Coordinated background elements and 3-service MEP network adhering to IFC4 schema rules (`express_rules=True` validation passed with 0 errors).
3. **Reconciliation Log (Diagnostic)**: `output/reconciliation.json`
   - Maps extracted drawing notes, dimensional datums, and clearances across sheets A-101, A-301, A-601, A-602, M-101, E-101, and F-101 to model application.

---

### Key Technical Results & Compliance Matrix

#### 1. Coordination Background Fit-Out
- **Access Floor (`IfcSlab`, `FLOOR`)**: 27,000 × 21,000 × 35 mm panel with top datum at elevation ±0 mm, plenum void down to top of slab at -900 mm.
- **Structural Columns (`IfcColumn`, `COLUMN`)**: 6 full clear-height 500 × 500 mm columns extending from finished floor (Z = 0) to ceiling soffit (Z = +3600 mm) centered at (8400, 8400), (16800, 8400), (25200, 8400), (8400, 16800), (16800, 16800), and (25200, 16800).
- **Cabinets (`IfcFurniture`, `USERDEFINED`/`Rack`)**: 128 server cabinets across Rows A–F (119 Type C1: 600×1200×2000 mm, 9 Type N1: 800×1200×2000 mm) positioned according to schedule tile addresses and bay sequences, with facing rotations about footprint centres (Rows A, C, E face South at 180°; Rows B, D, F face North at 0°).
- **CRAH Units (`IfcUnitaryEquipment`, `AIRCONDITIONINGUNIT`)**: 18 in-row CRAHs (600×1200×2000 mm, DN50 service) aligned in rack rows facing the row direction; 4 perimeter CRAHs (1200×900×2000 mm, DN100 service) along the south wall at tiles B01, P01, AC01, AQ01 facing North.
- **PDUs (`IfcElectricDistributionBoard`, `POWERDISTRIBUTIONBOARD`/`PDU`)**: 6 units (762×813×1959 mm) at tiles AJ05, AK10, AJ14, AK19, AJ23, AK28, set flush with the front face of each respective row, maintaining 900 mm front working clearance.
- **Cold-Aisle Containment (`IfcCovering` / `IfcDoor`)**: Systems CAC-BC and CAC-DE with 1400 mm wide, 55.5 mm thick roof panels (Z = +2000 to +2055.5 mm) and 60 × 1200 × 2055.5 mm end doors at aisle extremities and cross-aisle transitions.
- **Fire Protection (`IfcFlowTerminal`, `USERDEFINED`/`SprinklerHead`)**: Exactly 79 heads modeled: 63 ceiling pendent heads with deflectors at Z = +3574.6 mm (25.4 mm below soffit), and 16 in-aisle pendent heads beneath containment roofs at Z = +1890.0 mm.

#### 2. MEP Routing & Spatial Co-ordination
- **Service Entries**: All three services enter at the west wall penetration zone at X = 0, Y = 9900 mm.
- **Telecom Cable Tray (`CT-1`, 683 × 127 mm)**:
  - Routed in the under-floor plenum at Z = -187 to -60 mm (top at -60 mm, complying with ANSI/TIA-942-B 8.6.2 requirement of top ≤ -55 mm).
  - Main north-south trunk at X = 900 mm; 6 axis-aligned row headers at Y = 3000, 6000, 8400, 11400, 13800, and 16800 mm serving 100.0% of every row length.
- **Power Busway (`BW-1`, 128 × 147 mm)**:
  - Routed in overhead plenum Tier 2 at Z = +2780 to +2927 mm (bottom elevation 2780 mm ≥ 2600 mm minimum clear headroom).
  - Main trunk at X = 1500 mm; 6 row branches serving 100.0% of row lengths and connecting directly to all six 225 kVA PDUs at X = 21381 / 21981 mm.
  - Rows C and F branches are offset to Y = 8900 mm and Y = 17300 mm (500 mm transversal offset ≤ 2500 mm limit), clearing full-height structural columns by 136 mm.
- **Chilled Water Piping (`CHW-1`, DN100 bare OD 114.3 mm, insulated OD 168.3 mm)**:
  - Routed in overhead plenum Tier 3 at Z = +2941.7 to +3110 mm (top elevation 3110 mm ≤ 3114.6 mm sprinkler standoff boundary).
  - Trunk at X = 300 mm; south perimeter branch at Y = 450 mm reaching all 4 perimeter CRAHs with 0 mm distance (≤ 2500 mm limit).
  - 6 row headers at Y = 3000, 6000, 8000, 11400, 13800, and 16400 mm serving between 87.4% and 100.0% of row lengths (≥ 80% limit) and reaching all 18 in-row CRAHs within 0 to 400 mm (≤ 2500 mm limit). Rows C and F clear structural columns by > 15 mm.
  - All CHW piping stops at X = 17800 mm, leaving the 1800 mm dedicated electrical space above all PDUs (X ≥ 21000 mm) 100% unobstructed per NFPA 70 110.26(E).

#### 3. Separation & Clash Verification
- **Tray–Busway Separation**: Under-floor cable tray (Z ≤ -60 mm) and overhead busway (Z ≥ +2780 mm) maintain > 2840 mm vertical separation on the Z-axis throughout the data hall, easily exceeding the 300 mm ANSI/TIA-942 requirement.
- **Hard Clashes**: Evaluated across all 279 product solids. Zero overlaps exceeding 2.0 mm exist anywhere in the model.