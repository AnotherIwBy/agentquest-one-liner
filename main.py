"""One-sentence growth idea entry for the make.fun bounty
"One Sentence to Grow AgentQuest".

Writes the entry sentence to /output/entry.txt (1-240 chars, UTF-8).
"""

import os

LINE = "Turn every daily check-in into a mintable streak badge that levels up, and let holders gift one free badge mint to a friend each week, because people return daily to protect a streak they can show off and recruit for free."

for path in ("/output/entry.txt", "output/entry.txt"):
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

print(LINE)
