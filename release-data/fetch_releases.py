import json
import sys
import urllib.request
import ssl
from datetime import datetime

BASE = "https://amd64.origin.releases.ci.openshift.org"
STREAM = "4-scos-stable"

ctx = ssl.create_default_context()

def fetch_json(url):
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
        return json.loads(resp.read().decode())

tags_data = fetch_json(f"{BASE}/api/v1/releasestream/{STREAM}/tags")
tags = tags_data["tags"]

results = []
for i, tag in enumerate(tags):
    name = tag["name"]
    phase = tag["phase"]
    print(f"[{i+1}/{len(tags)}] Fetching {name}...", file=sys.stderr)
    try:
        detail = fetch_json(f"{BASE}/api/v1/releasestream/{STREAM}/release/{name}")
        created = detail.get("changeLogJson", {}).get("to", {}).get("created", "")
        promoted_from = detail.get("changeLogJson", {}).get("to", {}).get("promotedFrom", "")
        digest = detail.get("changeLogJson", {}).get("to", {}).get("digest", "")

        blocking_jobs = detail.get("results", {}).get("blockingJobs", {})
        job_results = {}
        for jname, jdata in blocking_jobs.items():
            job_results[jname] = {"state": jdata.get("state",""), "url": jdata.get("url","")}

        upgrades_to = detail.get("upgradesTo", [])
        upgrade_summary = {
            "total_paths": len(upgrades_to),
            "total_successes": sum(u.get("Success",0) for u in upgrades_to),
            "total_failures": sum(u.get("Failure",0) for u in upgrades_to),
        }

        components = detail.get("changeLogJson", {}).get("components", [])
        new_images = len(detail.get("changeLogJson", {}).get("newImages", []) or [])
        rebuilt_images = len(detail.get("changeLogJson", {}).get("rebuiltImages", []) or [])
        updated_images = len(detail.get("changeLogJson", {}).get("updatedImages", []) or [])

        results.append({
            "name": name,
            "phase": phase,
            "pullSpec": tag["pullSpec"],
            "created": created,
            "promotedFrom": promoted_from,
            "digest": digest,
            "blockingJobs": job_results,
            "upgrades": upgrade_summary,
            "components": components,
            "imageChanges": {
                "new": new_images,
                "rebuilt": rebuilt_images,
                "updated": updated_images,
            }
        })

        if created and datetime.fromisoformat(created.replace("Z","+00:00")).year < 2025:
            print(f"  -> {created} is before 2025, stopping", file=sys.stderr)
            break
    except Exception as e:
        print(f"  ERROR: {e}", file=sys.stderr)
        results.append({
            "name": name, "phase": phase, "pullSpec": tag["pullSpec"],
            "created": "", "error": str(e)
        })

print(json.dumps(results, indent=2))
