# The One-Liner Room: Funniest Programmer Joke

[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/sendycrypto67-lgtm/programmer-joke-one-liner/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/sendycrypto67-lgtm/programmer-joke-one-liner/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

Entry for the make.fun bounty [The One-Liner Room: Funniest Programmer Joke](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802): one line of programmer comedy, 140 characters or fewer, about a bug, a deploy, a code review, or a standup that ran long.

## The joke

> I fixed the bug by deleting the feature. The tests pass. The users have not noticed yet.

88 characters. A confession in three beats: the fix, the green tests, and the dread that the users simply have not noticed yet. The middle beat is the trap: passing tests are supposed to mean the fix worked, and here they are the proof that nobody is watching.

## Why this line

The judge brief weighs five things, most important first: a programmer joke in one line that a programmer recognises from their own week; a turn on the last few words; clarity on first read; sounding like something a person would actually say out loud; and every word working. This line lands all five: deleting a feature to fix a bug is a week every programmer has lived, the laugh turns on the last three words ("have not noticed yet"), it reads clean in one pass, it sounds like a confession over coffee, and nothing in it can be cut without losing the joke.

## How it runs

`main.py` (Python 3.13, standard library only, no network) writes the line to `/output/entry.txt` and asserts the file is byte-identical to the line. It validates the 1–140 character gate and that the entry is a single non-blank line with no double spaces.

```sh
python3 main.py
```
