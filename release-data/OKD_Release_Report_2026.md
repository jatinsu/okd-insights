# OKD SCOS Stable Release Report

**4-scos-stable stream | January – May 2026**
Source: [OKD Release Controller](https://amd64.origin.releases.ci.openshift.org/releasestream/4-scos-stable)

---

## Executive Summary

| Metric | Value |
|--------|-------|
| **Total Releases** | 15 |
| **Acceptance Rate** | 93% (14 accepted, 1 rejected) |
| **Avg Cadence** | 8.7 days between releases |
| **OKD Versions Shipped** | 3 (4.20, 4.21, 4.22) |
| **Kubernetes Range** | 1.33.6 → 1.35.4 |

### Monthly Release Volume

![Monthly Release Volume](report_charts/01_monthly_volume.png)

### Release Outcome

![Release Outcome](report_charts/02_outcome_donut.png)

### Key Takeaways

**Strong acceptance rate.** 93% of releases (14 of 15) were accepted. The single rejection (4.21.0-okd-scos.8 on Mar 18) was immediately recovered — 4.21.0-okd-scos.9 shipped the same day and was accepted.

**Active version progression.** Three OKD minor versions shipped: 4.20 (final patches), 4.21 (12 releases — the workhorse), and 4.22 (first GA May 11). Kubernetes progressed from 1.33.6 to 1.35.4.

**Cadence gaps in Mar–Apr.** After weekly cadence in Jan–Feb, there were 23-day and 29-day gaps. May rebounded with 2 releases in 4 days.

### Version Coverage

| OKD Version | Releases | First Ship | Last Ship | Kubernetes | CoreOS |
|-------------|----------|------------|-----------|------------|--------|
| 4.20 | 2 | Jan 5 | Jan 12 | 1.33.6 | 10.0.20251023 |
| **4.21** | **12** | **Jan 16** | **May 7** | **1.34.2 – 1.34.7** | **10.0.20260113 – 10.0.20260414** |
| 4.22 | 1 | May 11 | May 11 | 1.35.4 | 10.0.20260428 |

---

## Release Timeline

### Release Cadence

![Release Cadence](report_charts/03_cadence.png)

| Metric | Value |
|--------|-------|
| Avg days between releases | 8.7 |
| Median days between | 7 |
| Longest gap | 29 days (Mar 18 → Apr 17) |
| Shortest gap | 0 days (same-day re-release after rejection) |

### Cumulative Releases Over Time

![Cumulative Releases](report_charts/04_cumulative.png)

### Image Changes Per Release

![Image Changes](report_charts/05_image_changes.png)

---

## Quality & Testing

| Metric | Value |
|--------|-------|
| Release Acceptance Rate | 93% |
| Blocking Job Pass Rate | 97% (29/30 jobs passed) |
| Upgrade Paths Tested | 106 |
| Total Upgrade Runs | 170 |

### Blocking CI Jobs Per Release

Each release must pass two blocking jobs: **upgrade** (same-minor) and **upgrade-minor** (cross-minor).

| Release | Date | upgrade | upgrade-minor | Outcome |
|---------|------|---------|---------------|---------|
| 4.20.0-okd-scos.16 | Jan 5 | Succeeded | Succeeded | ✅ Accepted |
| 4.20.0-okd-scos.17 | Jan 12 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.0 | Jan 16 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.1 | Jan 19 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.2 | Jan 26 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.3 | Feb 2 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.4 | Feb 9 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.5 | Feb 10 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.6 | Feb 16 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.7 | Feb 23 | Succeeded | Succeeded | ✅ Accepted |
| **4.21.0-okd-scos.8** | **Mar 18** | **Failed** | Succeeded | ❌ **Rejected** |
| 4.21.0-okd-scos.9 | Mar 18 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.10 | Apr 17 | Succeeded | Succeeded | ✅ Accepted |
| 4.21.0-okd-scos.11 | May 7 | Succeeded | Succeeded | ✅ Accepted |
| 4.22.0-okd-scos.0 | May 11 | Succeeded | Succeeded | ✅ Accepted |

### Upgrade Test Matrix

![Upgrade Tests](report_charts/06_upgrade_tests.png)

### The Rejection: 4.21.0-okd-scos.8

| Detail | Value |
|--------|-------|
| Release | 4.21.0-okd-scos.8 |
| Created | 2026-03-18 |
| Blocking upgrade job | **Failed** |
| Blocking upgrade-minor job | Succeeded |
| Recovery | 4.21.0-okd-scos.9 shipped same day (Accepted) |

---

## OKD vs OCP Comparison

> **OKD (Origin)** is the upstream community distribution. **OCP (OpenShift Container Platform)** is Red Hat's downstream commercial product built from OKD.

### Head-to-Head Summary

| Metric | OKD (4-scos-stable) | OCP (4-stable) | Delta |
|--------|---------------------|----------------|-------|
| Total releases | 15 | 26 | OCP ships 73% more |
| Acceptance rate | 93% (14/15) | 96% (25/26) | OCP +3pp |
| Rejections | 1 | 0 | OKD had 1 rejection |
| Avg cadence (days) | 8.7 | 5.3 | OCP ships 39% faster |
| Median cadence (days) | 7 | 6 | Similar |
| Longest gap (days) | 29 | 14 | OKD 2x longer gaps |
| Versions shipped | 3 (4.20, 4.21, 4.22) | 2 (4.21, 4.22) | OKD also shipped 4.20 patches |
| 4.21 releases | 12 | 20 | OCP ships 67% more patches |
| 4.22 releases | 1 | 6 (incl. RCs) | OCP has RC pipeline |
| Blocking CI jobs | 2 (upgrade, upgrade-minor) | 2 (upgrade, upgrade-minor) | Same gate structure |

### Monthly Release Volume: OKD vs OCP

![OKD vs OCP Monthly](report_charts/07_okd_vs_ocp_monthly.png)

### Cumulative Releases

![OKD vs OCP Cumulative](report_charts/08_okd_vs_ocp_cumulative.png)

### Cadence Distribution

![Cadence Distribution](report_charts/09_cadence_comparison.png)

### Version Lifecycle Comparison

| Version | OKD First Ship | OCP First Ship | OKD Lead | OKD Releases | OCP Releases |
|---------|----------------|----------------|----------|--------------|--------------|
| 4.21.0 GA | Jan 16 | Jan 28 | 12 days ahead | 12 | 20 |
| 4.22.0 | May 11 (GA) | Apr 20 (RC) | OCP RC first | 1 | 6 |

### Key Insights

- **OKD ships GA first** — OKD 4.21.0 GA shipped 12 days before OCP 4.21.0, confirming its role as the upstream proving ground.
- **OCP has higher patch velocity** — OCP produced 20 patch releases for 4.21 vs OKD's 12. OCP maintains consistent weekly cadence (max gap 14d vs OKD's 29d).
- **OCP uses a formal RC pipeline** — OCP ships rc.0 through rc.5 for 4.22, while OKD promotes directly from nightly to stable.
- **Same CI gate structure** — Both use the same two blocking jobs (upgrade, upgrade-minor). Rejection rate difference is not statistically significant.

---

*Report generated May 28, 2026 from OKD Release Controller API data.*
