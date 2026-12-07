# Council Agent

**面向 [OpenCode](https://opencode.ai) 的多视角审查器：给出可验证的发现，而不是意见。**

[English](README.md) · [Русский](README.ru.md) · 中文 · [Español](README.es.md) · [Deutsch](README.de.md)

Council 让同一个智能体用几副互不兼容的眼镜审视同一份产物——魔鬼代言人、第一天上班的新人、凌晨三点疲惫的用户、恶意用户、审计员、安全工程师、律师、随时待命的运维、两年后的维护者——并把它变成一份有优先级的报告。

`council-lead` 还可以让多个 Council 大脑跑在不同模型上，并汇总它们的报告：共识提高置信度，矛盾则成为决策点。

## 为什么

大多数审查只有一个声音，而一个声音必有盲区。Council 让产物经过刻意彼此冲突的视角，并让每条断言都可核对：位置、场景、预期与实际、如何验证。

## 仓库内容

- `agents/council.md` — 审查大脑。只读。先做 steelman，再切换角色，最后交叉质询。输出：Blockers / Should fix / Disagreements / Not checked。
- `agents/council-lead.md` — 主持人。梳理项目、挑选角色与模型、并行启动多个 `council`，并合并它们的报告。

## 安装

把文件复制到以下任一目录：

```text
.opencode/agents/          # 仅当前项目
~/.config/opencode/agents/ # 全局，所有项目
```

OpenCode 会热加载智能体——无需重启。

## 使用

- 选择 `council-lead` 作为会话的主智能体，让它审查一个项目。
- 或者把 `council` 作为子智能体，针对某个具体产物运行。
- 模式：`quick`、`council`（默认）、`as <role>`、`red team`、`steelman`。

## 角色

- **对手** — 魔鬼代言人、steelman、红队、"拿出证据"的怀疑者。
- **用户** — 第一天的新人、凌晨三点疲惫的人、恶意用户、有可访问性限制的用户、来自另一种文化的人。
- **专业视角** — 审计员、安全工程师、律师、运维、负载工程师、混沌工程师、两年后的维护者、档案管理员。
- **产品角色** — 付费的人、竞争对手、丑闻记者、隐私偏执者。

## 模型策略

`council-lead` 在运行时根据 OpenCode 目录中的价格对模型分类，绝不凭记忆：

- 本地模型 — 免费，但更慢，长上下文更弱；
- 免费云端模型 — 用于并行铺开；
- 付费模型 — 仅在明确同意后使用。

## 演示

![Council 审查一个小型 Python 脚本](docs/assets/terminal-demo.svg)

被审查的示例：[`examples/buggy_invoice.py`](examples/buggy_invoice.py)。

## 许可证

MIT。见 [LICENSE](LICENSE)。
