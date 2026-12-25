# Clinical Helpers

A lightweight, local-first suite of open-source clinical utilities, calculators, and protocol parsers built for medical residents and hospital teams.

> **Disclaimer:** This project is intended strictly as a workflow aid and educational reference. It does not constitute medical advice and should not replace clinical judgment or official institutional guidelines.

## Why this project exists

During busy shifts and on-call duties, residents routinely rely on scattered spreadsheets, PDFs, or proprietary web tools to check standard calculations and format structured clinical notes. **Clinical Helpers** provides a transparent, offline-capable, and easily auditable alternative with zero third-party tracking.

## Features

- **Standardized Calculations:** Pure functions for common bedside metrics (e.g., gestational age dating, biometric percentiles, unit conversions, dosage checks).
- **Protocol Formatting:** Lightweight parsers to convert plain-text checklists into structured clinical notes.
- **Local-First:** Runs entirely locally in the browser or CLI — no patient data ever leaves the device.
- **Zero Dependencies:** Clean, auditable Python modules designed for easy review by both developers and clinicians.

## Quick Start

```bash
git clone [https://github.com/lucascrazover-cmd/clinical-helpers.git](https://github.com/lucascrazover-cmd/clinical-helpers.git)
cd clinical-helpers
python gestational_age.py
