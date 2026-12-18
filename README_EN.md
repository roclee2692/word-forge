# Word Forge

[中文](README.md) · **English** · [Deutsch](README_DE.md)

[Spelling strategies, examples and revision history (Chinese)](notes/spelling-guide.md)

Word Forge is a Claude vocabulary skill for B1–C2 English, German and French. Cards explain the word in Chinese. The skill compares roots, sounds, familiar chunks and vivid scenes to find one cue worth remembering. **A useful spelling split is welcome; label it as a mnemonic unless its origin is verified.**

For `consolidate`, spot `solid` and picture loose bricks joined into a solid wall. “Consolidate your knowledge” means strengthening what you know; “consolidate several files into one” means combining them.

## Quick start

**Install the skill.** For [Claude Code](https://code.claude.com/docs/en/skills), place [SKILL.md](SKILL.md) at `~/.claude/skills/word-forge/SKILL.md`. For [Claude on the web](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), enable code execution and upload a ZIP whose top-level `word-forge/` folder contains `SKILL.md`. Try “Help me tell fare and fair apart.” An instruction-only ZIP does not mean the Python helper ran. If it did not run, use the skill's manual fallback.

**Run the English helper.** From a checkout, use [uv](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/roclee2692/word-forge.git
cd word-forge
uv run --no-project --with wordfreq --with cmudict scripts/wordseg.py --profile general entrepreneur wednesday --k 3
```

Alternatively, run `python -m pip install wordfreq cmudict` in a virtual environment, then use the same interpreter for `python scripts/wordseg.py --profile general entrepreneur wednesday --k 3`. Keep [known_en.json](scripts/known_en.json), [p2g.json](scripts/p2g.json) and [affix_rel.json](scripts/affix_rel.json) beside the script. Missing tables can make some hints fall back without an error. The first wordfreq wheel download is about 57 MB. The command was tested on Linux with Python 3.12.16, wordfreq 3.1.1 and cmudict 1.1.3; this does not establish support on other platforms.

## Three ways to use the skill

- **Single word:** compare candidates from roughly 3–6 paths; return one main cue, pronunciation or spelling notes, a word family and likely confusions.
- **Batch:** group target words by shared roots or rules and start with cues useful for more of the list.
- **Reverse:** give a root or sound rule to explore its word family.

The [skill instructions](SKILL.md) rank candidates by word-family reach (30%), form, sound and meaning coverage (20%), etymological accuracy (20%), vividness (20%) and ease of learning (10%). These weights guide card selection; they do not measure retention.

## Memory paths

| | Approach |
|---|---|
| A | Morphemes: predict → predictable → unpredictability |
| B | Historical sound and spelling correspondences: tongue / Zunge; forêt / forest as a memory anchor, not a modern borrowing claim |
| C | Sound-to-spelling alignment: use compete as a cue for competition |
| D | Cross-language anchors: heart / Herz / cœur; verify shared origin separately |
| E | Minimal spelling change: p + light → plight (mnemonic) |
| F | Keyword mnemonic: use a sound-alike scene when no clearer cue works |
| G | Core meaning: connect senses of words such as yield through examples |
| H | Confusable words: complement / compliment |
| I | Compounds and separable prefixes: Hand + Schuh → Handschuh |
| J | Spelling pronunciation as a cue: Wed-nes-day |
| K | Familiar chunks: enter + prise as letter boundaries for enterprise; entre ≠ enter |

## What the English helper does

The [script](scripts/wordseg.py) aligns spellings with CMUdict pronunciations using dynamic programming, finds chunks with Aho–Corasick, ranks splits by cost and suggests similar spellings or sounds. At runtime it requests up to 40,000 English frequency entries before filtering; a separate top-30,000 input is used to build the spelling counts. Filtered ASCII French and German forms can supply chunks. That is not French or German pronunciation analysis; the teaching skill can still discuss accented words.

`--profile general` marks familiar words from the bundled school lists; the default `raelon` profile also considers CET-4 and frequent French and German forms. The profile sets familiarity markers and supplies the default English vocabulary for `--chains`. The markers do not measure your vocabulary. The skill may prefer a starred cue when writing a card. Use `--json` for structured output. A ranked split can be a mnemonic rather than an etymology. Sound matching ignores stress and can consider other pronunciations; check the intended sense and pronunciation before using a cue.

Include `scripts/` and `references/` when packaging the skill. [Cross-word search](scripts/anchors.py) accepts familiar words via `--anchors` and saved plans via `--reuse`.

```bash
uv run --no-project --with wordfreq --with cmudict scripts/wordseg.py customer --anchors cute,stop,match,er --k 3
```

## Evaluation and data sources

The [research log](research/RESEARCH_LOG.md) reports that **27 of 28** held-out listening pairs appeared in the collision hints in at least one lookup direction. Six pairs shared at least one word with development or validation. This does not measure recall on unseen vocabulary, two-way recall, accuracy of explanations or learner retention. In a separate smoke test, `fare` listed `fair`, but `fair` did not list `fare` in its first four hints. See the [benchmark word pairs](research/listening_pairs.txt) for the sample and [data sources](DATA_SOURCES.md) for provenance and upstream terms.

## References

- Balepur et al. (2024), [A SMART Mnemonic Sounds like “Glue Tonic”](https://aclanthology.org/2024.emnlp-main.786/).
- Lee, McNichols & Lan (2024), [Exploring Automated Keyword Mnemonics Generation](https://aclanthology.org/2024.findings-emnlp.316/).
- Wang, Thomas & Ouellette (1992), [Keyword Mnemonic and Retention of Second-Language Vocabulary Words](https://stars.library.ucf.edu/facultybib1990/601/).
