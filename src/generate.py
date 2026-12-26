"""Generate the revolved, open-ended retrofit sleeves. Dimensions are in mm.
Run from the repository root with: python src/generate.py
No geometry files from the original manufacturer are used.
"""
from pathlib import Path
from math import atan2, cos, sin, radians, pi
import csv
import cadquery as cq

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'models'

# Nominal drawing dimensions. The axial locations below are estimates.
BODY_RADIUS, NECK_RADIUS = 37.5, 25.5
SHOULDER_START, SHOULDER_END = 116.0, 148.0
SHOULDER_SHARE = 0.75
HEEL_RADIUS = 11.0
HEEL_END_ANGLE = radians(46.0)
UPPER_RIM = 198.0
SEAM = 82.5
GAP = 1.5
CLEARANCE = 0.6
WALLS = (0.8, 0.5, 1.0)
DENSITY = 2.68  # g/cm3 for AlSi10Mg, estimate for full density


def point(center, radius, angle):
    return center[0] + radius * cos(angle), center[1] + radius * sin(angle)


def shoulder():
    """Two tangent circles. The offset increases the first radius and
    decreases the second, retaining the same circle centres and tangents.
    """
    dz = SHOULDER_END - SHOULDER_START
    dr = BODY_RADIUS - NECK_RADIUS
    assert dz > 0 and dr > 0 and 0 < SHOULDER_SHARE < 1
    total_radius = (dz**2 + dr**2) / (2 * dr)
    angle = 2 * atan2(dr, dz)
    first = total_radius * SHOULDER_SHARE
    second = total_radius - first
    return ((BODY_RADIUS - first, SHOULDER_START), first,
            (NECK_RADIUS + second, SHOULDER_END), second, angle)


def upper_profile(wall):
    c1, r1, c2, r2, a = shoulder()
    i, o = CLEARANCE, CLEARANCE + wall
    assert 0 < i < o < r2 and 0 < a < pi / 2
    z = SEAM + GAP / 2
    return (cq.Workplane("XZ")
            .moveTo(BODY_RADIUS + i, z).lineTo(BODY_RADIUS + o, z)
            .lineTo(BODY_RADIUS + o, SHOULDER_START)
            .threePointArc(point(c1, r1 + o, a/2), point(c1, r1 + o, a))
            .threePointArc(point(c2, r2 - o, pi + a/2), (NECK_RADIUS + o, SHOULDER_END))
            .lineTo(NECK_RADIUS + o, UPPER_RIM).lineTo(NECK_RADIUS + i, UPPER_RIM)
            .lineTo(NECK_RADIUS + i, SHOULDER_END)
            .threePointArc(point(c2, r2 - i, pi + a/2), point(c2, r2 - i, pi + a))
            .threePointArc(point(c1, r1 + i, a/2), (BODY_RADIUS + i, SHOULDER_START))
            .close())


def lower_profile(wall):
    c = (BODY_RADIUS - HEEL_RADIUS, HEEL_RADIUS)
    a = -HEEL_END_ANGLE
    ri, ro = HEEL_RADIUS + CLEARANCE, HEEL_RADIUS + CLEARANCE + wall
    assert point(c, ro, a)[1] > 0
    z = SEAM - GAP / 2
    return (cq.Workplane("XZ")
            .moveTo(BODY_RADIUS + CLEARANCE, z)
            .lineTo(BODY_RADIUS + CLEARANCE, HEEL_RADIUS)
            .threePointArc(point(c, ri, a/2), point(c, ri, a))
            .lineTo(*point(c, ro, a))
            .threePointArc(point(c, ro, a/2), (c[0] + ro, HEEL_RADIUS))
            .lineTo(c[0] + ro, z)
            .close())


def solid(part, wall):
    profile = {"upper": upper_profile, "lower": lower_profile}[part](wall)
    body = profile.revolve(360.0, (0, 0), (0, 1)).val()
    assert body.isValid() and len(body.Solids()) == 1
    return body


def files(part, wall):
    return OUT / f"{wall:.1f}mm" / f"{part}-{wall:.1f}mm"


def generate():
    rows = []
    for wall in WALLS:
        for part in ("upper", "lower"):
            body = solid(part, wall)
            base = files(part, wall)
            base.parent.mkdir(parents=True, exist_ok=True)
            bbox = body.BoundingBox()  # before STL tessellation adds deflection bounds
            body.exportStep(str(base) + ".step")
            body.exportStl(str(base) + ".stl", tolerance=0.015,
                           angularTolerance=0.06, relative=False)
            volume = body.Volume() / 1000
            rows.append([part, wall, 2, round(bbox.xlen, 3), round(bbox.zmin, 3),
                         round(bbox.zmax, 3), round(volume, 5), round(volume * DENSITY, 3)])
            print(*rows[-1], flush=True)
    with (OUT / "parts.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["part", "wall_mm", "quantity_for_pair", "outer_diameter_mm",
                         "z_min_mm", "z_max_mm", "volume_cm3_each", "mass_g_each"])
        writer.writerows(sorted(rows, key=lambda x: (x[1], x[0])))


if __name__ == "__main__":
    generate()
