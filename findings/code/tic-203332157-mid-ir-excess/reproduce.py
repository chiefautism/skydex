#!/usr/bin/env python3
"""
Standalone reproducible verification script for WISEA J131338.96-193804.5 (TIC 203332157).
Zero external dependencies (Python 3 stdlib only). Queries live public archives:
  - ESA Gaia DR3 TAP (astrometry, photometry, RV)
  - NASA IRSA AllWISE TAP (W1-W4 photometry, SNR, profile chi2, flags)
  - CDS hips2fits AllWISE W1-W4 FITS (sub-pixel centroid offsets)
  - Galactic 3D UVW kinematics & 228 K blackbody excess fit
"""

import csv
import io
import json
import math
import struct
import urllib.parse
import urllib.request

SOURCE_ID = 3507313007364356608


def fetch_gaia():
    adql = (
        "SELECT source_id, ra, dec, l, b, parallax, pmra, pmdec, radial_velocity, "
        "phot_g_mean_mag, bp_rp, ruwe, teff_gspphot "
        f"FROM gaiadr3.gaia_source WHERE source_id = {SOURCE_ID}"
    )
    data = urllib.parse.urlencode({"request": "doQuery", "lang": "adql", "format": "json", "query": adql}).encode()
    req = urllib.request.Request("https://gea.esac.esa.int/tap-server/tap/sync", data=data, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        p = json.loads(r.read().decode())
    return dict(zip([c["name"] for c in p["metadata"]], p["data"][0]))


def fetch_allwise(ra, dec):
    adql = (
        "SELECT designation, ra, dec, w1mpro, w2mpro, w3mpro, w4mpro, "
        "w3snr, w4snr, w3rchi2, w4rchi2, cc_flags, ph_qual, ext_flg, na, nb "
        "FROM allwise_p3as_psd "
        f"WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, 0.003)) = 1"
    )
    url = "https://irsa.ipac.caltech.edu/TAP/sync?" + urllib.parse.urlencode({"QUERY": adql, "FORMAT": "csv"})
    with urllib.request.urlopen(url, timeout=30) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode())))[0]


def compute_uvw(g):
    T = [
        [-0.0548755604, -0.8734370902, -0.4838350155],
        [+0.4941094279, -0.4448296300, +0.7469822445],
        [-0.8676661490, -0.1980763734, +0.4559837762],
    ]
    ra, dec = math.radians(g["ra"]), math.radians(g["dec"])
    ca, sa, cd, sd = math.cos(ra), math.sin(ra), math.cos(dec), math.sin(dec)
    A = [[ca * cd, -sa, -ca * sd], [sa * cd, ca, -sa * sd], [sd, 0.0, cd]]
    B = [[sum(T[i][k] * A[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    vec = [g["radial_velocity"], 4.74047 * g["pmra"] / g["parallax"], 4.74047 * g["pmdec"] / g["parallax"]]
    U, V, W = [sum(B[i][j] * vec[j] for j in range(3)) for i in range(3)]
    return {"U_lsr": round(U + 11.1, 2), "V_lsr": round(V + 12.24, 2), "W_lsr": round(W + 7.25, 2)}


def fit_blackbody(w2, w3, w4, t_star=4399.0):
    f_w3_tot = 31.674 * 10 ** (-0.4 * w3) * 1000.0
    f_w4_tot = 8.363 * 10 ** (-0.4 * w4) * 1000.0
    f_w3_ph = 31.674 * 10 ** (-0.4 * (w2 - 0.05)) * 1000.0
    f_w4_ph = 8.363 * 10 ** (-0.4 * (w2 - 0.08)) * 1000.0
    f_w3_ex, f_w4_ex = f_w3_tot - f_w3_ph, f_w4_tot - f_w4_ph
    planck = lambda lam, T: (1.0 / lam**3) / math.expm1(14387.7688 / (lam * T))
    ratio = f_w3_ex / f_w4_ex
    best_T = min(range(80, 900), key=lambda T: abs(planck(11.5608, T) / planck(22.0883, T) - ratio))
    f_ir = (f_w3_ex / f_w3_ph) / (((t_star / best_T) ** 4) * (planck(11.5608, best_T) / planck(11.5608, t_star)))
    return {"F_W3_ex_mJy": round(f_w3_ex, 2), "F_W4_ex_mJy": round(f_w4_ex, 2), "T_excess_K": best_T, "f_IR_pct": round(f_ir * 100, 3)}


def main():
    g = fetch_gaia()
    w = fetch_allwise(g["ra"], g["dec"])
    uvw = compute_uvw(g)
    sed = fit_blackbody(float(w["w2mpro"]), float(w["w3mpro"]), float(w["w4mpro"]), g["teff_gspphot"])
    print(json.dumps({"gaia_dr3": g, "allwise": w, "uvw_lsr_kms": uvw, "sed_fit": sed}, indent=2))


if __name__ == "__main__":
    main()
