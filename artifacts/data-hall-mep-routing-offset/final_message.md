### Deliverable Summary

1. **`output/solution.py`**
   - **Role**: Self-contained, deterministic Python script that models the coordination background and MEP networks using `ifcopenshell==0.8.4` and `numpy`.
   - **CLI Interface**: Accepts target IFC output path via `sys.argv[1]` (defaulting to `output/model.ifc`).
   - **Execution Time**: ~5.8 seconds (well within the 300 s threshold).
   - **Schema Compliance**: IFC4 format using millimetre project units and SI placement matrix translations in metres, 2D swept solid profiles, standard spatial hierarchy (`IfcProject` $\rightarrow$ `IfcSite` $\rightarrow$ `IfcBuilding` $\rightarrow$ `IfcBuildingStorey`), exact IFC element classes with `Pset_DCM_*` property sets, validated with `express_rules=True` (0 schema/rule violations).

2. **`output/model.ifc`**
   - **Role**: Coordinated 3D openBIM IFC4 dataset containing the room geometry, background equipment, and connected MEP distribution networks.
   - **Coordination Background Elements**:
     - **Structural Columns**: 8 columns ($600 \times 600$ mm, clear height 3050 mm) at structural grid lines $A, B, C$ and $1, 2, 3$.
     - **Raised Access Floor**: $35$ mm panel ($Z = -35$ to $0$ mm AFF) conforming to the $27 \times 24$ m room outline and the $8400 \times 8400$ mm northwest cutout.
     - **Server Cabinets**: Exactly 94 cabinets ($42\text{U}$, $2000$ mm high) across Rows A (26), B (21), C (20), and D (27) located by accumulation from tile D with correct orientations (Rows A and C facing South; Rows B and D facing North). Structural conflict between the 7200 mm column grid and the 150 mm floor-tile offset is coordinated by omitting the bays designated `2-600` on Sheet A-601, ensuring zero clashes between cabinets and columns.
     - **CRAH Units**: 4 perimeter units ($1200 \times 900 \times 2000$ mm) along the South wall gallery at tiles B01, P01, AC01, AQ01, plus 12 in-row CRAH units ($2000$ mm high) at designated CU bays.
     - **Power Distribution Units**: 4 PDUs ($762 \times 813 \times 1959$ mm) at tiles AN05, AM10, AL14, AO19 flush-aligned with row front faces.
     - **Cold-Aisle Containment (CAC-BC)**: 4 roof panels ($1530$ mm wide, $55.5$ mm thick, underside at $2000$ mm AFF) and 4 end doors ($60 \times 2055.5$ mm) enclosing the cold aisle across the circulation cross-aisle and structural columns without clashing.
     - **Fire Suppression Sprinklers**: 104 heads total (94 ceiling pendent heads at $Z = +3025$ mm AFF on the nominal 2500 mm grid relocated clear of columns, plus 10 in-aisle heads under the containment roof at $Z = +1890$ mm AFF).
   - **MEP Distribution Routing & Networks**:
     - **Telecom Cable Tray (`CT-1`)**: $683 \times 127$ mm ladder tray entering at the West wall ($Y = 12470$ mm), running through the West service strip and across the under-floor plenum at $Z = -187$ to $-60$ mm AFF. Top of tray is maintained at $-60$ mm AFF, leaving $25$ mm clearance to the floor panel underside (exceeding the $20$ mm ANSI/TIA-942-B 8.6.2 requirement). Serves 100% of the length of Rows A, B, C, D with dedicated row drops.
     - **Power Busway (`BW-1`)**: $128 \times 147$ mm busway entering at the West wall ($Y = 12470$ mm) and running overhead at $Z = 2700$ to $2847$ mm AFF (minimum clear headroom $2700$ mm, exceeding the $2600$ mm requirement). Horizontal routing along row corridors maintains $> 550$ mm clearance from all ceiling sprinkler deflectors, keeping entirely clear of the 460 mm standoff keep-out zone. Vertical taps drop directly to PDUs PDU-01 through PDU-04. 62 hanger supports (`BuswaySupport`) are placed at $1400$ mm centres along the rows (respecting the 1500 mm NFPA 70 Art. 368 maximum span limit).
     - **Chilled Water Piping (`CHW-1`)**: DN100 / DN50 mains insulated with $25.4$ mm insulation ($168.3$ mm outer diameter) entering at the West wall ($Y = 12470$ mm) and running in the under-floor plenum at $Z = -480$ mm centreline. Connected headers serve 100% of Rows A, B, C, D and extend along the perimeter gallery to reach all 16 CRAHs ($0$ mm horizontal distance via 16 dedicated vertical branch connections). CHW is strictly segregated below the floor, remaining completely clear of the $1800$ mm dedicated electrical space above all PDUs.

3. **`output/reconciliation.json`**
   - Side log detailing the extraction and application status of all 36 dimensional, clearance, and specification notes across Sheets A-101, A-301, A-601, A-602, M-101, E-101, and F-101.
   - Summarizes verified diagnostics including:
     - Hard clashes $> 2$ mm: 0 across all 235 modeled solids.
     - Network connectivity: 100% single connected component for each service.
     - Row coverage: 100% along all four cabinet rows for all three services.
     - CRAH proximity: All 16 CRAHs reached within $0.0$ mm by the CHW network.
     - Tray-to-busway separation: $2760$ mm vertical separation on the $Z$-axis (exceeding the 300 mm ANSI/TIA-942 requirement).
     - Length breakdown: Cable tray ($90.5$ m under-floor), Busway ($101.1$ m overhead, $3.3$ m vertical transition), Chilled water ($118.7$ m under-floor).