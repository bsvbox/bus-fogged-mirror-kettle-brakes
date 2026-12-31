import os
line = "I did see you waving, but my left mirror was fogged, seat four had just yanked the cord for the bakery, dispatch had me four minutes late, and my brakes squeal like a kettle, so I kept rolling."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line)
print(line)
