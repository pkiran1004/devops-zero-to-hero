import argparse
import concurrent.futures
import math
import time
import urllib.request

p = argparse.ArgumentParser()
p.add_argument("--requests", type=int, default=40, choices=range(1,101), metavar="1..100")
p.add_argument("--workers", type=int, default=2, choices=range(1,9), metavar="1..8")
a = p.parse_args()
def request(_):
    start = time.monotonic()
    try:
        with urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=3) as r:
            return (time.monotonic()-start, r.status == 200)
    except OSError:
        return (time.monotonic()-start, False)
start = time.monotonic()
with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
    results = list(pool.map(request, range(a.requests)))
elapsed = time.monotonic()-start
success = sorted(t for t, ok in results if ok)
print(f"success={len(success)} failed={len(results)-len(success)} throughput={len(results)/elapsed:.2f} req/s")
if success:
    for pctl in (.5,.95):
        print(f"p{int(pctl*100)}={success[math.ceil(pctl*len(success))-1]*1000:.2f}ms")
