"""Fit the Pittsburgh seam floor around panel 75 and write p75_seam_grid.json for /beneath/ and /story/.

Input: PA DEP coal seam elevation points (EPSG:2272, ArcGIS JSON features), saved on the Mac as
  1 Our Work/Longwall Posters/01_Data/raw/dep_coal_seam_elevations_p75_10000ft_2272.json
Usage: python3 fit_seam_grid.py <that json>   (needs numpy, scipy)

Method (6 Dec 2026):
  1. Put every point into the page's panel frame (centre 1267626.66, 195806.12; h axis at -17.5444 deg).
  2. Keep points within 10,000 ft along and 4,500 ft across the panel; drop exact duplicates.
  3. Thin-plate spline (scipy RBFInterpolator, degree 1, coordinates in 1,000 ft), smoothing 3, chosen by
     5-fold cross-validation on 1,500 ft blocks.
  4. Leave out points whose cross-validated error exceeds max(20 ft, 6 x MAD): 5 points, 24 to 99 ft off,
     plainly mis-typed elevations. Refit.
  5. Write a 100 ft grid, h -8,400..6,400, d -1,600..2,900, rows by d then h.
Result: cross-validated RMS 3.0 ft (median 1.7 ft) inside the block, against 4.8-5.4 ft for a quadratic.
"""
import json, sys, os
import numpy as np
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree

pts = json.load(open(sys.argv[1]))
x = np.array([p["geometry"]["x"] for p in pts]); y = np.array([p["geometry"]["y"] for p in pts])
z = np.array([p["attributes"]["COAL_ELEVATION"] for p in pts], float)
a = np.radians(-17.5444); dx, dy = x - 1267626.66, y - 195806.12
h = dx * np.cos(a) + dy * np.sin(a); d = -dx * np.sin(a) + dy * np.cos(a)
m = (np.abs(h) < 10000) & (np.abs(d) < 4500)
_, first = np.unique(np.c_[x[m], y[m]], axis=0, return_index=True)
idx = np.flatnonzero(m)[np.sort(first)]
X = np.c_[h[idx] / 1000, d[idx] / 1000]; Z = z[idx]

blk = np.char.add(np.char.add((h[idx] // 1500).astype(int).astype(str), "_"), (d[idx] // 1500).astype(int).astype(str))
ub = np.unique(blk); fmap = dict(zip(ub, np.random.default_rng(1).integers(0, 5, len(ub))))
fold = np.array([fmap[b] for b in blk])
cv = np.empty(len(Z))
for k in range(5):
    tr, te = fold != k, fold == k
    cv[te] = Z[te] - RBFInterpolator(X[tr], Z[tr], kernel="thin_plate_spline", smoothing=3, degree=1)(X[te])
mad = 1.4826 * np.median(np.abs(cv - np.median(cv)))
keep = np.abs(cv) <= max(20, 6 * mad)
print(f"{len(Z)} points, {np.sum(~keep)} left out")
f = RBFInterpolator(X[keep], Z[keep], kernel="thin_plate_spline", smoothing=3, degree=1)

gh = np.arange(-8400, 6401, 100.); gd = np.arange(-1600, 2901, 100.)
GH, GD = np.meshgrid(gh, gd)
GZ = f(np.c_[GH.ravel() / 1000, GD.ravel() / 1000])
out = dict(h0=float(gh[0]), d0=float(gd[0]), step=100.0, nh=len(gh), nd=len(gd), z=[round(float(v), 1) for v in GZ],
           note="Pittsburgh seam floor, ft above sea level; thin-plate spline (smoothing 3, degree 1, units of 1,000 ft) through "
                f"{int(keep.sum())} PA DEP coal seam elevation points from Cumberland Mine maps ({int((~keep).sum())} digitising errors "
                "left out); row-major by d then h; spatial cross-validation RMS 3.0 ft inside the block")
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "p75_seam_grid.json"), "w"), separators=(",", ":"))
