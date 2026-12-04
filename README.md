# Word Forge

**中文** · [English](README_EN.md) · [Deutsch](README_DE.md)

面向 B1–C2 英语、德语和法语学习的 Claude 词汇技能，卡片默认用中文解释。它比较词根、发音、熟词和具体画面等线索，优先给一条能帮你想起词义和拼写的提示。**能记住的拆法可以保留，但不把它写成真实词源。**

`consolidate`：抓住完整的 `solid`，想象把零散的砖砌成一面稳固的墙。用 `consolidate your knowledge` 记「巩固」，用 `consolidate several files into one` 记「整合」。

## 快速开始

**只用技能。** 把 [SKILL.md](SKILL.md) 放到 Claude 技能目录下，例如 `~/.claude/skills/word-forge/SKILL.md`，或按宿主支持的方式上传自定义技能。先试「用一个好记的场景讲 consolidate」或「帮我区分 fare 和 fair」。技能可以独立使用；下面的 Python 工具是可选的。

**运行英文辅助工具。** 从仓库根目录运行（需要 [uv](https://docs.astral.sh/uv/)）：

```bash
git clone https://github.com/roclee2692/word-forge.git
cd word-forge
uv run --no-project --with wordfreq --with cmudict scripts/wordseg.py --profile general entrepreneur wednesday --k 3
```

也可在 Python 虚拟环境中用 `python -m pip install wordfreq cmudict`，再用同一解释器运行 `python scripts/wordseg.py --profile general entrepreneur wednesday --k 3`。保留脚本旁的 [known_en.json](scripts/known_en.json)、[p2g.json](scripts/p2g.json) 和 [affix_rel.json](scripts/affix_rel.json)；缺表时部分提示会回退，而非必然报错。首次下载的 wordfreq wheel 约 57 MB。命令已在 Linux、Python 3.12.16、wordfreq 3.1.1 和 cmudict 1.1.3 上实测；未据此宣称其他平台已验证。

## 技能的三种用法

- **单词**：从约 3–6 条路径中比较候选，给主助记、发音或拼写提示、词族和易混对比。
- **批量**：按共享词根或规则组织词族，优先学能覆盖更多目标词的线索。
- **反向**：给一个词根或语音规则，从例词反查词族。

[技能说明](SKILL.md)按词族覆盖（30%）、音形义覆盖（20%）、词源准确（20%）、画面感（20%）和学习负担（10%）比较候选。这是选卡规则，不是学习成效评分。

## 助记路线

| | 方法 |
|---|---|
| A | 前缀、词根、后缀：predict → predictable → unpredictability |
| B | 历史语音与拼写关系：tongue / Zunge；forêt / forest 可作记忆锚点，箭头不代表现代借词 |
| C | 音形对齐：用 compete 辅助记 competition 的拼写 |
| D | 跨语言联想：heart / Herz / cœur；共同词源另行核查 |
| E | 最小拼写变化：p + light → plight（助记） |
| F | 关键词联想：找不到更直接的提示时，才用近音词编一个画面 |
| G | 核心语义：例句串起 yield 等多义词 |
| H | 易混辨析：complement / compliment |
| I | 复合词与可分前缀：Hand + Schuh → Handschuh |
| J | 按拼写多读一步：Wed-nes-day |
| K | 熟块切分：enter + prise 帮助记 enterprise 的字母边界；entre ≠ enter |

## 英文辅助工具能做什么

[脚本](scripts/wordseg.py)用动态规划对齐 CMUdict 的发音与拼写，用 Aho–Corasick 搜索词块，再按代价排序切分，并给出形近、音近候选。运行时向 wordfreq 请求前 40,000 个英语词，再进行筛选；拼写统计表由另一套前 30,000 词的流程生成。脚本也把筛过的法德高频 ASCII 词形当切分线索，不等于支持法德发音分析；教学技能仍可讲带变音符号的单词。

`--profile general` 以初高中词表标记熟词；默认的 `raelon` 还考虑四级词表和法德高频词。需要机器读结果时用 `--json`。首选切分可能是助记而非词源；脚本显示的是选定的 CMUdict 读音，不按词义选音，近音搜索也可能考虑其他读音。

## 评测与数据来源

[研究日志](research/RESEARCH_LOG.md)记录：在 28 对预留的听力易混词中，有 **27 对**在查询任一方向时至少有一边列出另一词。词对规模小，拆分按词对而非词汇隔离。这不是双向召回、提示准确率或学习者记忆效果。实测 `fare` 会列出 `fair`，反查 `fair` 时 `fare` 没进入前四条；[易混词列表](notes/homophones.md)可用作额外练习。三份附带数据及各自的上游条款见[数据来源](DATA_SOURCES.md)。

## 参考资料

- Balepur et al. (2024), [A SMART Mnemonic Sounds like “Glue Tonic”](https://aclanthology.org/2024.emnlp-main.786/).
- Lee, McNichols & Lan (2024), [Exploring Automated Keyword Mnemonics Generation](https://aclanthology.org/2024.findings-emnlp.316/).
- Wang, Thomas & Ouellette (1992), [Keyword Mnemonic and Retention of Second-Language Vocabulary Words](https://stars.library.ucf.edu/facultybib1990/601/).
