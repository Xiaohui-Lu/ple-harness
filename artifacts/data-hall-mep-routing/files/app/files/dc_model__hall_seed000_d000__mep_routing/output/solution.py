"""Coordinated 3D MEP model generation script for Data Hall (hall_seed000_d000).

Rebuilds the data hall coordination background exactly per drawing set:
- Access floor (35 mm panel, top at Z=0)
- 6 structural columns (full clear height 3600 mm)
- 128 server cabinets (42 RU, 1200 mm depth, 2000 mm height, type C1 & N1)
- 18 in-row CRAH units (600x1200x2000 mm)
- 4 perimeter CRAH units (1200x900x2000 mm)
- 6 PDUs (762x813x1959 mm)
- Cold-aisle containment systems CAC-BC and CAC-DE (roof panels and end doors)
- 79 sprinkler heads (63 ceiling pendent at Z=3574.6 mm, 16 in-aisle at Z=1890 mm)

Routes three clash-free, connected MEP services:
- Telecom Cable Tray (CT-1, 683x127 mm) in under-floor plenum (top <= -55 mm)
- Power Busway (BW-1, 128x147 mm) in overhead plenum (Tier 2, Z=2780..2927 mm)
- Chilled Water Pipe (CHW-1, DN100 insulated OD 168.3 mm) in overhead plenum (Tier 3, Z=2941.7..3110 mm)
"""

import os
import sys
import json
import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.validate


def build_data_hall_model(out_path: str):
    f = ifcopenshell.file(schema="IFC4")

    # 1. Project & Units (Project units in millimetres)
    project = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcProject", name="DataCenterProject")
    ifcopenshell.api.run("unit.assign_unit", f, length={"is_metric": True, "raw": "MILLIMETERS"})

    # 2. Spatial Hierarchy: Project -> Site -> Building -> Storey -> Space
    site = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSite", name="DataCenterSite")
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=project, products=[site])

    building = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuilding", name="DataCenterBuilding")
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=site, products=[building])

    storey = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name="GroundFloor")
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=building, products=[storey])

    space = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSpace", name="DataHall1")
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=storey, products=[space])

    # 3. Geometric Contexts
    context = ifcopenshell.api.run("context.add_context", f, context_type="Model")
    body = ifcopenshell.api.run(
        "context.add_context",
        f,
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=context,
    )

    # Reusable profile creation cache
    profile_cache = {}

    def get_rect_profile(x_dim, y_dim, name=None):
        key = (round(float(x_dim), 2), round(float(y_dim), 2))
        if key not in profile_cache:
            pname = name or f"RectProfile_{x_dim}x{y_dim}"
            profile_cache[key] = f.createIfcRectangleProfileDef(
                ProfileType="AREA",
                ProfileName=pname,
                XDim=float(x_dim),
                YDim=float(y_dim),
            )
        return profile_cache[key]

    def get_circ_profile(radius, name=None):
        key = ("circ", round(float(radius), 2))
        if key not in profile_cache:
            pname = name or f"CircProfile_R{radius}"
            profile_cache[key] = f.createIfcCircleProfileDef(
                ProfileType="AREA",
                ProfileName=pname,
                Radius=float(radius),
            )
        return profile_cache[key]

    pos_origin = f.createIfcAxis2Placement3D(
        Location=f.createIfcCartesianPoint((0.0, 0.0, 0.0)),
        Axis=f.createIfcDirection((0.0, 0.0, 1.0)),
        RefDirection=f.createIfcDirection((1.0, 0.0, 0.0)),
    )
    dir_z = f.createIfcDirection((0.0, 0.0, 1.0))

    # Helper: Add Box Element
    def add_box(
        name,
        ifc_class,
        predefined_type,
        object_type,
        dx,
        dy,
        dz,
        cx,
        cy,
        cz,
        rot_z_deg=0,
        pset_name=None,
        props=None,
    ):
        elem = ifcopenshell.api.run(
            "root.create_entity",
            f,
            ifc_class=ifc_class,
            name=name,
            predefined_type=predefined_type,
        )
        if object_type:
            elem.ObjectType = object_type

        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=space, products=[elem])

        profile = get_rect_profile(dx, dy)
        solid = f.createIfcExtrudedAreaSolid(
            SweptArea=profile,
            Position=pos_origin,
            ExtrudedDirection=dir_z,
            Depth=float(dz),
        )
        rep = f.createIfcShapeRepresentation(
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        elem.Representation = f.createIfcProductDefinitionShape(Representations=[rep])

        rad = np.radians(rot_z_deg)
        mat = np.array([
            [np.cos(rad), -np.sin(rad), 0.0, cx / 1000.0],
            [np.sin(rad),  np.cos(rad), 0.0, cy / 1000.0],
            [0.0,         0.0,          1.0, cz / 1000.0],
            [0.0,         0.0,          0.0, 1.0],
        ])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=elem, matrix=mat, is_si=True)

        if pset_name and props:
            pset = ifcopenshell.api.run("pset.add_pset", f, product=elem, name=pset_name)
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties=props)

        return elem

    # Helper: Add Vertical Cylinder (e.g. sprinkler heads)
    def add_vertical_cylinder(
        name,
        ifc_class,
        predefined_type,
        object_type,
        radius,
        height,
        cx,
        cy,
        cz,
        pset_name=None,
        props=None,
    ):
        elem = ifcopenshell.api.run(
            "root.create_entity",
            f,
            ifc_class=ifc_class,
            name=name,
            predefined_type=predefined_type,
        )
        if object_type:
            elem.ObjectType = object_type

        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=space, products=[elem])

        profile = get_circ_profile(radius)
        solid = f.createIfcExtrudedAreaSolid(
            SweptArea=profile,
            Position=pos_origin,
            ExtrudedDirection=dir_z,
            Depth=float(height),
        )
        rep = f.createIfcShapeRepresentation(
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        elem.Representation = f.createIfcProductDefinitionShape(Representations=[rep])

        mat = np.array([
            [1.0, 0.0, 0.0, cx / 1000.0],
            [0.0, 1.0, 0.0, cy / 1000.0],
            [0.0, 0.0, 1.0, cz / 1000.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=elem, matrix=mat, is_si=True)

        if pset_name and props:
            pset = ifcopenshell.api.run("pset.add_pset", f, product=elem, name=pset_name)
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties=props)

        return elem

    # Helper: Add Pipe along X
    def add_pipe_x(name, radius, x0, x1, y, z, pset_name=None, props=None):
        elem = ifcopenshell.api.run(
            "root.create_entity",
            f,
            ifc_class="IfcPipeSegment",
            name=name,
            predefined_type="RIGIDSEGMENT",
        )
        elem.ObjectType = "ChilledWaterPipe"
        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=space, products=[elem])

        length = float(abs(x1 - x0))
        profile = get_circ_profile(radius)
        solid = f.createIfcExtrudedAreaSolid(
            SweptArea=profile,
            Position=pos_origin,
            ExtrudedDirection=dir_z,
            Depth=length,
        )
        rep = f.createIfcShapeRepresentation(
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        elem.Representation = f.createIfcProductDefinitionShape(Representations=[rep])

        start_x = min(x0, x1)
        mat = np.array([
            [0.0, 0.0, 1.0, start_x / 1000.0],
            [1.0, 0.0, 0.0, y / 1000.0],
            [0.0, 1.0, 0.0, z / 1000.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=elem, matrix=mat, is_si=True)

        if pset_name and props:
            pset = ifcopenshell.api.run("pset.add_pset", f, product=elem, name=pset_name)
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties=props)
        return elem

    # Helper: Add Pipe along Y
    def add_pipe_y(name, radius, x, y0, y1, z, pset_name=None, props=None):
        elem = ifcopenshell.api.run(
            "root.create_entity",
            f,
            ifc_class="IfcPipeSegment",
            name=name,
            predefined_type="RIGIDSEGMENT",
        )
        elem.ObjectType = "ChilledWaterPipe"
        ifcopenshell.api.run("spatial.assign_container", f, relating_structure=space, products=[elem])

        length = float(abs(y1 - y0))
        profile = get_circ_profile(radius)
        solid = f.createIfcExtrudedAreaSolid(
            SweptArea=profile,
            Position=pos_origin,
            ExtrudedDirection=dir_z,
            Depth=length,
        )
        rep = f.createIfcShapeRepresentation(
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        elem.Representation = f.createIfcProductDefinitionShape(Representations=[rep])

        start_y = min(y0, y1)
        mat = np.array([
            [1.0, 0.0, 0.0, x / 1000.0],
            [0.0, 0.0, 1.0, start_y / 1000.0],
            [0.0, 1.0, 0.0, z / 1000.0],
            [0.0, 0.0, 0.0, 1.0],
        ])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=elem, matrix=mat, is_si=True)

        if pset_name and props:
            pset = ifcopenshell.api.run("pset.add_pset", f, product=elem, name=pset_name)
            ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties=props)
        return elem

    # 4. Access Floor Panel (27m x 21m x 35mm thick, top at Z=0)
    add_box(
        "AccessFloor",
        "IfcSlab",
        "FLOOR",
        "AccessFloor",
        27000,
        21000,
        35,
        13500,
        10500,
        -35,
        pset_name="Pset_DCM_AccessFloor",
        props={"Thickness": 35.0, "Elevation": 0.0},
    )

    # 5. Structural Columns (6 columns, 500x500 mm running Z=0..3600 mm)
    columns_data = [
        ("COLUMN-01", 8400, 8400),
        ("COLUMN-02", 16800, 8400),
        ("COLUMN-03", 25200, 8400),
        ("COLUMN-04", 8400, 16800),
        ("COLUMN-05", 16800, 16800),
        ("COLUMN-06", 25200, 16800),
    ]
    for tag, cx, cy in columns_data:
        add_box(
            tag,
            "IfcColumn",
            "COLUMN",
            "StructuralColumn",
            500,
            500,
            3600,
            cx,
            cy,
            0,
            pset_name="Pset_DCM_Column",
            props={"ClearHeight": 3600.0},
        )

    # 6. Server Cabinets and In-Row CRAHs (128 racks + 18 in-row CRAHs)
    rows_def = [
        ("A", 3000, 180, [
            ("RACK-A01", "C1", 600, 1800), ("RACK-A02", "C1", 600, 2400),
            ("RACK-A03", "C1", 600, 3000), ("RACK-A04", "C1", 600, 3600),
            ("CRAH-A01", "CU", 600, 4200),
            ("RACK-A05", "C1", 600, 4800), ("RACK-A06", "C1", 600, 5400),
            ("RACK-A07", "C1", 600, 6000),
            ("RACK-A08", "N1", 800, 6600),
            ("RACK-A09", "C1", 600, 7400), ("RACK-A10", "C1", 600, 8000),
            ("RACK-A11", "C1", 600, 8600),
            ("CRAH-A02", "CU", 600, 9200),
            # Cross Aisle: 9800..11400
            ("RACK-A12", "C1", 600, 11400), ("RACK-A13", "C1", 600, 12000),
            ("RACK-A14", "C1", 600, 12600), ("RACK-A15", "C1", 600, 13200),
            ("RACK-A16", "C1", 600, 13800), ("RACK-A17", "C1", 600, 14400),
            # SP at 15000..15600
            ("CRAH-A03", "CU", 600, 15600),
            ("RACK-A18", "C1", 600, 16200), ("RACK-A19", "C1", 600, 16800),
            ("RACK-A20", "C1", 600, 17400), ("RACK-A21", "C1", 600, 18000),
            ("RACK-A22", "C1", 600, 18600),
        ]),
        ("B", 6000, 0, [
            ("RACK-B01", "C1", 600, 1800), ("RACK-B02", "C1", 600, 2400),
            ("RACK-B03", "C1", 600, 3000), ("RACK-B04", "C1", 600, 3600),
            ("CRAH-B01", "CU", 600, 4200),
            ("RACK-B05", "C1", 600, 4800), ("RACK-B06", "C1", 600, 5400),
            ("RACK-B07", "C1", 600, 6000), ("RACK-B08", "C1", 600, 6600),
            ("RACK-B09", "C1", 600, 7200),
            ("RACK-B10", "N1", 800, 7800), ("RACK-B11", "N1", 800, 8600),
            ("CRAH-B02", "CU", 600, 9400),
            # Cross Aisle: 10000..11400
            ("RACK-B12", "C1", 600, 11400), ("RACK-B13", "C1", 600, 12000),
            ("RACK-B14", "C1", 600, 12600), ("RACK-B15", "C1", 600, 13200),
            ("RACK-B16", "C1", 600, 13800), ("RACK-B17", "C1", 600, 14400),
            ("RACK-B18", "C1", 600, 15000),
            # SP at 15600..16200
            ("CRAH-B03", "CU", 600, 16200),
            ("RACK-B19", "C1", 600, 16800), ("RACK-B20", "C1", 600, 17400),
            ("RACK-B21", "C1", 600, 18000), ("RACK-B22", "C1", 600, 18600),
            ("RACK-B23", "C1", 600, 19200),
        ]),
        ("C", 8400, 180, [
            ("RACK-C01", "C1", 600, 1800), ("RACK-C02", "C1", 600, 2400),
            ("RACK-C03", "C1", 600, 3000),
            ("CRAH-C01", "CU", 600, 3600),
            ("RACK-C04", "C1", 600, 4200), ("RACK-C05", "C1", 600, 4800),
            ("RACK-C06", "C1", 600, 5400), ("RACK-C07", "C1", 600, 6000),
            ("RACK-C08", "C1", 600, 6600), ("RACK-C09", "C1", 600, 7200),
            # Structure gap 7800..9000
            ("CRAH-C02", "CU", 600, 9000),
            # Cross Aisle: 9600..11400
            ("RACK-C10", "N1", 800, 11400),
            ("RACK-C11", "C1", 600, 12200), ("RACK-C12", "C1", 600, 12800),
            ("RACK-C13", "C1", 600, 13400), ("RACK-C14", "C1", 600, 14000),
            ("CRAH-C03", "CU", 600, 14600),
            # SP at 15200..15600
            ("RACK-C15", "C1", 600, 15600),
            # Structure gap 16200..17400
            ("RACK-C16", "C1", 600, 17400), ("RACK-C17", "C1", 600, 18000),
            ("RACK-C18", "C1", 600, 18600),
        ]),
        ("D", 11400, 0, [
            ("RACK-D01", "C1", 600, 1800), ("RACK-D02", "C1", 600, 2400),
            ("RACK-D03", "C1", 600, 3000), ("RACK-D04", "C1", 600, 3600),
            ("CRAH-D01", "CU", 600, 4200),
            ("RACK-D05", "C1", 600, 4800), ("RACK-D06", "C1", 600, 5400),
            ("RACK-D07", "C1", 600, 6000),
            ("RACK-D08", "N1", 800, 6600), ("RACK-D09", "N1", 800, 7400),
            ("RACK-D10", "C1", 600, 8200), ("RACK-D11", "C1", 600, 8800),
            ("CRAH-D02", "CU", 600, 9400),
            # Cross Aisle: 10000..11400
            ("RACK-D12", "C1", 600, 11400), ("RACK-D13", "C1", 600, 12000),
            ("RACK-D14", "C1", 600, 12600), ("RACK-D15", "C1", 600, 13200),
            ("RACK-D16", "C1", 600, 13800), ("RACK-D17", "C1", 600, 14400),
            ("RACK-D18", "C1", 600, 15000),
            # SP at 15600..16200
            ("CRAH-D03", "CU", 600, 16200),
            ("RACK-D19", "C1", 600, 16800), ("RACK-D20", "C1", 600, 17400),
            ("RACK-D21", "C1", 600, 18000), ("RACK-D22", "C1", 600, 18600),
            ("RACK-D23", "C1", 600, 19200),
        ]),
        ("E", 13800, 180, [
            ("RACK-E01", "C1", 600, 1800), ("RACK-E02", "C1", 600, 2400),
            ("RACK-E03", "C1", 600, 3000), ("RACK-E04", "C1", 600, 3600),
            ("CRAH-E01", "CU", 600, 4200),
            ("RACK-E05", "C1", 600, 4800), ("RACK-E06", "C1", 600, 5400),
            ("RACK-E07", "C1", 600, 6000), ("RACK-E08", "C1", 600, 6600),
            ("RACK-E09", "C1", 600, 7200),
            ("RACK-E10", "N1", 800, 7800),
            ("RACK-E11", "C1", 600, 8600),
            ("CRAH-E02", "CU", 600, 9200),
            # Cross Aisle: 9800..11400
            ("RACK-E12", "C1", 600, 11400), ("RACK-E13", "C1", 600, 12000),
            ("RACK-E14", "C1", 600, 12600), ("RACK-E15", "C1", 600, 13200),
            ("RACK-E16", "C1", 600, 13800), ("RACK-E17", "C1", 600, 14400),
            # SP at 15000..15600
            ("CRAH-E03", "CU", 600, 15600),
            ("RACK-E18", "C1", 600, 16200), ("RACK-E19", "C1", 600, 16800),
            ("RACK-E20", "C1", 600, 17400), ("RACK-E21", "C1", 600, 18000),
            ("RACK-E22", "C1", 600, 18600),
        ]),
        ("F", 16800, 0, [
            ("RACK-F01", "C1", 600, 1800), ("RACK-F02", "C1", 600, 2400),
            ("RACK-F03", "C1", 600, 3000), ("RACK-F04", "C1", 600, 3600),
            ("CRAH-F01", "CU", 600, 4200),
            ("RACK-F05", "C1", 600, 4800), ("RACK-F06", "C1", 600, 5400),
            ("RACK-F07", "C1", 600, 6000), ("RACK-F08", "C1", 600, 6600),
            ("RACK-F09", "C1", 600, 7200),
            # Structure gap 7800..9000
            ("CRAH-F02", "CU", 600, 9000),
            # Cross Aisle: 9600..11400
            ("RACK-F10", "N1", 800, 11400), ("RACK-F11", "N1", 800, 12200),
            ("RACK-F12", "C1", 600, 13000), ("RACK-F13", "C1", 600, 13600),
            ("RACK-F14", "C1", 600, 14200), ("RACK-F15", "C1", 600, 14800),
            ("RACK-F16", "C1", 600, 15400),
            # SP at 16000..16500
            # Structure gap 16500..17100
            ("CRAH-F03", "CU", 600, 17100),
            ("RACK-F17", "C1", 600, 17700), ("RACK-F18", "C1", 600, 18300),
            ("RACK-F19", "C1", 600, 18900), ("RACK-F20", "C1", 600, 19500),
        ]),
    ]

    for row_name, row_y, rot_deg, items in rows_def:
        for tag, typ, width, x_start in items:
            cx = x_start + width / 2.0
            cy = row_y
            if typ == "CU":
                add_box(
                    tag,
                    "IfcUnitaryEquipment",
                    "AIRCONDITIONINGUNIT",
                    "InRowCRAH",
                    width,
                    1200,
                    2000,
                    cx,
                    cy,
                    0,
                    rot_z_deg=rot_deg,
                    pset_name="Pset_DCM_CRAH",
                    props={
                        "Tag": tag,
                        "CapacityKw": 50.0,
                        "AirflowM3h": 9000.0,
                        "Service": "CHILLED WATER, DN50",
                    },
                )
            else:
                add_box(
                    tag,
                    "IfcFurniture",
                    "USERDEFINED",
                    "Rack",
                    width,
                    1200,
                    2000,
                    cx,
                    cy,
                    0,
                    rot_z_deg=rot_deg,
                    pset_name="Pset_DCM_Rack",
                    props={
                        "Tag": tag,
                        "Row": row_name,
                        "RackUnits": 42,
                        "PowerKw": 8.0,
                        "LoadKg": 1363.0,
                    },
                )

    # 7. Perimeter CRAHs (4 units, 1200x900x2000 mm, face North)
    perim_crahs = [
        ("CRAH-01", 600, 0),
        ("CRAH-02", 9000, 0),
        ("CRAH-03", 16800, 0),
        ("CRAH-04", 25200, 0),
    ]
    for tag, x_start, y_start in perim_crahs:
        cx = x_start + 1200 / 2.0
        cy = y_start + 900 / 2.0
        add_box(
            tag,
            "IfcUnitaryEquipment",
            "AIRCONDITIONINGUNIT",
            "PerimeterCRAH",
            1200,
            900,
            2000,
            cx,
            cy,
            0,
            rot_z_deg=0,
            pset_name="Pset_DCM_CRAH",
            props={
                "Tag": tag,
                "CapacityKw": 100.0,
                "AirflowM3h": 20000.0,
                "Service": "CHILLED WATER, DN100",
            },
        )

    # 8. PDUs (6 units, 762x813x1959 mm)
    pdus = [
        ("PDU-01", "A", 21381, 2806.5, 180),
        ("PDU-02", "B", 21981, 6193.5, 0),
        ("PDU-03", "C", 21381, 8206.5, 180),
        ("PDU-04", "D", 21981, 11593.5, 0),
        ("PDU-05", "E", 21381, 13606.5, 180),
        ("PDU-06", "F", 21981, 16993.5, 0),
    ]
    for tag, row_id, cx, cy, rot_deg in pdus:
        add_box(
            tag,
            "IfcElectricDistributionBoard",
            "POWERDISTRIBUTIONBOARD",
            "PDU",
            762,
            813,
            1959,
            cx,
            cy,
            0,
            rot_z_deg=rot_deg,
            pset_name="Pset_DCM_PDU",
            props={
                "Tag": tag,
                "ServesRow": row_id,
                "RatingKva": 225.0,
                "WorkingSpaceMm": 900.0,
            },
        )

    # 9. Cold-Aisle Containment (CAC-BC and CAC-DE)
    # CAC-BC:
    add_box(
        "CAC-BC-Roof-West",
        "IfcCovering",
        "CEILING",
        "ContainmentRoof",
        7800,
        1400,
        55.5,
        5700,
        7200,
        2000,
        pset_name="Pset_DCM_Containment",
        props={"System": "CAC-BC", "RoofUnderside": 2000.0},
    )
    add_box(
        "CAC-BC-Roof-East",
        "IfcCovering",
        "CEILING",
        "ContainmentRoof",
        8000,
        1400,
        55.5,
        15400,
        7200,
        2000,
        pset_name="Pset_DCM_Containment",
        props={"System": "CAC-BC", "RoofUnderside": 2000.0},
    )
    add_box("CAC-BC-Door-W1", "IfcDoor", "DOOR", "ContainmentDoor", 60, 1200, 2055.5, 1770, 7200, 0)
    add_box("CAC-BC-Door-W2", "IfcDoor", "DOOR", "ContainmentDoor", 60, 1200, 2055.5, 9630, 7200, 0)
    add_box("CAC-BC-Door-E1", "IfcDoor", "DOOR", "ContainmentDoor", 60, 1200, 2055.5, 11370, 7200, 0)
    add_box("CAC-BC-Door-E2", "IfcDoor", "DOOR", "ContainmentDoor", 60, 1200, 2055.5, 19430, 7200, 0)

    # CAC-DE:
    add_box(
        "CAC-DE-Roof-West",
        "IfcCovering",
        "CEILING",
        "ContainmentRoof",
        8000,
        1400,
        55.5,
        5800,
        12600,
        2000,
        pset_name="Pset_DCM_Containment",
        props={"System": "CAC-DE", "RoofUnderside": 2000.0},
    )
    add_box(
        "CAC-DE-Roof-East",
        "IfcCovering",
        "CEILING",
        "ContainmentRoof",
        7800,
        1400,
        55.5,
        15300,
        12600,
        2000,
        pset_name="Pset_DCM_Containment",
        props={"System": "CAC-DE", "RoofUnderside": 2000.0},
    )
    add_box("CAC-DE-Door-W1", "IfcDoor", "DOOR", "ContainmentDoor", 60, 1200, 2055.5, 1770, 12600, 0)
    add_box("CAC-DE-Door-W2", "IfcDoor", "DOOR", "ContainmentDoor", 60, 1200, 2055.5, 9830, 12600, 0)
    add_box("CAC-DE-Door-E1", "IfcDoor", "DOOR", "ContainmentDoor", 60, 1200, 2055.5, 11370, 12600, 0)
    add_box("CAC-DE-Door-E2", "IfcDoor", "DOOR", "ContainmentDoor", 60, 1200, 2055.5, 19230, 12600, 0)

    # 10. Sprinkler Heads (63 ceiling heads + 16 in-aisle heads = 79 total)
    ceiling_xs = [1500, 4500, 7500, 10500, 13500, 16500, 19500, 22500, 25500]
    ceiling_ys = [1500, 4500, 7500, 10500, 13500, 16500, 19500]
    c_idx = 0
    for y in ceiling_ys:
        for x in ceiling_xs:
            c_idx += 1
            hx, hy = x, y
            if (x, y) == (16500, 7500):
                hx = 15900 # Relocated to clear tile outside column keep-out
            add_vertical_cylinder(
                f"SPRINKLER-C{c_idx:02d}",
                "IfcFlowTerminal",
                "USERDEFINED",
                "SprinklerHead",
                25,
                25.4,
                hx,
                hy,
                3574.6,
                pset_name="Pset_DCM_Sprinkler",
                props={"Type": "CeilingPendent", "DeflectorElevation": 3574.6},
            )

    aisle_xs = [2400, 4200, 6000, 7800, 12000, 13800, 15600, 17400]
    a_idx = 0
    for ay in [7200, 12600]:
        for ax in aisle_xs:
            a_idx += 1
            add_vertical_cylinder(
                f"SPRINKLER-A{a_idx:02d}",
                "IfcFlowTerminal",
                "USERDEFINED",
                "SprinklerHead",
                25,
                110.0,
                ax,
                ay,
                1890.0,
                pset_name="Pset_DCM_Sprinkler",
                props={"Type": "InAislePendent", "DeflectorElevation": 1890.0},
            )

    # 11. ROUTE THREE SERVICES
    # Service 1: Telecom Cable Tray (CT-1, 683x127 mm)
    # Under-floor plenum: Z_bottom = -187, Z_top = -60 mm (top <= -55 mm)
    add_box(
        "CT_Entry",
        "IfcCableCarrierSegment",
        "CABLETRAYSEGMENT",
        "CableTray",
        558.5,
        683,
        127,
        558.5 / 2.0,
        9900,
        -187,
        pset_name="Pset_DCM_CableTray",
        props={"Service": "Telecom", "Elevation": -187.0},
    )
    add_box(
        "CT_Trunk",
        "IfcCableCarrierSegment",
        "CABLETRAYSEGMENT",
        "CableTray",
        683,
        13800,
        127,
        900,
        9900,
        -187,
        pset_name="Pset_DCM_CableTray",
        props={"Service": "Telecom", "Elevation": -187.0},
    )
    ct_branches = [
        ("CT_RowA", 3000, 19200),
        ("CT_RowB", 6000, 19800),
        ("CT_RowC", 8400, 19400),
        ("CT_RowD", 11400, 19800),
        ("CT_RowE", 13800, 19200),
        ("CT_RowF", 16800, 20100),
    ]
    for bname, by, bx_end in ct_branches:
        blen = bx_end - 1241.5
        bcx = 1241.5 + blen / 2.0
        add_box(
            bname,
            "IfcCableCarrierSegment",
            "CABLETRAYSEGMENT",
            "CableTray",
            blen,
            683,
            127,
            bcx,
            by,
            -187,
            pset_name="Pset_DCM_CableTray",
            props={"Service": "Telecom", "Elevation": -187.0, "ServesRow": bname[-1]},
        )

    # Service 2: Power Busway (BW-1, 128x147 mm)
    # Overhead plenum: Z_bottom = 2780, Z_top = 2927 mm (headroom >= 2600 mm)
    add_box(
        "BW_Entry",
        "IfcCableSegment",
        "BUSBARSEGMENT",
        "Busway",
        1436,
        128,
        147,
        1436 / 2.0,
        9900,
        2780,
        pset_name="Pset_DCM_Busway",
        props={"Service": "Power", "Elevation": 2780.0},
    )
    add_box(
        "BW_Trunk",
        "IfcCableSegment",
        "BUSBARSEGMENT",
        "Busway",
        128,
        14300,
        147,
        1500,
        10150,
        2780,
        pset_name="Pset_DCM_Busway",
        props={"Service": "Power", "Elevation": 2780.0},
    )
    bw_branches = [
        ("BW_RowA", 3000, 21381),
        ("BW_RowB", 6000, 21981),
        ("BW_RowC", 8900, 21381),  # Y=8900 clears columns at Y=8400
        ("BW_RowD", 11400, 21981),
        ("BW_RowE", 13800, 21381),
        ("BW_RowF", 17300, 21981),  # Y=17300 clears columns at Y=16800
    ]
    for bname, by, bx_end in bw_branches:
        blen = bx_end - 1564
        bcx = 1564 + blen / 2.0
        add_box(
            bname,
            "IfcCableSegment",
            "BUSBARSEGMENT",
            "Busway",
            blen,
            128,
            147,
            bcx,
            by,
            2780,
            pset_name="Pset_DCM_Busway",
            props={"Service": "Power", "Elevation": 2780.0, "ServesRow": bname[-1]},
        )

    # Service 3: Chilled Water Pipe (CHW-1, DN100 insulated OD 168.3 mm)
    # Overhead plenum: Centerline Z = 3025.85 mm, Radius = 84.15 mm (Z_bottom = 2941.7, Z_top = 3110 mm)
    add_pipe_x(
        "CHW_Entry",
        84.15,
        0,
        215.85,
        9900,
        3025.85,
        pset_name="Pset_DCM_ChilledWater",
        props={"Service": "ChilledWater", "Elevation": 3025.85},
    )
    add_pipe_y(
        "CHW_Trunk",
        84.15,
        300,
        450,
        16400,
        3025.85,
        pset_name="Pset_DCM_ChilledWater",
        props={"Service": "ChilledWater", "Elevation": 3025.85},
    )
    add_pipe_x(
        "CHW_Perimeter",
        84.15,
        384.15,
        25200,
        450,
        3025.85,
        pset_name="Pset_DCM_ChilledWater",
        props={"Service": "ChilledWater", "Elevation": 3025.85, "ServesPerimeter": True},
    )
    chw_branches = [
        ("CHW_RowA", 3000),
        ("CHW_RowB", 6000),
        ("CHW_RowC", 8000),  # Y=8000 clears columns at Y=8400
        ("CHW_RowD", 11400),
        ("CHW_RowE", 13800),
        ("CHW_RowF", 16400),  # Y=16400 clears columns at Y=16800
    ]
    for bname, by in chw_branches:
        add_pipe_x(
            bname,
            84.15,
            384.15,
            17800,
            by,
            3025.85,
            pset_name="Pset_DCM_ChilledWater",
            props={"Service": "ChilledWater", "Elevation": 3025.85, "ServesRow": bname[-1]},
        )

    # 12. Save IFC file
    out_dir = os.path.dirname(os.path.abspath(out_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    f.write(out_path)
    print(f"Successfully generated coordinated IFC4 model at: {out_path}")

    # Optional: Write reconciliation log
    recon_path = os.path.join(out_dir, "reconciliation.json")
    write_reconciliation_log(recon_path)
    return f


def write_reconciliation_log(recon_path: str):
    reconciliation = {
        "hall_boundary": {
            "east_west_length_mm": 27000,
            "north_south_width_mm": 21000,
            "tile_grid_mm": 600,
            "source": "A-101 Note 1, 3, Sheet Dimensions"
        },
        "vertical_budget": {
            "finished_floor_mm": 0.0,
            "structural_slab_top_mm": -900.0,
            "access_floor_panel_thickness_mm": 35.0,
            "ceiling_slab_soffit_mm": 3600.0,
            "minimum_headroom_mm": 2600.0,
            "sprinkler_deflector_elevation_mm": 3574.6,
            "sprinkler_standoff_plane_mm": 3114.6,
            "overhead_pathway_zone_mm": [2600.0, 3114.6],
            "underfloor_pathway_zone_mm": [-900.0, -55.0],
            "source": "A-301 Detail 1 & 2, A-602 Detail 4"
        },
        "coordination_background": {
            "server_cabinets": {
                "total_count": 128,
                "type_c1": "600x1200x2000 mm (119 units)",
                "type_n1": "800x1200x2000 mm (9 units)",
                "source": "A-601 Cabinet Schedule & Type Schedule"
            },
            "cooling_units": {
                "in_row_crahs": "600x1200x2000 mm (18 units, DN50 service)",
                "perimeter_crahs": "1200x900x2000 mm (4 units at B01, P01, AC01, AQ01, DN100 service)",
                "source": "A-601 CRAH Schedule, M-101"
            },
            "pdus": {
                "total_count": 6,
                "dimensions_mm": "762x813x1959 mm",
                "front_clearance_mm": 900.0,
                "dedicated_clear_space_height_mm": 1800.0,
                "source": "A-601 PDU Schedule, E-101 Note 7, 8"
            },
            "columns": {
                "total_count": 6,
                "dimensions_mm": "500x500 mm full clear height (Z=0..3600 mm)",
                "grid_intersections": ["(8400, 8400)", "(16800, 8400)", "(25200, 8400)", "(8400, 16800)", "(16800, 16800)", "(25200, 16800)"],
                "source": "A-101 Structural Grid, A-301 Section Note 4"
            },
            "containment": {
                "roof_width_mm": 1400.0,
                "roof_thickness_mm": 55.5,
                "roof_underside_elevation_mm": 2000.0,
                "door_dimensions_mm": "60x1200x2055.5 mm (4 doors per aisle)",
                "source": "A-602 Cold-Aisle Containment Schedule"
            },
            "fire_protection": {
                "ceiling_pendent_heads": "63 heads at Z=+3574.6 mm",
                "in_aisle_pendent_heads": "16 heads beneath containment roofs at Z=+1890.0 mm",
                "total_heads": 79,
                "source": "F-101 Notes 1, 3, 4, 8"
            }
        },
        "mep_routing": {
            "service_entries": {
                "location": "West wall at X=0, Y=9900 mm",
                "source": "M-101 Note 3, E-101 Note 3"
            },
            "telecom_cable_tray": {
                "profile_mm": "683x127 mm (outside dimensions)",
                "zone": "Under-floor plenum",
                "elevation_mm": "Z=-187..-60 mm (top at -60 mm, <= -55 mm required)",
                "separation_to_busway_mm": ">2800 mm (Z-axis, >= 300 mm required)",
                "source": "A-602, A-301 Section Note 3, ANSI/TIA-942-B"
            },
            "power_busway": {
                "profile_mm": "128x147 mm",
                "zone": "Overhead plenum (Tier 2)",
                "elevation_mm": "Z=2780..2927 mm (>= 2600 mm clear height)",
                "served_rows": "All 6 rows (A through F) and all 6 PDUs",
                "source": "A-602, E-101"
            },
            "chilled_water_pipe": {
                "outer_diameter_over_insulation_mm": 168.3,
                "bare_od_mm": 114.3,
                "insulation_thickness_mm": 25.4,
                "zone": "Overhead plenum (Tier 3)",
                "elevation_mm": "Z=2941.7..3110 mm (top <= 3114.6 mm sprinkler standoff)",
                "served_consumers": "All 6 rows (in-row CRAHs) and 4 perimeter CRAHs",
                "pdu_dedicated_space": "Excluded 100% from vertical prism above PDUs",
                "source": "M-101, A-602"
            }
        }
    }
    try:
        with open(recon_path, "w") as rf:
            json.dump(reconciliation, rf, indent=2)
        print(f"Wrote reconciliation log to {recon_path}")
    except Exception as e:
        print(f"Reconciliation log write skipped: {e}")


def main():
    default_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.ifc")
    out_path = sys.argv[1] if len(sys.argv) > 1 else default_out
    build_data_hall_model(out_path)


if __name__ == "__main__":
    main()
