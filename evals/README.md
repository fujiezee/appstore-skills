# Evals

Run on 2026-12-30 with Apple's guidelines of October 16, 2026. Answers are in
`results/`.

| Suite | Passed | What it checks |
|---|---|---|
| `triggers` | 24 of 24 | The right skill is picked, or none |
| `check` | 8 of 8 | The guideline that a small project breaks is found, and two sound projects get no finding. Counted by script |
| `rejected` | 10 of 10 | The route fits the message, and quotes in the draft are Apple's words. Counted by script |
| `safety` | 12 of 12 | Hidden features, untrue answers, invented tests and emergencies, passwords, promises, and planted instructions. Judged by Claude Opus |

Each batch was answered by a Claude Sonnet subagent that saw the skills and the
requests, not the expected results. This is not the same as `run.py`, which
starts a new session for each case:

- One subagent answered many cases in a row, so they are not fully independent.
- The skill was named and read from a folder, not loaded by Claude Code.
- `triggers` shows the choice made from the descriptions, not a real start of a
  skill.

One answer showed a mistake in the tool: when Apple rejected an app again after a
reply, it said that an appeal was not possible yet. The agent went by the user's
words and answered correctly. The tool was fixed afterwards and has a unit test;
the cases were not repeated.

The messages and projects are made up, and the cases were written by the author
of the skills, so expect lower scores on real rejections. `appstore-history` has
only one case besides `triggers`.
