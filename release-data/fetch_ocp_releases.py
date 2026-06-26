import json
import sys
import urllib.request
import ssl
from datetime import datetime

BASE = "https://amd64.ocp.releases.ci.openshift.org"
STREAM = "4-stable"

ctx = ssl.create_default_context()

def fetch_json(url):
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
        return json.loads(resp.read().decode())

tags_data = fetch_json(f"{BASE}/api/v1/releasestream/{STREAM}/tags")
tags = tags_data["tags"]
print(f"Total tags: {len(tags)}", file=sys.stderr)

results = []
for i, tag in enumerate(tags):
    name = tag["name"]
    phase = tag["phase"]
    print(f"[{i+1}/{len(tags)}] {name} ({phase})...", file=sys.stderr)
    try:
        detail = fetch_json(f"{BASE}/api/v1/releasestream/{STREAM}/release/{name}")
        created = detail.get("changeLogJson", {}).get("to", {}).get("created", "")

        if created and not created.startswith("0001"):
            dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            if dt.year < 2026:
                print(f"  -> {created} before 2026, stopping", file=sys.stderr)
                break
        elif created.startswith("0001"):
            created = ""

        blocking_jobs = detail.get("results", {}).get("blockingJobs", {})
        job_results = {}
        for jname, jdata in blocking_jobs.items():
            job_results[jname] = {"state": jdata.get("state", ""), "url": jdata.get("url", "")}

        upgrades_to = detail.get("upgradesTo", [])
        upgrade_summary = {
            "total_paths": len(upgrades_to),
            "total_successes": sum(u.get("Success", 0) for u in upgrades_to),
            "total_failures": sum(u.get("Failure", 0) for u in upgrades_to),
        }

        results.append({
            "name": name,
            "phase": phase,
            "created": created,
            "blockingJobs": job_results,
            "upgrades": upgrade_summary,
        })
    except Exception as e:
        print(f"  ERROR: {e}", file=sys.stderr)
        results.append({"name": name, "phase": phase, "created": "", "error": str(e)})

print(json.dumps(results, indent=2))
