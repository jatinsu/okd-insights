# OKD Release Data & Report

Scripts and reports for tracking OKD SCOS stable release metrics, cadence, quality, and comparison with OCP (OpenShift Container Platform).

## Quick Start

Generate the full HTML report:

```bash
cd release-data

# 1. Fetch release data from the OKD release controller API
python3 fetch_releases.py 2>/dev/null > scos_stable_releases.json

# 2. (Optional) Fetch OCP data for comparison
python3 fetch_ocp_releases.py 2>/dev/null > ocp_stable_releases.json

# 3. Generate chart images
python3 generate_charts.py

# 4. Build the self-contained HTML report
python3 build_html_report.py
```

This produces `OKD_Release_Report_2026.html` — a self-contained interactive report that can be opened in any browser.

## Data Sources

All data is pulled live from the OKD Release Controller APIs:

- **OKD**: https://amd64.origin.releases.ci.openshift.org/
- **OCP** (for comparison): https://amd64.ocp.releases.ci.openshift.org/

Key endpoints used:
- `/api/v1/releasestream/{stream}/tags` — all tags with phase and pullSpec
- `/api/v1/releasestream/{stream}/release/{tag}` — detailed release info (changelog, upgrade tests, CI results)
- `/api/v1/releasestream/{stream}/config` — stream configuration

## Files

| File | Purpose |
|------|---------|
| `fetch_releases.py` | Fetches detailed release data from the OKD 4-scos-stable stream |
| `fetch_ocp_releases.py` | Fetches release data from OCP 4-stable for comparison |
| `generate_charts.py` | Generates matplotlib chart images (PNG) |
| `build_html_report.py` | Assembles the final self-contained HTML report with embedded charts |
| `OKD_Release_Report_2026.md` | Markdown version of the report |
| `OKD_Release_Promotion_Explaination.md` | Context document explaining release cadence, incidents, and outlook |
| `charts/` | Generated chart images (PNG) |

## Report Sections

1. **Executive Summary** — total releases, acceptance rate, cadence, versions shipped
2. **Release Timeline** — cadence chart, cumulative releases, image changes per release
3. **Quality & Testing** — blocking CI job results, upgrade test matrix
4. **OKD vs OCP** — head-to-head comparison of release velocity, cadence, and acceptance
5. **Release Detail** — full inventory with K8s versions, CoreOS builds, upgrade paths

## Requirements

- Python 3.10+
- `matplotlib` (for chart generation)
- No other external dependencies — data fetching uses stdlib `urllib`

```bash
pip install matplotlib
```
