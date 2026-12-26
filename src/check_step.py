"""Reopen all STEP solids and check dimensions and volume against shell integration."""
import csv
from math import isclose, pi, sin
import cadquery as cq
import generate as g


def area(part, offset):
    """Area of shell at normal offset from nominal grinder, excluding end faces."""
    def arc(radius, theta, centre_r, s):
        rho = radius + s * offset
        return rho * (theta * centre_r + s * rho * sin(theta))

    body = g.BODY_RADIUS + offset
    neck = g.NECK_RADIUS + offset
    if part == 'upper':
        c1, r1, c2, r2, theta = g.shoulder()
        return 2 * pi * (
            body * (g.SHOULDER_START - g.SEAM - g.GAP / 2)
            + arc(r1, theta, c1[0], +1)
            + arc(r2, theta, c2[0], -1)
            + neck * (g.UPPER_RIM - g.SHOULDER_END))
    return 2 * pi * (
        body * (g.SEAM - g.GAP / 2 - g.HEEL_RADIUS)
        + arc(g.HEEL_RADIUS, g.HEEL_END_ANGLE, g.BODY_RADIUS - g.HEEL_RADIUS, +1))


def integrated_volume(part, wall):
    # The radial surface elements are quadratic in offset, so Simpson is exact.
    d = g.CLEARANCE
    return wall / 6 * (area(part, d) + 4 * area(part, d + wall / 2) + area(part, d + wall))


def check():
    with (g.OUT / "parts.csv").open(newline="", encoding="utf-8") as f:
        csv_rows = list(csv.DictReader(f))
    assert len(csv_rows) == 2 * len(g.WALLS)
    for wall in g.WALLS:
        boxes = {}
        for part in ('lower', 'upper'):
            path = str(g.files(part, wall)) + ".step"
            model = cq.importers.importStep(path)
            assert len(model.vals()) == 1 and len(model.solids().vals()) == 1
            shape = model.val()
            assert shape.isValid()
            boxes[part] = b = shape.BoundingBox()
            expected_diameter = 2 * (g.BODY_RADIUS + g.CLEARANCE + wall)
            for diameter in (b.xlen, b.ylen):
                assert isclose(diameter, expected_diameter, abs_tol=1e-5)
            assert isclose(shape.Volume(), integrated_volume(part, wall), rel_tol=1e-8)
            row, = [r for r in csv_rows if r['part'] == part and float(r['wall_mm']) == wall]
            assert int(row['quantity_for_pair']) == 2
            for key, value in (('outer_diameter_mm', b.xlen),
                               ('z_min_mm', b.zmin), ('z_max_mm', b.zmax),
                               ('mass_g_each', shape.Volume() * g.DENSITY / 1000),
                               ('volume_cm3_each', shape.Volume() / 1000)):
                assert isclose(value, float(row[key]), abs_tol=0.000501), (key, value, row)
            print(f"{part} {wall:.1f} mm: valid solid, {shape.Volume()/1000:.5f} cm³")
        assert boxes['lower'].zmin > 0
        assert isclose(boxes['upper'].zmax, g.UPPER_RIM, abs_tol=1e-5)
        assert isclose(boxes['upper'].zmin - boxes['lower'].zmax, g.GAP, abs_tol=1e-5)


if __name__ == "__main__":
    check()
