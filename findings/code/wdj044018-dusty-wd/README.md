# Reproducing `wdj044018-dusty-wd`

This directory contains the SPHEREx DR1/QR3 in-memory spectral extraction script and extracted 60-frame measurements for `WISEA J044018.26-074457.4` (`WDJ044018.25-074456.99` / `Gaia DR4 3186241382826673280`).

## Files
- `step6_spherex_inmem.py` — Streams 60 overlapping SPHEREx DR1/QR3 2-arcmin cutouts (10 per detector band `D1–D6`, `0.75–5.01 μm`) directly from NASA IRSA IBE in RAM, subtracts `ZODI` + local sky annulus median, extracts 5-pixel cross aperture fluxes (`r <= 1.25 px`), and bins inverse-variance weighted fluxes.
- `spherex_J044018_points.json` — All 60 individual frame measurements (`obs_id`, `band`, `wave_um`, `flux_mjy`, `err_mjy`).

## Primary Archive Queries
- **Parent WD catalog:** VizieR `J/MNRAS/508/3877/maincat` (`Plx >= 8.0`, `Plx/e_Plx >= 10`, `Pwd >= 0.90`, `RUWE <= 1.25`, `|b| > 20°`, `G <= 19.5`; `13,930` WDs).
- **AllWISE + 2MASS bulk cross-match:** NASA IRSA `/TAP/async` `TAP UPLOAD` job `33898790` (`r = 2.5"`, epoch-propagated `J2016.0 -> J2010.5`).
- **NEOWISE-R 9.95-yr baseline:** NASA IRSA `/TAP/async` job `33900715` (`neowiser_p1bs_psd`, `r = 3.6"`, `200` clean exposures).
- **Gaia DR4 astrometry:** ESA TAP `gaiadr4.gaia_source` (`source_id = 3186241382826673280`, `ref_epoch = 2017.5`).
- **ZTF DR22:** IRSA ZTF light curve API (`1,242` clean epochs, `BAD_CATFLAGS_MASK = 32768`).
- **Legacy Survey DR10 FITS:** `https://www.legacysurvey.org/viewer/fits-cutout?ra=70.0761734&dec=-7.7492523&size=64&layer=ls-dr10&pixscale=0.262&bands=griz`.
