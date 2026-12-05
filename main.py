"""Write one poem about the last message never sent to /output/entry.txt.

Variant B: the apology to a father that sat in drafts for years.
Deterministic, stdlib only, no network, writes only /output/entry.txt.
"""

import os

POEM = """I wrote it first when I was seventeen,
the sorry I never sent my father.
Three lines in a notebook, then a phone,
then a screen at 2 a.m., each draft truer
than the last, each one deleted.

Eleven drafts. Each one began I'm sorry
and ended somewhere I couldn't follow —
the door I slammed at seventeen,
the only way I knew to leave a room
without crying in front of him.

Now his hands shake around his coffee
and I tie his shoes before we walk,
the laces small as thread between my fingers,
his weight leaning on my shoulder
like a door left open.

He has never asked for the words.
Some mornings I think he forgave me
in the silence between the kettle and the cup,
and the apology I never sent was the truest love —
never performed, never sent, still warm.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
