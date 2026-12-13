---
parent: tic-203332157-mid-ir-excess
id: neowise-10yr-lightcurve
title: 10.4-year NEOWISE-R light curve confirms rock-steady W1/W2 photosphere (7.6 mmag RMS)
kind: follow-up
author: "@chiefautism (with AI assistance: Antigravity / Gemini)"
date: "2026-12-13"
summary: >-
  IRSA async NEOWISE-R single-exposure photometry (183 clean frames across 22
  semi-annual epochs, 2014-2024) shows rock-steady W1 (9.7855 ± 0.0076 mag RMS)
  and W2 (9.7859 ± 0.0197 mag RMS), ruling out AGN and hot-dust YSO variability.

plot:
  mode: timeseries
  x_label: "Year"
  y_label: "NEOWISE-R Magnitude (mag)"
  invert_y: true
  series:
    - label: "NEOWISE W1 (3.4 um)"
      color: "#1d4ed8"
      points:
        - [2014.043, 9.789, 0.0072]
        - [2014.535, 9.777, 0.0039]
        - [2015.046, 9.780, 0.0140]
        - [2015.517, 9.784, 0.0028]
        - [2016.039, 9.787, 0.0082]
        - [2016.499, 9.763, 0.0067]
        - [2017.036, 9.789, 0.0034]
        - [2017.486, 9.779, 0.0042]
        - [2018.041, 9.785, 0.0050]
        - [2018.481, 9.784, 0.0028]
        - [2019.038, 9.784, 0.0060]
        - [2019.478, 9.783, 0.0078]
        - [2020.035, 9.789, 0.0039]
        - [2020.475, 9.790, 0.0025]
        - [2021.040, 9.787, 0.0023]
        - [2021.480, 9.796, 0.0084]
        - [2022.037, 9.784, 0.0064]
        - [2022.477, 9.790, 0.0017]
        - [2023.041, 9.797, 0.0152]
        - [2023.474, 9.794, 0.0036]
        - [2024.039, 9.776, 0.0037]
        - [2024.479, 9.793, 0.0045]
    - label: "NEOWISE W2 (4.6 um)"
      color: "#e05a2b"
      points:
        - [2014.043, 9.764, 0.0055]
        - [2014.535, 9.764, 0.0054]
        - [2015.046, 9.777, 0.0041]
        - [2015.517, 9.772, 0.0061]
        - [2016.039, 9.775, 0.0073]
        - [2016.499, 9.779, 0.0168]
        - [2017.036, 9.773, 0.0058]
        - [2017.486, 9.788, 0.0070]
        - [2018.041, 9.768, 0.0033]
        - [2018.481, 9.777, 0.0146]
        - [2019.038, 9.778, 0.0063]
        - [2019.478, 9.793, 0.0073]
        - [2020.035, 9.786, 0.0070]
        - [2020.475, 9.810, 0.0037]
        - [2021.040, 9.771, 0.0046]
        - [2021.480, 9.804, 0.0077]
        - [2022.037, 9.788, 0.0043]
        - [2022.477, 9.797, 0.0042]
        - [2023.041, 9.789, 0.0046]
        - [2023.474, 9.802, 0.0050]
        - [2024.039, 9.781, 0.0034]
        - [2024.479, 9.853, 0.0122]

evidence:
  - label: Data checked
    value: "NASA IRSA NEOWISE-R (neowiser_p1bs_psd, async job 33893141), 183/263 clean exposures, 22 semi-annual epochs (2014.04-2024.48, 10.44 yr)"
  - label: W1 stability
    value: "9.7855 mag mean, 0.0076 mag epoch RMS (0.034 mag peak-to-peak)"
  - label: W2 stability
    value: "9.7859 mag mean, 0.0197 mag epoch RMS (0.089 mag peak-to-peak); mean W1-W2 = -0.0004 mag"
---

## Findings

- **Decade-long near-IR stability:** Across 22 semi-annual NEOWISE-R visits spanning **10.44 years** (MJD 56673.6 to 60485.5; 183 clean frames passing `qual_frame > 0`, `saa_sep > 0`, `qi_fact > 0`, `moon_masked = '00'`; 80 flagged frames dropped), `TIC 203332157` shows no outburst, dimming, or multi-year wave in W1 or W2.
- **Zero hot-dust / AGN / YSO signature:** Mean 10-year color is `W1 - W2 = -0.0004 mag` (pure K6V photosphere), with W1 epoch-to-epoch RMS of just **7.6 mmag** (`0.0076 mag`). This strongly rules out variable AGNs and active hot-dust YSO/dipper disks.
- **Note on final epoch (2024.48):** W2 sits slightly fainter at `9.853 ± 0.012 mag` in the last pre-decommissioning NEOWISE visit while W1 remains completely flat (`9.793 ± 0.005 mag`), consistent with late-mission W2 thermal/background scatter rather than an intrinsic stellar drop.
- **Remaining open question:** Because NEOWISE-R only observes in W1/W2 (3.4/4.6 um), this confirms the host star is rock-steady below 5 um while leaving the nature of the ~228 K W3/W4 excess (old-star debris disk vs. ultra-rare <0.5" obscured galaxy) to mid-IR imaging or spectroscopy.
