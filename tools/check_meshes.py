"""Independent STL checks for the nominal 75/51 mm design. All lengths in mm.

Run 'python tools/check_meshes.py' at the repository root. This is a fixed
reference for this revision, independent of CadQuery. Update the reference
when changing the host dimensions or seam. Requires NumPy, SciPy and trimesh.
"""
import csv
from pathlib import Path

import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parents[1]
DENSITY = 2.68  # g/cm³, full-density AlSi10Mg assumption
AZIMUTHS = np.deg2rad([1.13, 17.68, 61.72, 84.29, 101.91, 156.08,
                      180.41, 211.34, 235.77, 269.25, 318.88, 350.31])


def require(ok, message):
    if not ok:
        raise ValueError(message)


def host(z):
    """Assumed bare grinder radius and derivative at axial position z.

    Single heel arc and two tangent shoulder arcs meeting at (z,r)=(140,28.5).
    No measurement of the actual grinder or its coating is implied.
    """
    r = np.where(z < 148., 37.5, 25.5)
    gradient = np.zeros_like(z, dtype=float)
    for mask, z0, r0, radius, sign in [
        (z < 11., 11., 26.5, 11., 1),
        ((116. < z) & (z <= 140.), 116., 1., 36.5, 1),
        ((140. < z) & (z < 148.), 148., 113/3, 73/6, -1),
    ]:
        dz = z[mask] - z0
        dx = sign * np.sqrt(radius**2 - dz**2)
        r[mask] = r0 + dx
        gradient[mask] = -dz / dx
    return r, gradient


def radial_margin(mesh, upper):
    """Conservative lower bound on radial clearance over every triangle.

    For a triangle, project x,y on one common radial unit vector. The
    projection is affine and never larger than the true cylindrical radius.
    Correct the vertex gaps for concavity of host r(z) using M*(Δz)^2/8,
    where r'' >= -M on the triangle's z-range. This is the interpolation
    error bound from Jensen's inequality for r(z)+M*z²/2 and the variance
    bound for a variable supported on a finite interval. On either half,
    the host radius can only decrease as the sleeve moves away from the seam.
    Thus the seated position is the limiting case for straight axial fitting.
    """
    xy, z = mesh.triangles[:, :, :2], mesh.triangles[:, :, 2]
    direction = xy.mean(axis=1)
    direction /= np.linalg.norm(direction, axis=1)[:, None]
    projection = np.einsum("ijk,ik->ij", xy, direction)
    lo, hi = z.min(axis=1), z.max(axis=1)
    if upper:
        require(lo.min() >= 83.24 and hi.max() <= 198.01, "upper outside host range")
        # Only the shoulder's first arc is concave, |r''| <= 36.5² / 27.5³.
        M = np.where((hi > 116.) & (lo < 140.), 36.5**2 / 27.5**3, 0.)
    else:
        require(lo.min() > 0. and hi.max() <= 81.76, "lower outside host range")
        # Most negative r'' on the heel is always at the lowest z.
        M = np.zeros_like(lo)
        h = lo < 11.
        M[h] = 121. / (121. - (lo[h]-11.)**2)**1.5
    gap = (projection - host(z)[0]).min(axis=1) - M * (hi-lo)**2 / 8.
    return gap.min()


def normal_samples(mesh, upper):
    """Intersect nominal host normals with tessellated sections, away from rims."""
    z = np.linspace(83.31, 197.94, 500) if upper else np.linspace(3.16, 81.69, 500)
    r, slope = host(z)
    norm = np.hypot(1., slope)
    distances = []
    for angle in AZIMUTHS:
        c, s = np.cos(angle), np.sin(angle)
        lines = trimesh.intersections.mesh_plane(mesh, [-s, c, 0], np.zeros(3))
        radius = lines[:, :, 0] * c + lines[:, :, 1] * s
        keep = radius[:, 0] > 0.
        dr = radius[keep, :] - r[:, None, None]
        dz = lines[keep, :, 2] - z[:, None, None]
        # Change basis to tangent and normal, then linearly interpolate each
        # segment crossing the host normal in the positive radial half-plane.
        along = dz + slope[:, None, None] * dr
        across = (dr - slope[:, None, None] * dz) / norm[:, None, None]
        i, j = np.nonzero((along[:, :, 0] < 0.) != (along[:, :, 1] < 0.))
        require(np.all(np.bincount(i, minlength=len(z)) == 2),
                "a sampled host normal did not intersect exactly twice")
        a, b = along[i, j].T
        x, y = across[i, j].T
        distances.append(np.sort(((a*y - b*x)/(a-b)).reshape(-1, 2), axis=1))
    hits = np.vstack(distances)
    return hits[:, 0], hits[:, 1] - hits[:, 0]


def check_part(file, reference):
    mesh = trimesh.load_mesh(file)
    upper = reference['part'] == 'upper'
    t = float(reference['wall_mm'])
    require(mesh.is_volume and mesh.body_count == 1 and mesh.euler_number == 0,
            f"{file.name}: expected one watertight, oriented, positive-volume sleeve")
    zmin, zmax = mesh.bounds[:, 2]
    od = 2*np.linalg.norm(mesh.vertices[:, :2], axis=1).max()
    expected = ((83.25, 198.) if upper else
                (11. - (11.6 + t)*np.sin(np.deg2rad(46.)), 81.75))
    require(np.max(np.abs([zmin - expected[0], zmax - expected[1],
                           od - (76.2 + 2*t)])) < .01, f"{file.name}: dimensions")
    margin = radial_margin(mesh, upper)
    require(margin > 0., f"{file.name}: axial insertion not verified")
    gap, wall = normal_samples(mesh, upper)
    require(np.max(abs(wall - t)) < .03, f"{file.name}: sampled wall out of range")
    require(np.max(abs(gap - .6)) < .03, f"{file.name}: sampled offset out of range")
    volume = mesh.volume / 1000.
    change = 100. * (volume / float(reference['volume_cm3_each']) - 1.)
    require(abs(change) < .1, f"{file.name}: volume differs from CAD by >= 0.1%")
    return [reference['part'], t, 2, len(mesh.faces), f'{od:.3f}', f'{zmin:.3f}',
            f'{zmax:.3f}', f'{volume:.5f}', f'{volume*DENSITY:.3f}', f'{change:.4f}',
            f'{margin:.4f}', len(wall), f'{gap.min():.4f}', f'{gap.max():.4f}',
            f'{wall.min():.4f}', f'{wall.max():.4f}', 'PASS'], volume


def main():
    directory = ROOT / 'models'
    with (directory / 'parts.csv').open(encoding='utf-8') as stream:
        refs = {(r['part'], r['wall_mm']): r for r in csv.DictReader(stream)}
    out = ROOT / 'checks'
    out.mkdir(exist_ok=True)
    parts, pairs = [], []
    for t in ('0.5', '0.8', '1.0'):
        volumes = []
        for part in ('lower', 'upper'):
            file = directory / f'{t}mm' / f'{part}-{t}mm.stl'
            row, volume = check_part(file, refs[part, t])
            parts.append(row)
            volumes.append(volume)
        total = 2 * sum(volumes)
        pairs.append([t, 2, 2, f'{total:.4f}', f'{total*DENSITY:.2f}', 'PASS'])
        print(f'{t} mm, two mills: {total:.2f} cm³, {total*DENSITY:.2f} g, PASS')
    for name, headings, data in [
        ('stl_parts', 'part wall_mm quantity_for_pair triangles od_mm z_min_mm z_max_mm '
         'stl_cm3_each mass_g_each stl_vs_cad_pct radial_clearance_bound_mm '
         'normal_samples sampled_gap_min_mm sampled_gap_max_mm '
         'sampled_wall_min_mm sampled_wall_max_mm checks', parts),
        ('stl_pairs', 'wall_mm n_lower n_upper stl_cm3_pair mass_g_pair checks', pairs),
    ]:
        with (out / (name + '.csv')).open('w', newline='', encoding='utf-8') as stream:
            writer = csv.writer(stream, lineterminator='\n')
            writer.writerow(headings.split())
            writer.writerows(data)


if __name__ == '__main__':
    main()
