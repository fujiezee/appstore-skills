# App Store rejection skills for Claude Code and Codex

English | [简体中文](README.zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.svg">
  <img src="assets/readme/hero-light.svg" alt="In a made-up example, two guidelines are read from Apple's message, the draft reply is found to leave 5.1.1(v) unanswered, and the record shows that the same guideline came back.">
</picture>

**appstore-skills** helps when Apple rejects your app, and before that. It checks
your app against the current App Review Guidelines, answers a rejection with
Apple's exact words, and keeps a record of what came back.

```text
/plugin marketplace add fujiezee/appstore-skills
/plugin install appstore-skills@appstore-skills
```

Then ask: *"Apple rejected my app. Here is the message: ..."*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-dark.png">
  <img src="assets/loop-light.png" alt="Check against today's guidelines, submit it yourself, answer a rejection by one route, and remember which guideline came back.">
</picture>

Try it on a made-up app: `python3 examples/demo.py`.

## Skills

| Skill | Ask it to |
|---|---|
| `appstore-check` | Find what breaks a guideline before you submit, with Apple's words and the place in your project |
| `appstore-rejected` | Explain Apple's message, choose to fix, explain, answer, defer, or appeal, and draft the reply |
| `appstore-history` | Record submissions and messages, and show which guidelines came back or changed |

## What it will not do

Promise approval, hide features from App Review, get around a removal with
another account, invent tests or emergencies, or send anything to Apple for you.

## Other ways to install

Codex:

```bash
codex plugin marketplace add fujiezee/appstore-skills
codex plugin add appstore-skills@appstore-skills
```

Any agent that reads `SKILL.md`, all skills or one:

```bash
npx skills add fujiezee/appstore-skills
npx skills add fujiezee/appstore-skills --skill appstore-rejected
```

The tool needs Python 3.9 or later and no packages.

## Data

The guidelines are not included, because they change. Your agent saves Apple's
[public page](https://developer.apple.com/app-store/review/guidelines/) on your
computer and is told when the copy is older than 30 days. The tool itself does
not use the network and needs no Apple login.

Records stay in `~/.appstore-skills` (or `$APPSTORE_SKILLS_HOME`). Passwords
written as "password: ..." are removed before saving. The text you share is also
seen by the AI agent you use.

## What it knows, and what it does not

- It reads your project files. It does not run your app, so crashes, screenshots,
  and purchases are for you to check.
- "Nothing found" does not mean that the app will pass.
- What Apple wrote is quoted. What Apple may have meant is marked as a guess.
- Apple's rules for replies and appeals were read on 2026-12-30, with links:
  [how App Review handles a rejection](shared/references/app-review.md).
- Only the App Store, not Google Play. Not legal advice.
- It is new and has not been used on a real rejection. The [cases](evals) that
  check how an agent follows the skills are made up: 54 of 54 passed.

This project is not affiliated with Apple.

## More skills

- [launch-skills](https://github.com/fujiezee/launch-skills): decide whether a
  product is ready for Show HN or Product Hunt, prepare, and read the result.
- [interview-skills](https://github.com/fujiezee/interview-skills): plan customer
  interviews, keep quotes checked word for word, and count what people did.
- [x-skills](https://github.com/fujiezee/x-skills): predict each X (Twitter)
  post, check the real numbers, and keep what works for your account.
- [reddit-skills](https://github.com/fujiezee/reddit-skills): check a community's
  rules before posting on Reddit, and learn from what gets removed.
- [xiaohongshu-skills](https://github.com/fujiezee/xiaohongshu-skills): turn
  real experience into Xiaohongshu (RedNote) notes, and learn from your numbers.
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme): turn
  a real run of your project into an animated README image, and help people find it.

## Development

```bash
python3 tools/sync.py                    # after editing shared/
python3 -m unittest discover -s tests
python3 evals/run.py check --guidelines guidelines.html   # also: triggers, rejected, safety; uses your Claude account
python3 tools/render_images.py           # redraw the images, needs Chrome
```

MIT license.
