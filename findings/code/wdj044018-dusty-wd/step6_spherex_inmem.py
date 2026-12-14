#!/usr/bin/env python3
"""
Step 6 (In-Memory): Extract 0.75 - 5.0 um SPHEREx DR1/QR3 spectrum of WISEA J044018.26-074457.4
ZERO FITS files written to disk — every cutout is parsed directly in RAM and discarded.
Saves only the tiny ~5 KB JSON spectrum onto /Volumes/T7 Shield/astronomy/dyson-swarm-hunt/.
"""
import concurrent.futures, json, math, os, re, time, urllib.request
import numpy as np

RUN_DIR = "/Volumes/T7 Shield/astronomy/dyson-swarm-hunt/runs/hunt_dr4_dusty_wd"
DATA_DIR = os.path.join(RUN_DIR, "data")
RA, DEC = 70.0761734, -7.7492523

with open(os.path.join(DATA_DIR, "spherex_J044018_obscore.json")) as f:
    obscore = json.load(f)

by_band = {}
for r in obscore:
    m = re.search(r"/(D[1-6])$", r["access_url"])
    b = m.group(1) if m else "D?"
    by_band.setdefault(b, []).append(r)

selected = []
for b in sorted(by_band):
    frames = by_band[b]
    frames.sort(key=lambda r: (0 if "spherex_dr1" in r["access_url"] else 1, float(r["t_min"])))
    step = max(1, len(frames) // 10)
    pick = frames[::step][:10]
    for p in pick:
        p["_band"] = b
        selected.append(p)
print(f"Selected {len(selected)} SPHEREx frames (10 per band D1-D6), streaming in RAM...", flush=True)

def parse_cutout_bytes(raw):
    pos = 0
    hdus = {}
    while pos < len(raw):
        hdr_bytes = b""
        while pos < len(raw):
            blk = raw[pos:pos+2880]
            pos += 2880
            hdr_bytes += blk
            if any(blk[i:i+8] == b"END     " for i in range(0, 2880, 80)):
                break
        cards = [hdr_bytes[i:i+80].decode("ascii", errors="ignore") for i in range(0, len(hdr_bytes), 80)]
        kv = {}
        for c in cards:
            if "=" in c[:10]:
                k = c[:8].strip()
                vp = c[10:]
                kv[k] = vp.split("'")[1].strip() if vp.lstrip().startswith("'") else vp.split("/")[0].strip()
        naxis = int(kv.get("NAXIS", 0))
        bitpix = int(kv.get("BITPIX", 8))
        dims = [int(kv.get(f"NAXIS{d}", 0)) for d in range(1, naxis+1)]
        pcount = int(kv.get("PCOUNT", 0))
        gcount = int(kv.get("GCOUNT", 1))
        prod = 1
        for d in dims:
            prod *= d
        nbytes = (abs(bitpix)//8) * gcount * (pcount + (prod if naxis else 0))
        padded = ((nbytes + 2879)//2880)*2880
        hdus[kv.get("EXTNAME", "PRIMARY")] = (kv, raw[pos:pos+nbytes])
        pos += padded

    if "IMAGE" not in hdus or "WCS-WAVE" not in hdus:
        return None
    kv_img, b_img = hdus["IMAGE"]
    nx, ny = int(kv_img["NAXIS1"]), int(kv_img["NAXIS2"])
    if nx < 11 or ny < 11:
        return None
    img = np.frombuffer(b_img, dtype=">f4").reshape(ny, nx).astype(np.float64)
    flags = np.frombuffer(hdus["FLAGS"][1], dtype=">i4").reshape(ny, nx)
    var = np.frombuffer(hdus["VARIANCE"][1], dtype=">f4").reshape(ny, nx).astype(np.float64)
    zodi = np.frombuffer(hdus["ZODI"][1], dtype=">f4").reshape(ny, nx).astype(np.float64)

    pc11 = float(kv_img.get("PC1_1", kv_img.get("CD1_1", 6.2/3600.0)))
    pc12 = float(kv_img.get("PC1_2", kv_img.get("CD1_2", 0.0)))
    pc21 = float(kv_img.get("PC2_1", kv_img.get("CD2_1", 0.0)))
    pc22 = float(kv_img.get("PC2_2", kv_img.get("CD2_2", 6.2/3600.0)))
    pix_sr = abs(pc11 * pc22 - pc12 * pc21) * (math.pi / 180.0) ** 2

    cx, cy = (nx - 1) / 2.0, (ny - 1) / 2.0
    x_det = (cx + 1.0 - float(kv_img["CRPIX1A"])) * float(kv_img.get("CDELT1A", 1.0)) + float(kv_img.get("CRVAL1A", 0.0))
    y_det = (cy + 1.0 - float(kv_img["CRPIX2A"])) * float(kv_img.get("CDELT2A", 1.0)) + float(kv_img.get("CRVAL2A", 0.0))

    _, b_wav = hdus["WCS-WAVE"]
    gx = np.frombuffer(b_wav[0:36], dtype=">i4").astype(np.float64)
    gy = np.frombuffer(b_wav[36:72], dtype=">i4").astype(np.float64)
    vals = np.frombuffer(b_wav[72:72+162*4], dtype=">f4").reshape(9, 9, 2)
    ix = int(np.clip(np.searchsorted(gx, x_det) - 1, 0, 7))
    iy = int(np.clip(np.searchsorted(gy, y_det) - 1, 0, 7))
    tx = np.clip((x_det - gx[ix]) / max(gx[ix+1] - gx[ix], 1e-9), 0.0, 1.0)
    ty = np.clip((y_det - gy[iy]) / max(gy[iy+1] - gy[iy], 1e-9), 0.0, 1.0)
    wave_um = float((1-tx)*(1-ty)*vals[iy, ix, 0] + tx*(1-ty)*vals[iy, ix+1, 0] +
                    (1-tx)*ty*vals[iy+1, ix, 0] + tx*ty*vals[iy+1, ix+1, 0])

    sub = img - zodi
    yy, xx = np.mgrid[0:ny, 0:nx]
    rr = np.hypot(xx - cx, yy - cy)
    good = np.isfinite(sub) & np.isfinite(var) & (var > 0) & ((flags & 0x0CFF) == 0)
    sky_mask = good & (rr >= 4.5) & (rr <= 8.5)
    ap_small = good & (rr <= 1.25)
    if sky_mask.sum() < 15 or ap_small.sum() < 4:
        return None
    sky = float(np.median(sub[sky_mask]))
    flux_mjy = float(np.sum(sub[ap_small] - sky) * pix_sr * 1e9)
    err_mjy = float(math.sqrt(np.sum(var[ap_small])) * pix_sr * 1e9)
    sky_mad = float(1.4826 * np.median(np.abs(sub[sky_mask] - sky)) * pix_sr * 1e9)
    err_tot = math.hypot(err_mjy, sky_mad * math.sqrt(ap_small.sum()))
    return {"wave_um": round(wave_um, 4), "flux_mjy": round(flux_mjy, 5), "err_mjy": round(err_tot, 5), "n_ap": int(ap_small.sum())}

def process_one(row):
    try:
        dl_txt = urllib.request.urlopen(
            urllib.request.Request(row["access_url"], headers={"User-Agent": "sky-search/1.0"}), timeout=25
        ).read().decode("utf-8", errors="replace")
        m = re.search(r"<TD>(https://irsa\.ipac\.caltech\.edu/ibe/data/spherex/[^<]+\.fits)</TD>", dl_txt)
        if not m:
            return None
        cut_url = f"{m.group(1)}?center={RA:.6f},{DEC:.6f}&size=2arcmin"
        raw = urllib.request.urlopen(
            urllib.request.Request(cut_url, headers={"User-Agent": "sky-search/1.0"}), timeout=35
        ).read()
        res = parse_cutout_bytes(raw)
        if res:
            res["obs_id"] = row["obs_id"]
            res["band"] = row["_band"]
        return res
    except Exception:
        return None

t0 = time.time()
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    for r in ex.map(process_one, selected):
        if r:
            results.append(r)

print(f"Extracted {len(results)} / {len(selected)} valid SPHEREx points in {time.time()-t0:.1f}s (0 bytes FITS on disk)\n")

c_cgs, h_cgs, k_cgs = 2.99792458e10, 6.62607015e-27, 1.380649e-16
def B_nu(lam_um, T):
    nu = c_cgs / (lam_um * 1e-4)
    x = h_cgs * nu / (k_cgs * T)
    return 0.0 if x > 500 else (2.0 * h_cgs * nu**3 / c_cgs**2) / (math.exp(x) - 1.0)

omega_wd = (0.1563e-3) / (B_nu(0.637, 8073.0) * 1e23)
omega_ir = (0.1589e-3) / (B_nu(4.603, 705.0) * 1e23)

edges = [0.75, 1.05, 1.35, 1.65, 2.00, 2.45, 3.00, 3.60, 4.10, 4.55, 5.05]
print("     Bin (um) |   N |    SPHEREx (mJy) |   SNR | WD_phot | WD+705K")
print("-" * 68)
binned = []
for a, b in zip(edges[:-1], edges[1:]):
    pts = [r for r in results if a <= r["wave_um"] < b and abs(r["flux_mjy"]) < 2.0]
    if not pts:
        continue
    fs = np.array([p["flux_mjy"] for p in pts])
    es = np.array([p["err_mjy"] for p in pts])
    if len(fs) >= 4:
        med = np.median(fs)
        mad = max(1.4826 * np.median(np.abs(fs - med)), 0.02)
        keep = np.abs(fs - med) < 3.0 * mad
        if keep.sum() >= 2:
            fs, es = fs[keep], es[keep]
    w = 1.0 / (es ** 2)
    f_w = float(np.sum(w * fs) / np.sum(w))
    e_w = float(1.0 / math.sqrt(np.sum(w)))
    lam_c = 0.5 * (a + b)
    f_wd = omega_wd * B_nu(lam_c, 8073.0) * 1e23 * 1e3
    f_tot = f_wd + omega_ir * B_nu(lam_c, 705.0) * 1e23 * 1e3
    snr = f_w / max(e_w, 1e-9)
    print(f"{a:5.2f} - {b:5.2f} | {len(fs):3d} | {f_w:+7.4f} ± {e_w:6.4f} | {snr:+5.1f} | {f_wd:7.4f} | {f_tot:7.4f}")
    binned.append({"lam_min": a, "lam_max": b, "lam_c": lam_c, "N": int(len(fs)), "flux_mjy": round(f_w, 4), "err_mjy": round(e_w, 4), "snr": round(snr, 2), "wd_phot": round(f_wd, 4), "wd_plus_705K": round(f_tot, 4)})

with open(os.path.join(RUN_DIR, "spherex_J044018_points.json"), "w") as f:
    json.dump(results, f, indent=2)
with open(os.path.join(RUN_DIR, "spherex_J044018_binned.json"), "w") as f:
    json.dump(binned, f, indent=2)
