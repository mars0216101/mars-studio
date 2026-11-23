# mars-Second Brain

## 用途

在指定位置新建一个本地 Markdown 知识库。只给库名和位置，就能建空库。附上首批资料时，Codex 会登记来源、提取条目、合并同义内容，并核对条目能回到原文。也可以要求将新目录在 Obsidian 中作为独立仓库打开。

## 安装

用 Node.js 自带的 `npx` 将 Skill 安装到 Codex 的用户目录：

```bash
npx -y skills add 13088943361-cloud/mars-public --skill mars-second-brain --agent codex -g -y
```

也可以将仓库中的 `skills/mars-second-brain/` 整个目录复制到 `~/.codex/skills/`。安装后打开一个新 Codex 会话，输入 `$mars-second-brain`。建库需要本机有 `python3`。需要在 Obsidian 里打开时，先确认本机装有 Obsidian。

## 第一次怎么说

只建空库：

> 用 $mars-second-brain 在文稿目录新建一个「客户访谈」知识库，并在 Obsidian 里打开。

同时整理首批资料：

> 用 $mars-second-brain 在文稿目录新建一个「项目复盘」知识库。把这几份附件作为首批资料，登记出处，合并重复观点，并检查每条知识能否回到原文。

告诉 Codex 库名、保存位置和要纳入的资料即可。想快速检索，可以补一句今后最常用这个库来回答什么问题。

## 建好后从哪里开始

| 入口 | 用途 |
| --- | --- |
| `SOURCE_OF_TRUTH.md` | 知识库导航，从这里找条目和来源 |
| `00-收件箱/` | 临时放待整理资料 |
| `来源索引.md` | 查看原文位置、作者、日期和处理状态 |
| `01-知识条目/` | 查看已整理的知识条目及其原文定位 |
| `AGENTS.md` | 后续 Agent 整理、查找和写入时读取的规则 |

整理时按问题、概念、观点、案例、方案提取原文支持的内容。每条记录带来源、定位、适用范围和复核状态。缺关键证据标为「待复核」。原件按只读证据使用。目标路径已有内容时，提供另一个空目录或新位置。

## 文件说明

`SKILL.md` 是 Codex 工作流，`agents/openai.yaml` 定义显示和调用提示，`scripts/init_vault.py` 用 Python 标准库初始化知识库。首批资料的抽取和复核由 Codex 执行。整包可以独立安装和使用。
