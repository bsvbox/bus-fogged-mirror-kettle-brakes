import os
line = "I saw you waving through my fogged left mirror, but seat four had just yanked the cord for the bakery, dispatch had me four minutes late, and my brakes squeal like a kettle, so I kept rolling."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line)
print(line)
