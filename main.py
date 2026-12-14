"""Write the one line to your boss to /output/entry.txt (make.fun text bounty)."""
import os

TEXT = "Funny how it was 'my idea' when I pitched it, 'our idea' in the all-hands, and 'your mistake' in the postmortem — ownership really does travel downhill."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
