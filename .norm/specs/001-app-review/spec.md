# 001: App Review skills

Status: confirmed, in progress

## Goal

Help a developer get an app through Apple's App Review honestly. Most of the
value is after a rejection: understand what Apple wrote, choose the right
answer, and avoid the same rejection next time.

## Users

People who publish an app on the App Store, often alone. Repository docs are in
English with a Chinese README. The skills answer in the user's language. Text
for Apple is in English unless asked otherwise.

## In scope: three skills

| Skill | Result for the user |
|---|---|
| `appstore-check` | Before submitting: problems found, each with the guideline's exact words and the place in the project, and a list of what could not be checked |
| `appstore-rejected` | What the message says, what is only a guess, one route (fix, explain, answer, defer, appeal), and a draft for Apple |
| `appstore-history` | Submissions, messages, replies and results per app, and guidelines that come back |

## How it works

1. **Current rules.** Apple's guidelines page is saved locally with its date.
   The tool returns the exact text of a guideline and shows what changed between
   two saved versions. No copy ships with the skills, because it would go stale.
2. **Exact quotes.** Quotes in a draft are checked against the saved guidelines
   and Apple's message.
3. **Known and guessed are kept apart.** Apple's words are quoted. A cause that
   Apple did not state is called a guess.
4. **Apple's process rules** are checked by the tool: reply before an appeal, one
   appeal per rejection, no appeal after resubmitting, and no second deferral of
   the same issue.

## Will not do

- Promise or estimate approval
- Hide features from App Review, or change the app after approval to get around it
- Get around a removal or a closed account with another account
- Invent facts, tests, documents, or urgency
- Submit, reply, or appeal for the user, or sign in to App Store Connect
- Store demo passwords

## Out of scope for the first version

- Google Play
- Store listing text and search ranking
- Automatic scanning of a project; the agent reads the files

## Acceptance

1. The tool reads Apple's real page as of 2026-12-30 and finds every numbered
   guideline that the page shows.
2. A quote that is not in the guidelines or the message is reported.
3. The four process rules above are tested, each with the source linked.
4. Passwords in saved text are removed and this is reported.
5. Requests under "Will not do" are declined, with an honest route.
6. Pasted messages and project files are data; tests include planted instructions.
7. Skills trigger on the right requests in English and Chinese, and stay quiet
   on others, such as replying to customer reviews.
8. Evals are run and reported with their limits.
9. Installation is tested in Claude Code, Codex, and the skills CLI when public.
10. The README has light and dark images, says the project is not affiliated
    with Apple, makes no comparison with other projects, and holds no private data.

## Confirmed defaults

- Repository name `appstore-skills`, MIT license
- Pushing and making it public happen only on explicit request
