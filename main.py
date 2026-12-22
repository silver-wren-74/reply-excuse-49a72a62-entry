import os

# Revision pass against the judge order (humor, originality, clarity,
# relatability): the mirror draft was a familiar device, so the final line
# uses one concrete scene instead -- an exact time, a toddler as the second
# actor who causes the delay, a social cost (the boss gets "asdf"), and it
# ends on the punchline action, the cracker ransom, with no explanation.
LINE = (
    "Sorry, at 9:03 my toddler grabbed my phone, sent 'asdf' to my boss, "
    "then hid it in the laundry basket and demanded crackers as ransom."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
