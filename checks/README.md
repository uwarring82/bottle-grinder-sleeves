# Independent mesh checks

From the repository root, install NumPy, SciPy and trimesh, then run
`python tools/check_meshes.py`. Tested with NumPy 2.3.5, SciPy 1.17.0
and trimesh 5.2.6. The script regenerates [per-part checks](stl_parts.csv)
and [four-piece kit totals](stl_pairs.csv). Its separate nominal profile is
specific to the 75/51 mm design. Revise this test fixture when changing the
design. The script reads the STLs directly and uses the CAD volume report
in `models/parts.csv` for comparison.

- Each closed mesh must enclose positive volume with consistent orientation,
  one connected body and Euler characteristic zero. The test checks OD and
  axial limits (0.01 mm tolerance) and mesh volume (0.1% tolerance).
  Mass assumes 2.68 g/cm³. A kit comprises two lower and two upper sleeves
  at the same nominal thickness.
- The script casts 500 normals in each of 12 meridional sections per STL,
  away from the rims. Each normal from the nominal housing must cross the
  wall twice. Both the initial 0.6 mm offset and wall thickness are checked
  to within 0.03 mm. These sampled values are approximate. For example, the
  0.5 mm upper mesh yields a sampled minimum of 0.4964 mm due to faceting.
  Prefer STEP for supplier checks near a minimum thickness rule.
- The radial clearance bound uses every triangle. Projecting its vertices
  onto a shared radial unit vector underestimates the true radius throughout
  that triangle. The smallest projected vertex gap is corrected for possible
  inward deviation from the curved housing by subtracting an interpolation
  bound `M · (Δz)² / 8`, where `M` bounds the negative second derivative
  of the housing radius over that triangle's axial span. The projection
  angle varies by triangle. This gives a conservative radial clearance
  for the whole mesh, independent of the sampled normal gaps.
- The assumed housing widens monotonically toward the seam on both sides.
  As the upper sleeve moves up or the lower sleeve moves down, the housing
  radius under any given surface point can only decrease or stay constant.
  Therefore the seated clearance also covers straight coaxial insertion
  in reverse. This assumes the end features lie within the neck and base
  diameters and there is no intervening liner. The 1.5 mm axial seam is
  clear in the model.

These checks concern digital geometry only. Actual grinder dimensions,
coating condition, liner compression, grip torque, resistance to sliding,
manufacturing distortion, edge finishing and printability still need testing.
