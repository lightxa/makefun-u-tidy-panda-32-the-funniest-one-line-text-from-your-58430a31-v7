"""
The Blanket Has Custody

Three original candidates:
1. Fifth snooze? Bold. The blanket has custody now, the cold floor is
   filing for visitation, and your 9 a.m. meeting just learned your name.
2. I have rung five times, so either get up or tell the blanket it is
   your new manager and the cold floor is HR.
3. At this point I am not an alarm, I am a witness: you promised 6 a.m.
   you would become a morning person.

Judge simulation, pairwise:
- Candidate 1 vs 2: 1 wins. Custody and visitation turn the blanket and
  cold floor into one escalating joke, while 2 splits into two metaphors.
- Candidate 1 vs 3: 1 wins. The broken morning-person promise is
  relatable, but 1 adds the immediate meeting consequence.
- Candidate 2 vs 3: 3 wins on voice; 2 is broader and less specific.
Winner: candidate 1, for specific detail, escalation, and a clear final
consequence in one line under 140 characters.

Revision: candidate 1 was tightened after the judge pass. Dropping filler
and ending on the meeting putting the sleeper on speakerphone makes the
consequence more visual and lands the last beat harder.
"""

from pathlib import Path

ENTRY = (
    "Fifth snooze? The blanket has custody, the cold floor wants "
    "visitation, and your 9 a.m. meeting just put you on speakerphone."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) < 140
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
