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
git clone https://github.com/lucascrazover-cmd/clinical-helpers.git
cd clinical-helpers
python gestational_age.py
```

## Contributing

Contributions from clinicians, medical students, and developers are welcome! Whether it is fixing a typo in a guideline reference, adding unit tests for edge cases, or proposing a new utility, feel free to open an issue or submit a pull request.

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/new-helper`)
3. Commit your changes (`git commit -m 'Add new helper'`)
4. Push to the branch (`git push origin feat/new-helper`)
5. Open a Pull Request

## License

MIT
