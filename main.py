import os
line = "I did see you waving, but my left mirror was fogged, the man in seat four had already yanked the cord for the bakery, and once these brakes cool down they squeal like a kettle, so I kept rolling."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line)
print(line)
