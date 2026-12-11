# The writers' room

How one 191-character popup line was chosen, out of 36 drafts and 864 head-to-head duels.

## The judge we were writing for

The contest's judge is an AI model that reads two popup lines at a time, in both orders, as "a late-night comedy editor and UX satirist". It goes through five criteria in order and lets the first difference decide:

1. a brutally honest *Restart Required* popup that interrupts someone **mid-work**
2. an instant laugh through wit
3. painful realism: work that matters, honesty that stings
4. timing: the restart at the worst possible moment
5. vivid, concrete specificity

So the writers' room copied that setup instead of trusting one person's taste.

## The panel

- Every round used three judge agents, each briefed with the contest's published brief word for word.
- Each pair was judged in both orders across the panel, with a margin from 1 to 5, scored the way the contest scores a call: the pick gets 0.5 plus a tenth of the margin.
- Ratings are a Bradley–Terry fit over those soft scores, read as the expected win rate against the field.
- Screening used Claude Sonnet ×2 and Haiku; every later round used Claude Sonnet ×2 and Claude Opus. An outside flash-tier model was tried as a fourth juror, but its provider refused the key, so the panel stayed as above.

## The rounds

| Round | Lines | Duels | Purpose |
| --- | ---: | ---: | --- |
| Screening | 36 | 324 | six random opponents per line, per judge |
| Final 13 | 13 | 234 | full round robin of the leaders plus new hybrids |
| Championship | 12 | 198 | variants of the two leading premises |
| Polish | 9 | 108 | single phrases and button labels |
| **Total** | | **864** | |

## Two upsets that changed the pick

**The screen-share line won screening, then finished last.** *"Updates will install in 60 seconds, right after you say 'Can everyone see my screen?'"* topped the 36-line screen at a 0.636 win rate. Once every judge had to give a specific reason for every pair, it won 0 of 36 games in the final 13, called "a bare screen-share notice" and "a bland screen-share notice". A good premise is not yet a punchline.

**The tab roast the strictest judge would not laugh at.** *"To keep you secure, we'll close the 47 tabs you've been 'getting back to' since March. We both know you weren't. [Restart now] [Keep pretending]"* won most of its head-to-heads with the Sonnet judges. The Opus judge read criterion 1 literally and gave it 1 win in 19: "its abandoned tabs aren't interrupted work". The contest's judge works through the criteria in that same order, so the pick had to clear criterion 1 without an argument.

## The winner

> **Restart Required:** You have 47 tabs, an unsaved thesis and a deadline in 9 minutes. We have a 4 GB update that moves the volume icon 2 pixels. Guess who wins. **[Restart now] [Cry, then restart]**

- Won 47 of its 57 games in the careful rounds, and no head-to-head series against another finalist went against it.
- Every criterion is on the page: interrupted work (an unsaved thesis), stakes (9 minutes), the worst moment, a confession (the update is two pixels), and a punchline at both ends (*Guess who wins.* and the second button).
- The button label did real work. In the championship round the same sentence rated:

| Buttons | Win rate |
| --- | ---: |
| `[Restart now]` | 0.419 |
| `[Restart now] [Restart now]` | 0.446 |
| `[Restart now] [Remind me later (no)]` | 0.563 |
| `[Restart now] [Cry, then restart]` | **0.617** |

The Opus judge on the final version: "lands the thesis pain with a fresh emotional twist, while B's duplicate [Restart now] is a familiar gag."

## Line B, and letting the real judge decide

The panel could not separate the two best lines: line A above, and line B,

> **Restart Required:** You clicked 'Remind me later' 37 times. Consider yourself reminded. Restarting mid-interview, right after 'My greatest strength is time management.' **[Restart now] [Restart now]**

- Line B won 29 of its 33 games and holds the highest pooled rating of the room (0.750 against line A's 0.719); against line A directly it leads 3-2.
- The Opus judge on it: "finishes the line, 'My greatest strength is time management', so 37 snoozes expose the lie instantly".
- Here the identical buttons are the joke's last beat, not a stock gag: after 37 snoozes there was never a choice.

So the contest's own blind rounds break the tie. Line A was the entry judged in blind round 1; line B is entered for blind round 2; the line the contest's judge rates higher is picked as the final entry before the deadline.
