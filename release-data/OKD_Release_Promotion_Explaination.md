# OKD Release Promotion — Context & Outlook

**Accompanying document to the OKD SCOS Stable Release Report (Jan–May 2026)**

---

## Release Promotion Cadence

OKD stable release promotions are scheduled as a **weekly cron job**, set to run every **Monday (Indian morning)**. Each promotion cycle produces a new stable release from the latest accepted nightly build. This weekly cadence is what drives the ~7-day median gap visible in the release data.

We have been executing this Monday promotion manually for approximately one month and will transition to fully automated cron-based promotion once our infrastructure is restored (see below).

---

## Why Release Gaps Appeared in March–April

The report shows two notable cadence gaps: a **23-day gap** (Feb 23 → Mar 18) and a **29-day gap** (Mar 18 → Apr 17). These were caused by two separate incidents:

### 1. Blocking Build Issue

A blocking issue surfaced in the upstream builds that prevented promotion from proceeding. The stable stream cannot promote a release that fails its blocking CI jobs (upgrade and upgrade-minor), so promotions were paused until the root cause was resolved. Once the fix landed, promotions resumed — which is why two releases (4.21.0-okd-scos.8 and .9) shipped on the same day (Mar 18), with .8 being the one that was rejected and .9 being the successful re-promotion.

### 2. Infrastructure Loss — MOC Cluster Deletion

The more significant disruption was the loss of our **Mass Open Cloud (MOC) cluster**, which was the dedicated infrastructure used to run release promotions.

- The MOC cluster was **deleted by another team without prior notification** to us.
- We initially assumed the machines were simply powered off and attempted to bring them back online.
- After reaching out to multiple teams, we discovered the cluster had been **permanently deleted**.
- This resulted in the extended promotion gap visible in the April data.

---

## Resolution: Infrastructure-Independent Promotions

In response to the MOC cluster loss, we redesigned the promotion workflow to be **infrastructure-independent**:

- The new workflow enables release promotions to run from **any OKD cluster**, eliminating the single-point-of-failure dependency on the MOC cluster.
- This means we are **no longer tied to a specific infrastructure** for promotions.
- The redesign promises **more reliable and resilient release promotions** going forward, as the loss of any single cluster will not block the promotion pipeline.

This was a significant operational improvement that came out of the incident — we turned an infrastructure failure into a more robust promotion architecture.

---

## Why OKD's Total Release Count Is Lower Than OCP

The OKD vs OCP comparison in the report shows OCP shipping 73% more releases (26 vs 15). This difference is primarily explained by **support scope**, not release velocity:

- **OCP maintains multiple older versions simultaneously.** Red Hat backports patches to older minor versions (e.g., 4.20, 4.19) in parallel with the current release, resulting in a higher total release count across all maintained versions.
- **OKD supports one release version at a time.** Once we move to a newer minor version (e.g., 4.21), we stop rolling out updates to the previous version (4.20). This is a deliberate policy choice given OKD's community-driven nature.
- **With weekly Monday promotions, OKD's per-version cadence is comparable.** For the 4.21 series specifically, OKD shipped 12 releases vs OCP's 20 — the difference being that OCP has a larger team maintaining parallel version streams.

---

## Why Our Acceptance Rate Is High

The report shows a **93% acceptance rate** for OKD stable releases (14 of 15 accepted). This is by design, not by chance:

- The **4-scos-next stream** acts as a pre-validation layer. It tests and promotes upcoming releases *before* they are candidates for the stable stream.
- This gives us **early signals** if something is breaking in an upcoming version, allowing us to fix issues before they reach stable.
- By the time a release candidate is promoted to 4-scos-stable, it has already passed through the next stream's validation pipeline.
- This **early-signal architecture** is the primary reason our stable stream maintains a high acceptance rate.

---

## What's Coming Next

- **Automated Monday cron promotions**: Once the MOC infrastructure is restored, the weekly Monday promotion will be fully automated again, replacing the current manual process.
- **Cincinnati Graph automation**: Upgrade path graphs (Cincinnati format) are being worked on and will be fully automated, ensuring proper upgrade path availability for end users.
- **Continued infrastructure independence**: Even after MOC is restored, the new infrastructure-independent workflow will remain as a fallback, ensuring promotions are never blocked by a single cluster again.

---

*May 28, 2026*
