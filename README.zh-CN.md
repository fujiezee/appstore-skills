# 应对 App Store 审核被拒的 Claude Code / Codex skills

[English](README.md) | 简体中文

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero.zh-dark.svg">
  <img src="assets/readme/hero.zh-light.svg" alt="虚构示例：从苹果的消息里读出两条指南，发现回复草稿没有回答 5.1.1(v)，记录显示同一条指南又出现了。">
</picture>

**appstore-skills** 帮你应对苹果 App 审核：提交前对照最新的审核指南检查，被拒后写出引用准确的回复，并记录哪些问题又出现了。

```text
/plugin marketplace add fujiezee/appstore-skills
/plugin install appstore-skills@appstore-skills
```

然后说：*“我的 App 被苹果拒了，这是他们的消息：……”*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-zh-dark.png">
  <img src="assets/loop-zh-light.png" alt="对照当天的指南检查，自己提交，被拒后选一条路回应，并记录又出现的条款。">
</picture>

用虚构的 App 试一遍：`python3 examples/demo.py`。

## Skills

| Skill | 可以让它做什么 |
|---|---|
| `appstore-check` | 提交前找出违反指南的地方，附苹果原文和项目里的位置 |
| `appstore-rejected` | 看懂苹果的消息，判断该修改、解释、答复、延后还是申诉，并起草回复 |
| `appstore-history` | 记录每次提交和消息，看哪些条款又出现、指南改了什么 |

## 它不会做的事

保证过审；对审核隐藏功能；换账号绕过下架；编造测试或紧急情况；替你向苹果提交任何内容。

## 其他安装方式

Codex：

```bash
codex plugin marketplace add fujiezee/appstore-skills
codex plugin add appstore-skills@appstore-skills
```

其他能读 `SKILL.md` 的 agent，可以装全部，也可以只装一个：

```bash
npx skills add fujiezee/appstore-skills
npx skills add fujiezee/appstore-skills --skill appstore-rejected
```

工具需要 Python 3.9 或更高版本，不用装别的包。

## 数据

审核指南会变，所以没有放在仓库里。你的 agent 会把苹果的[公开页面](https://developer.apple.com/app-store/review/guidelines/)存到你的电脑上，超过 30 天会提醒更新。工具本身不联网，也不需要登录苹果账号。

记录保存在 `~/.appstore-skills`（或 `$APPSTORE_SKILLS_HOME`）。写成“密码：……”的内容会先删掉再保存。你提供的文字，所用的 AI agent 也会看到。

## 它知道什么，不知道什么

- 它读项目文件，但不运行 App。闪退、截图和内购要你自己检查。
- “没有发现问题”不等于能过审。
- 苹果写了什么，会引用原文；苹果可能是什么意思，会标明是猜测。
- 苹果关于回复和申诉的规定读于 2026-12-30，附链接：[被拒后的处理方式](shared/references/app-review.md)。
- 只针对 App Store，不包括 Google Play。不是法律意见。
- 这是新项目，还没有用在真实的被拒案例上。检查 agent 是否照做的[用例](evals)是编写的，54 个全部通过。

本项目与苹果公司无关。

## 更多 skills

- [launch-skills](https://github.com/fujiezee/launch-skills)：判断产品是否适合发 Show HN 或 Product Hunt，做准备，再看结果。
- [interview-skills](https://github.com/fujiezee/interview-skills)：规划用户访谈，逐字核对原话，按人数统计大家真正做过什么。
- [x-skills](https://github.com/fujiezee/x-skills)：发 X（Twitter）之前先预测，再看真实数据，留下对你账号有效的做法。
- [reddit-skills](https://github.com/fujiezee/reddit-skills)：在 Reddit 发帖前先查社区规则，并从被删的帖子里学习。
- [xiaohongshu-skills](https://github.com/fujiezee/xiaohongshu-skills)：把真实经历写成小红书笔记，再从自己的数据里学习。
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme)：把项目真实的运行结果做成会动的 README 首图，并让别人搜得到它。

## 开发

```bash
python3 tools/sync.py                    # 改过 shared/ 之后运行
python3 -m unittest discover -s tests
python3 evals/run.py check --guidelines guidelines.html   # 还有 triggers、rejected、safety；会用你的 Claude 账号
python3 tools/render_images.py           # 重新画图，需要 Chrome
```

MIT 许可证。
