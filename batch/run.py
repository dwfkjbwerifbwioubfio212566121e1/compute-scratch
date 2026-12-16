import os
import platform
import sys
from datetime import datetime, timezone

lines = [
    "GITHUB ACTIONS SMOKE OK",
    f"utc={datetime.now(timezone.utc).isoformat()}",
    f"python={sys.version.split()[0]}",
    f"platform={platform.platform()}",
    f"node={platform.node()}",
    f"cpu_count={os.cpu_count()}",
]

try:
    with open("/proc/meminfo") as fh:
        for line in fh:
            if line.startswith("MemTotal"):
                lines.append(f"ram={line.strip()}")
                break
except OSError:
    pass

text = "\n".join(lines) + "\n"
os.makedirs("out", exist_ok=True)
with open("out/result.txt", "w") as fh:
    fh.write(text)
print(text)
