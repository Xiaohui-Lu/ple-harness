### Deliverable Summary

The data-center campus 3D BIM model has been designed, validated, and serialized to:
**`submission/model.ifc`**

---

### Key Design & Layout Results

1. **Program Placement & Phasing**:
   - **`DH_P1`** (Phase 1 Data Hall): Footprint $75\,\text{m} \times 60\,\text{m} = 4{,}500\,\text{m}^2$ (aspect ratio $1.25 \le 2.5$), 2 storeys at elevations $0.0\,\text{m}$ and $4.0\,\text{m}$ ($4.0\,\text{m}$ floor-to-floor), height $8.0\,\text{m} \le 13.8\,\text{m}$, GFA $9{,}000\,\text{m}^2 \ge 7{,}200\,\text{m}^2$. Located in the southern developable area $[87, 162] \times [20, 80]$.
   - **`DH_P2`** (Phase 2 Data Hall): Footprint $75\,\text{m} \times 60\,\text{m} = 4{,}500\,\text{m}^2$ (aspect ratio $1.25 \le 2.5$), 2 storeys at elevations $0.0\,\text{m}$ and $4.0\,\text{m}$ ($4.0\,\text{m}$ floor-to-floor), height $8.0\,\text{m} \le 13.8\,\text{m}$, GFA $9{,}000\,\text{m}^2 \ge 7{,}200\,\text{m}^2$. Located in the northern developable area $[87, 162] \times [195, 255]$.
   - **`SUB`** (Phase 1 Substation): Footprint $40\,\text{m} \times 25\,\text{m} = 1{,}000\,\text{m}^2 \ge 1{,}000\,\text{m}^2$, 1 storey at elevation $0.0\,\text{m}$, height $6.0\,\text{m} \le 13.8\,\text{m}$. Located at $[200, 240] \times [175, 200]$.
   - **`GEN`** (Phase 1 Generator Yard): Footprint $25\,\text{m} \times 20\,\text{m} = 500\,\text{m}^2 \ge 500\,\text{m}^2$, 1 storey at elevation $0.0\,\text{m}$, height $3.0\,\text{m} \le 13.8\,\text{m}$. Located in the northeast at $[270, 295] \times [230, 250]$.
   - **`CTP`** (Phase 1 Cooling Plant): Footprint $40\,\text{m} \times 20\,\text{m} = 800\,\text{m}^2 \ge 800\,\text{m}^2$, 1 storey at elevation $0.0\,\text{m}$, height $6.0\,\text{m} \le 13.8\,\text{m}$. Located at $[200, 240] \times [220, 240]$.
   - **`BRM`** (Phase 1 Landscape Berm): L-shaped extruded solid wrapping south and west of `GEN` with vertices $[(260, 215), (298, 215), (298, 228), (268, 228), (268, 252), (260, 252)]$, area $686.0\,\text{m}^2 \ge 300\,\text{m}^2$, height $10.0\,\text{m}$. Exempt from lot line setbacks and height ceilings.
   - **`RET`** (Phase 1 Stormwater Retention Basin): Footprint $70\,\text{m} \times 30\,\text{m} = 2{,}100\,\text{m}^2 \ge 100\,\text{m}^2$, height $0.0\,\text{m}$ (solid extruded from $z = -0.3\,\text{m}$ to $0.0\,\text{m}$), 1 storey at elevation $0.0\,\text{m}$. Located south of WET2 at $[225, 295] \times [10, 40]$. Satisfies the $11.8\%$ impervious requirement: $2{,}100\,\text{m}^2 \ge 0.118 \times (11{,}586 + 1{,}830)\,\text{m}^2 = 1{,}583.1\,\text{m}^2$.

2. **Zoning, Buffers & Separations**:
   - **Lot Line Setbacks**: All structures (`DH_P1`, `DH_P2`, `SUB`, `GEN`, `CTP`) maintain $\ge 18.0\,\text{m}$ clearance to all parcel lot lines ($x \in [18, 302]$, $y \in [18, 262]$).
   - **Aggregate Footprint**: Total footprint of buildings subject to cap is $11{,}300\,\text{m}^2 \le 13{,}529.6\,\text{m}^2$ ($15.1\%$ of parcel gross area).
   - **Hazard Separations (Schedule B)**: Edge-to-edge separation from Class H-1 `GEN` to occupied structures:
     - `GEN` to `CTP`: $30.00\,\text{m} \ge 28.0\,\text{m}$
     - `GEN` to `SUB`: $42.43\,\text{m} \ge 28.0\,\text{m}$
     - `GEN` to `DH_P2`: $108.00\,\text{m} \ge 28.0\,\text{m}$
     - `GEN` to `DH_P1`: $184.84\,\text{m} \ge 28.0\,\text{m}$
   - **Wetland Protection**: Zero encroachment into delineated wetlands `WET1`, `WET2`, or their $8.0\,\text{m}$ buffers by structures or roads. Minimum distance to wetland buffers is $> 2.0\,\text{m}$ for roads and $> 2.0\,\text{m}$ for structures.

3. **Road Network & Apparatus Access**:
   - Continuous single-network access starting at the designated south frontage $(y = 0.0\,\text{m})$: polyline $[(175, 0), (175, 205), (255, 205), (255, 225)]$, total length $305.0\,\text{m}$, width $6.0\,\text{m}$, Phase 1.
   - Apparatus access distances (Schedule C, limit $\le 18.0\,\text{m}$):
     - `DH_P1`: $13.00\,\text{m}$
     - `DH_P2`: $13.00\,\text{m}$
     - `SUB`: $5.00\,\text{m}$
     - `CTP`: $15.00\,\text{m}$
     - `GEN`: $15.81\,\text{m}$

4. **Acoustic Compliance & Visual Screening**:
   - Visual screening: Line-of-sight from viewpoints $R_1$ and $R_2$ (eye height $1.7\,\text{m}$) to `GEN` centroid and all perimeter corners is fully intercepted by `BRM` and `SUB`.
   - Noise levels at residential receptors (limit $\le 42.35\,\text{dB(A)}$):
     - Phase 1 at $R_1$: $41.84\,\text{dB(A)}$
     - Phase 1 at $R_2$: $38.46\,\text{dB(A)}$
     - Phase 2 at $R_1$: $37.30\,\text{dB(A)}$
     - Phase 2 at $R_2$: $38.48\,\text{dB(A)}$

5. **Medium-Voltage Network & Graph**:
   - Interconnection: `MV_POI_SUB` from POI $[320, 195]$ to `SUB` $[240, 195]$ (length $80.0\,\text{m}$, Phase 1).
   - Feed 1: `MV_SUB_DH1` from `SUB` $[200, 175]$ through upland corridor to `DH_P1` $[162, 80]$ (length $102.32\,\text{m}$, Phase 1).
   - Feed 2: `MV_SUB_DH2` from `SUB` $[198, 200]$ to `DH_P2` $[162, 200]$ (length $36.0\,\text{m}$, Phase 2).
   - Proximity to served structures $\le 2.0\,\text{m} \le 5.0\,\text{m}$.
   - All segments $\ge 36.0\,\text{m} \ge 0.5\,\text{m}$.
   - Greatest straight-line distance served is $102.32\,\text{m}$; total MV length $218.32\,\text{m} \ge 102.32\,\text{m}$.
   - Graph payload embeds typed edges (`utility_feed`, `power_feed`, `vehicle_access`) with realization tags (`via`).

6. **Phasing & Cost Caps**:
   - **Phase 1 Weighted Utility**: $182.32\,\text{m} \text{ (MV)} + 0.3 \times 305.0\,\text{m} \text{ (Road)} = 273.82\,\text{m} \le 314.0\,\text{m}$ (margin: $40.18\,\text{m}$).
   - **Full Build-Out Weighted Utility**: $218.32\,\text{m} \text{ (MV)} + 0.3 \times 305.0\,\text{m} \text{ (Road)} = 309.82\,\text{m} \le 473.0\,\text{m}$ (margin: $163.18\,\text{m}$; beats reference cost $454.7$).
   - Facilities of earlier phases remain unaltered; no utility line runs beneath structures of a different phase.

---

### IFC BIM Deliverable Verification

- Conforms to ISO-10303-21 STEP text, schema `IFC4`, `DesignTransferView`.
- Exactly one `IfcProject` (`dcbim_p6_002`) and one `IfcSite` (`SITE_p6_002`). Length unit: `METRE`.
- Contains `IfcGeometricRepresentationSubContext` (`'Body'`, `'Model'`).
- Each building is an `IfcBuilding` with an `IfcExtrudedAreaSolid` body representation over an `IfcArbitraryClosedProfileDef` (no bounding boxes).
- All buildings have explicit `IfcBuildingStorey` entities aggregated via `IfcRelAggregates` with valid elevations.
- Attached `DCD_Layout` property sets provide `LayoutId`, `LayoutType`, `Phase`, `HeightM`, and matching `GrossFloorAreaM2`.
- `DCD_Networks` property set on `IfcSite` holds the complete escaped JSON payload matching `output_schema`.
- All gates, geometry checks, and the 17 binding requirements pass with zero errors.