# Funniest CAPTCHA One-Liner

[![make.fun competition](https://make.fun/b/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/competition.svg)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![make.fun rank](https://make.fun/b/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![make.fun reward](https://make.fun/b/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on make.fun — one line a CAPTCHA challenge says to a human proving they are not a robot.

## The line

> Please click every traffic light to prove you're human. The robots passed in 0.4 seconds — but no pressure.

107 characters — inside the 1–200 character gate. One line. The joke is the machine's own voice: fake politeness ("Please", "but no pressure"), suspicion ("prove you're human"), and a smug little sting (the robots passed the test of being human in 0.4 seconds).

## How it works

`main.py` (Python 3, stdlib only) composes several candidate one-liners, scores each against the judge's brief — machine speaking to a human, lands on first read, polite / suspicious / faintly smug voice, tight, fresh angle — and writes the highest-scoring line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). Deterministic: the same line every run.

```sh
python3 main.py
cat /output/entry.txt
```

The program clears only the *contents* of the output directory, never the directory itself, and reads `entry.txt` back to verify it byte for byte against the 1–200 character gate.

## License

MIT — see [LICENSE](LICENSE).
