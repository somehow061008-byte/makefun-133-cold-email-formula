#!/usr/bin/env python3
"""Entry for the make.fun contest: Cold Email Formula Any Sales Team Can Send.

Bounty: https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde

The entry is a cold email formula (subject variants, opener template, CTA,
follow-up) within the contest's 1-1000 character limit. Running this script
writes the exact entry text to /output/entry.txt and prints it.
"""

import os

ENTRY = """Subjects: [First name], quick idea for [pain point] / Saw [trigger] at [Company] / Worth a 12-minute look?
Hi [First name] — saw [specific trigger: new hire, launch, review]. Most [role]s tell us [pain point] costs them [measurable cost] each week.
[Product] fixes that by [one concrete mechanism], so [Company] can [specific outcome] without [feared hassle]. [Similar company] saw [result] in [timeframe].
Open to a 12-minute look Thursday? If it is not relevant, reply 'no' and I will close the loop.
— [Name], [Title]
Follow-up (day 4): [First name], floating this up once. If [pain point] is not a priority this quarter, a one-word 'later' helps me time it better. Either way, thanks for reading."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
