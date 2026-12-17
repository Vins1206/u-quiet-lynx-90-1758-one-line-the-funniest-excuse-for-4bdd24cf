#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Drafted candidates, scored on lands / fresh twist / tight / relatable:
1. Waved at my neighbour, who took it as an invitation to explain crypto.
2. Held the door for one person and got promoted to doorman.
3. The five more minutes I asked for arrived with interest.
4. Rehearsed this excuse so often I missed the bus it was for.
5. My reflection looked tired, so I let it sleep in.
6. Shoes on the wrong feet, walked in a circle, restarted the commute.

Winner: candidate 2. One polite gesture escalates into a job title;
the setup is believable, the punchline is a promotion nobody wanted,
and the whole excuse can be said to a manager in one breath.
"""

import os

# Final wording: "somehow" sells the helpless escalation, and
# "got promoted" lands harder than naming the building as the actor.
LINE = (
    "Sorry I'm late — I held the door for one person "
    "and somehow got promoted to doorman."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
