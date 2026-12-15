# 8:58 Join, 4 Minutes to 3 Strangers, 9:02 Wrong Meeting

[![make.fun · u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/banggipalok-coder/missed-9am-call/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/banggipalok-coder/missed-9am-call/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

An entry for the make.fun bounty "Missed the 9 AM Call? Best One-Line Excuse Wins": one line, at most 200 characters, believable enough to sting and funny enough to be forgiven.

## The entry

```text
I joined at 8:58, presented 4 minutes to 3 nodding strangers, and at 9:02 realised I was in last week's meeting, not ours.
```

## Why it is believable, and why it lands

It dodges the punished excuses entirely — no alarm clock, no snoozing, no traffic. Instead the sender was awake, prepared, and early: they joined at 8:58, two minutes before the call, and confidently presented. The specific timestamps make it feel lived that morning rather than invented afterwards, and the arithmetic checks out at a glance: 8:58 plus 4 minutes is exactly 9:02. The "3 nodding strangers" is the sting inside the sting — three people politely listened to a full presentation that was never theirs, which is both the proof it really happened and the reason it is forgivable. The closing turn, "last week's meeting, not ours", lands without explanation: the sender did not miss the 9 AM call by being careless, they missed it by being punctual in the wrong room, which is embarrassing in a way anyone who has ever clicked a stale recurring-meeting link has lived.

## Run

```bash
python3 main.py
```

The script validates the line (one line, at most 200 characters, plain ASCII, required timestamps and details, arithmetic that adds up, title numbers backed by the line, the sting closing the line, and a banned-wording check that enforces the dodge of alarm-clock and traffic excuses), writes it to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, else the first argument, else `/output` if present, else `./output`), sets mode 0644, reads it back, compares it with the committed `entry.txt` beside `main.py`, and prints `RESULT: PASS` or `RESULT: FAIL`.
