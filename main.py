LINE = "Fifth snooze? Fine. I'm telling your boss, your gym shoes, and last-night you, who swore we'd be 'morning people' by 6:30."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
