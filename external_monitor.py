"""Run from an independent host with Python 3 and curl. Exit 1 on confirmed failure."""
import argparse
import concurrent.futures
import re
import subprocess
import sys
import time

CHECKS = {
    "/health": b"",
    "/ready": b"",
    "/console.html": b'id="root"',
    "/customer.html": b"data-cobrowse",
    "/sdk/v1/session.js": b"/v1/sessions",
}


def probe(host, path):
    # Ignore local curl config, reject redirects, cap requests and never log response data.
    try:
        result = subprocess.run([
            "curl", "-q", "--silent", "--proto", "=https", "--noproxy", "*",
            "--connect-timeout", "5", "--max-time", "12", "--max-filesize", "1048576",
            "--write-out", "%{http_code}", "https://" + host + path,
        ], capture_output=True, timeout=15)
    except (OSError, subprocess.TimeoutExpired):
        return "probe unavailable"
    if result.returncode:
        return "curl error %d" % result.returncode
    body, status = result.stdout[:-3], result.stdout[-3:]
    if status != b"200":
        return "HTTP " + status.decode("ascii")
    marker = CHECKS[path]
    if (marker and marker not in body) or (not marker and body.strip()):
        return "unexpected response"
    return "ok"


def monitor(host, check=probe, pause=time.sleep):
    if not re.fullmatch(r"(?:[a-zA-Z0-9-]{1,63}\.)+[a-zA-Z]{2,63}", host):
        raise ValueError("Expected a DNS hostname without scheme, port or path")
    for attempt in range(3):
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(CHECKS)) as pool:
            results = dict(zip(CHECKS, pool.map(lambda path: check(host, path), CHECKS)))
        failed = [path for path, status in results.items() if status != "ok"]
        print("Sample", attempt + 1, results, flush=True)
        if not failed:
            print("CoBrowser reachable and ready")
            return 0
        if attempt < 2:
            pause(15)
    scope = "Site unreachable or unhealthy" if len(failed) == len(CHECKS) else "Service degraded"
    print(scope, host, ", ".join(failed), file=sys.stderr)
    return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host")
    sys.exit(monitor(parser.parse_args().host))
