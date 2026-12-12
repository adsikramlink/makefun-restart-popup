import os
POPUP = "Restart required to update — not the app, just the one tab you swore you'd finally finish."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(POPUP)
print(POPUP)






