---
id: tic-203332157-mid-ir-excess
name: WISEA J131338.96-193804.5 (TIC 203332157)
short_description: "Kinematically old, quiet K6V star at 105 pc with 228 K mid-IR excess (1.4% L_*)"
claim: >-
  Candidate extreme circumstellar mid-infrared excess (~228 K, f_IR ~ 1.40%) around an
  isolated, kinematically old, magnetically quiet single K6V dwarf at 105.4 pc with
  co-spatial 12 and 22 micron point-source emission.
claim_type: new discovery
kind: star-ir-excess
moving: false

discoverer: "@chiefautism (with AI assistance: Antigravity / Gemini)"
discovered_date: "2026-12-13"

viewer: data-plot

images:
  cutout: "findings/assets/tic-203332157-mid-ir-excess/ls_dr10.jpg"
  cutout_label: "DESI Legacy Survey DR10 · optical (33.5\" FOV, N up, E left)"
  cutouts:
    - src: "findings/assets/tic-203332157-mid-ir-excess/ls_dr10.jpg"
      label: "DESI Legacy Survey DR10 · optical (33.5\" FOV, N up, E left)"
    - src: "findings/assets/tic-203332157-mid-ir-excess/allwise_W3.jpg"
      label: "AllWISE W3 · 12 um, 50.7 sigma (90\" FOV, centroid shift 0.32\")"
    - src: "findings/assets/tic-203332157-mid-ir-excess/allwise_W4.jpg"
      label: "AllWISE W4 · 22 um, 21.7 sigma (90\" FOV, centroid shift 0.22\")"
  fov_arcsec: 90
  survey: legacy
  blink_surveys: ["legacy", "unwise"]
  scale_label: "90\" AllWISE / 33.5\" Legacy DR10"

coords:
  ra_deg: 198.412502
  dec_deg: -19.634674
  epoch_mjd: 57388.0

identifiers:
  gaia_dr3: "3507313007364356608"
  tic: "203332157"
  allwise: "J131338.96-193804.5"
  twomass: "13133890-1938042"
  ucac4: "352-065533"

summary_rows:
  - label: distance
    value: "105.43 pc"
    dim: "Gaia DR3 plx 9.485 mas"
  - label: W3 / W4 SNR
    value: "50.7σ / 21.7σ"
    dim: "w3rchi2=1.004, w4rchi2=1.137"
  - label: excess temp
    value: "~228 K"
    dim: "f_IR = 1.40% L_*"
  - label: W4-W1 shift
    value: "0.22\""
    dim: "W3-W1 shift 0.32\""
  - label: LSR velocity
    value: "65.65 km/s"
    dim: "old field K6V, RUWE 1.13"
  - label: TESS S64 RMS
    value: "776 ppm"
    dim: "30-min binned, 24.8 d flat"

viewer_data:
  plot:
    mode: spectrum
    x_label: "Wavelength (microns)"
    y_label: "Flux Density F_nu (mJy)"
    x_log: true
    series:
      - label: "Measured 2MASS + AllWISE"
        color: "#e05a2b"
        points:
          - [1.235, 90.26]
          - [1.662, 103.52]
          - [2.159, 77.12]
          - [3.3526, 37.76]
          - [4.6028, 21.29]
          - [11.5608, 15.29]
          - [22.0883, 23.90]
      - label: "Expected K6V Photosphere"
        color: "#4a90d9"
        points:
          - [3.3526, 37.76]
          - [4.6028, 21.29]
          - [11.5608, 4.11]
          - [22.0883, 1.12]

reproduce:
  command: "python3 findings/code/tic-203332157-mid-ir-excess/reproduce.py"
  files:
    - path: findings/code/tic-203332157-mid-ir-excess/reproduce.py
      label: "Standalone Gaia DR3 / AllWISE / UVW / blackbody verification script"
  repo: null
  data_inputs: "Public ESA Gaia DR3 TAP, NASA IRSA AllWISE TAP, CDS hips2fits AllWISE W1-W4 FITS, MAST TESS Sector 64 2-min light curve"

credit:
  observed_by: "ESA Gaia, NASA WISE/AllWISE, 2MASS, NASA TESS, DESI Legacy Imaging Surveys"
  measured_by: "@chiefautism with AI assistance (Antigravity / Gemini)"
  found_by: "@chiefautism with AI assistance (Antigravity / Gemini)"

data:
  survey: "AllWISE, Gaia DR3, 2MASS, TESS Sector 64, DESI Legacy Survey DR10"
  release: "Public archival releases (Gaia DR3, AllWISE, 2MASS PSC, MAST TESS S64 SPOC, LS DR10)"
  usage_rules: "All supporting archives are public and non-embargoed."

known_check:
  date: "2026-12-13"
  sources:
    - "macrogrants/skydex repository (full grep on IDs and coordinates)"
    - "ESA Gaia DR3 TAP (15\" cone)"
    - "NASA IRSA AllWISE TAP (15\" cone)"
    - "2MASS PSC (VizieR II/246/out, 15\" cone)"
    - "MAST TIC v8 (TIC 203332157)"
    - "AAVSO VSX (VizieR B/vsx/vsx, 15\" cone)"
    - "FIRST 1.4 GHz radio (VizieR VIII/92/first14, 15\" cone)"
    - "NVSS 1.4 GHz radio (VizieR VIII/65/nvss, 20\" cone)"
    - "eROSITA eRASS1 X-ray (VizieR J/A+A/682/A34, 20\" cone)"
    - "GALEX AIS UV (VizieR II/335/galex_ais, 20\" cone)"
    - "Cotten & Song 2016 debris-disk catalog (VizieR J/ApJS/225/15, 20\" cone)"
    - "Web and arXiv search across all 5 catalog aliases"
  result: "Not found as a known debris disk, YSO, variable star, X-ray/UV/radio source, or prior Skydex entry."

reported_to: "not yet"
---

## Evidence

* **Blind known-object recovery:** Discovered in an all-sky high-Galactic-latitude (`|b| > 30 deg`, ~20,626 sq deg) IRSA AllWISE Async TAP x ESA Gaia DR3 warm-excess sweep (`W2 - W3 >= 0.85`, `cc_flags = '0000'`, `ext_flg = 0`, `w1/w2/w3snr >= 10`, `RUWE < 1.25`, `d <= 250 pc`). Without prior hints, the identical pipeline recovered known extreme warm-excess benchmarks and recent Skydex entries (`BD+20 307`, `TYC 8830-410-1`, `IRAS F15452-0120`, `Hestia-1`, and `ELG-4`).
* **Clean, point-like 12 and 22 micron excess:** Pure stellar photosphere from optical through 4.6 um (`K - W1 = +0.057`, `W1 - W2 = +0.018`), followed by a `50.7 sigma` W3 excess (`W2 - W3 = +1.476`, `+11.18 mJy` above photosphere) and `21.7 sigma` W4 excess (`W3 - W4 = +1.931`, `+22.78 mJy` above photosphere, `21.4x` stellar photosphere). AllWISE PSF profile fits are clean single point sources (`w3rchi2 = 1.004`, `w4rchi2 = 1.137`, `na = 0`, `nb = 1`, `ph_qual = AAAA`).
* **Sub-arcsecond W3/W4 co-spatiality:** Flux-weighted centroiding on `CDS/P/allWISE/W1..W4` FITS cutouts centered on the epoch-2010.5 Gaia position gives `W3 - W1 = 0.32"` (`1/20` of W3 PSF) and `W4 - W1 = 0.22"` (`1/55` of W4 PSF). The epoch-propagated Gaia DR3 (`J2016.0` -> `2010.5`) to AllWISE catalog offset is `0.088"`.
* **Four independent proofs of old stellar age (ruling out YSO / Sco-Cen):**
  1. **3D Galactic kinematics:** `(U, V, W)_LSR = (+64.66, +7.32, +8.65) km/s` (`V_tot_LSR = 65.65 km/s`), opposite in proper motion to Sco-Cen (`pmra = +81.03 mas/yr`) and incompatible with <100 Myr moving groups.
  2. **TESS Sector 64 2-minute light curve (`17,386` clean cadences over `24.82 d`):** Photometrically flat (`30-min RMS = 775.9 ppm`, min/max relative flux `0.9977..1.0031`, strongest periodic semi-amplitude `0.033%`), with zero flares or spot modulation.
  3. **X-ray & UV quiet:** Zero detections in eROSITA eRASS1 (`20"`) and GALEX AIS (`20"`).
  4. **Main-sequence position:** `M_G = 7.39` at `BP - RP = 1.587` (`Delta M_G = -0.02 mag` on the empirical main sequence).
* **Contamination & radio checks:** Zero Gaia DR3 neighbors within `15"`, TESS contamination ratio `0.0034`, symmetric PSF-subtracted DESI Legacy Survey DR10 residual, and zero radio detections in FIRST (`15"`) or NVSS (`20"`).

## Measured

| Quantity | Value | Source |
| :--- | :--- | :--- |
| RA, Dec (ICRS, J2016.0) | `198.412502 deg`, `-19.634674 deg` | Gaia DR3 |
| Parallax / Proper Motion | `9.4853 mas` / `+81.032, -40.827 mas/yr` | Gaia DR3 |
| Radial Velocity | `+28.959 km/s` | Gaia DR3 |
| `G`, `BP - RP`, `RUWE` | `12.506`, `1.587`, `1.129` | Gaia DR3 |
| 2MASS `J`, `H`, `K` | `10.619 ± 0.023`, `9.989 ± 0.023`, `9.842 ± 0.023` | 2MASS (`AAA`, `000`) |
| AllWISE `W1`, `W2` | `9.785 ± 0.022`, `9.767 ± 0.021` | AllWISE (`AAAA`, `0000`) |
| AllWISE `W3`, `W4` | `8.291 ± 0.021` (`50.7σ`), `6.360 ± 0.050` (`21.7σ`) | AllWISE (`w3rchi2=1.004`, `w4rchi2=1.137`) |
| FITS Centroid Shift (`W3-W1`, `W4-W1`) | `0.32"`, `0.22"` | CDS `hips2fits` AllWISE FITS |
| TESS S64 2-min `30-min RMS` / max semi-amp | `775.9 ppm` / `0.033%` | MAST TESS Sector 64 (`17,386` cadences) |

## Inferred

* **Host star:** Single, kinematically old field K6V dwarf (`d = 105.43 pc`, `Teff ~ 4238-4399 K`, `M ~ 0.663 M_sun`, `R ~ 0.662 R_sun`, `L ~ 0.127 L_sun`, `logg ~ 4.62`, MAST TIC v8).
* **Mid-IR excess blackbody model:** Single-temperature blackbody fit to `F_W3_ex = 11.18 mJy` and `F_W4_ex = 22.78 mJy` gives **`T_excess ~ 228 K`** and fractional luminosity **`f_IR = L_IR / L_* ~ 1.40%`** (assuming isotropic blackbody re-radiation).
* **Background galaxy chance alignment:** Using conservative 24 um extragalactic counts `N(>22 mJy) ~ 3 deg^-2` (Papovich et al. 2004), the Poisson chance-alignment probability is `P_chance ~ 7.3e-7` (~1 in 1.38 million per star within `r = 1.0"`, or ~1 in 5.5 million within `r = 0.5"`).

## Confidence

High confidence that the mid-infrared excess is a genuine astrophysical signal co-spatial with `TIC 203332157` (`50.7σ` in W3, `21.7σ` in W4, sub-arcsecond W3/W4-W1 FITS centroids, clean PSF chi2). Physical nature remains **candidate / unconfirmed** pending high-resolution mid-IR imaging or spectroscopy.

## Left out

* TESS Sector 64 cadences with `QUALITY != 0` were excluded (`17,386` clean 2-min cadences retained).
* Synchronous IRSA TAP query to `neowiser_p1bs_psd` timed out; 10-year NEOWISE-R variability is left for follow-up.
* Synchronous CDS SIMBAD TAP timed out during the run; prior-art checks were completed via VizieR CfA, MAST TIC, arXiv, web search, and full `macrogrants/skydex` repository grep.

## Open questions

* **Primary natural hypothesis:** An extreme warm-to-cool debris disk generated by a rare giant planetesimal collision around a multi-Gyr K6V dwarf (analogous to `BD+20 307` or `ELG-4`).
* **Ultra-rare optically invisible background interloper:** A dusty sub-mm galaxy / Hot DOG (`r > 23`) aligned within `< 0.5"` behind the saturated K-dwarf core cannot be fully excluded without JWST/MIRI, ALMA, or mid-IR spectroscopy (checking for 10 um silicate emission).
* **Immediate archival follow-ups:** Async NEOWISE-R 10-year light curve, live SIMBAD check, and SPHEREx spectroscopy if covered.

## Reproduce

Run the zero-dependency Python 3 verification script (queries live ESA Gaia DR3 and NASA IRSA AllWISE TAP endpoints and recomputes UVW kinematics and the 228 K blackbody fit):

```bash
python3 findings/code/tic-203332157-mid-ir-excess/reproduce.py
```

## Corrections

* 2026-12-13: Initial submission.
* 2026-12-13: Added explicit primary `images.cutout` and `series.label` fields so cutouts and SED legend render cleanly on the card.
