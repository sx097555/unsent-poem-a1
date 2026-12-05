#!/usr/bin/env python3
"""Write one poem about the last message never sent to /output/entry.txt.

The poem is a message typed to a grandmother who has already died, and
left on a voicemail that still answers in her voice. No network, no extra
files: the program writes only the poem.
"""

import os

POEM = """I typed it the night they told me, Gran.
Not a goodbye — you were already gone —
just: the lilacs are out, the kitchen smells like your bread,
and I still set a place for you at Sunday lunch.

Your number is still in my phone, under G.
I call it sometimes just to hear it ring,
four rings, then your voice, warm as oven light:
"You've reached Margaret. Leave a message, love."

I leave one every month. I tell you about the garden,
the tomatoes coming in red and stubborn,
the boy next door who mows your lawn now
and waves like he has known me all my life.

The messages pile up in a mailbox no one opens,
little paper boats I fold and set on dark water.
You never answer. That was never the point.
The point was the sending. The point was you,
still listening somewhere past the fourth ring,
still calling me love, still saying leave a message."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM + "\n")

if __name__ == "__main__":
    main()
