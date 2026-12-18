# Word Forge

[中文](README.md) · [English](README_EN.md) · **Deutsch**

[Merkhilfen, Beispiele und Entwicklung (auf Chinesisch)](notes/spelling-guide.md)

Word Forge ist ein Claude-Skill für Wortschatz auf den Niveaus B1–C2 in Englisch, Deutsch und Französisch. Die Lernkarten erklären die Wörter auf Chinesisch. Der Skill vergleicht Wortbausteine, Laute, vertraute Wörter und konkrete Bilder, um eine einprägsame Merkhilfe zu finden. **Eine nützliche Unterteilung darf bleiben. Ohne belegte Herkunft wird sie als Merkhilfe gekennzeichnet.**

In `consolidate` steckt `solid`: Stell dir vor, wie lose Ziegel zu einer stabilen Mauer werden. „Consolidate your knowledge“ bedeutet, Wissen zu festigen; „consolidate several files into one“ bedeutet, Dateien zusammenzuführen.

## Schnellstart

**Den Skill installieren.** Lege für [Claude Code](https://code.claude.com/docs/en/skills) die Datei [SKILL.md](SKILL.md) unter `~/.claude/skills/word-forge/SKILL.md` ab. Aktiviere für [Claude im Web](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) die Codeausführung und lade ein ZIP hoch, das auf oberster Ebene den Ordner `word-forge/` mit `SKILL.md` enthält. Probiere „Hilf mir, fare und fair auseinanderzuhalten“. Ein ZIP mit der Anleitung allein belegt nicht, dass das Python-Hilfsprogramm lief. Wenn das Hilfsprogramm nicht läuft, nutze die manuelle Vorgehensweise aus der Anleitung.

**Das englische Hilfsprogramm ausführen.** Verwende im ausgecheckten Repository [uv](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/roclee2692/word-forge.git
cd word-forge
uv run --no-project --with wordfreq --with cmudict scripts/wordseg.py --profile general entrepreneur wednesday --k 3
```

Alternativ kannst du in einer virtuellen Python-Umgebung `python -m pip install wordfreq cmudict` ausführen und anschließend mit demselben Interpreter `python scripts/wordseg.py --profile general entrepreneur wednesday --k 3` starten. [known_en.json](scripts/known_en.json), [p2g.json](scripts/p2g.json) und [affix_rel.json](scripts/affix_rel.json) gehören ins Skriptverzeichnis. Fehlt eine Tabelle, verwendet das Skript für manche Hinweise Ersatzwerte, ohne einen Fehler melden zu müssen. Beim ersten Mal ist das wordfreq-Wheel rund 57 MB groß. Getestet unter Linux mit Python 3.12.16, wordfreq 3.1.1 und cmudict 1.1.3; andere Plattformen wurden dabei nicht geprüft.

## Drei Modi

- **Einzelwort:** Kandidaten aus etwa 3–6 Ansätzen vergleichen; eine Hauptmerkhilfe mit Aussprache- oder Schreibhilfe, Wortfamilie und Verwechslungsfällen ausgeben.
- **Wortliste:** Zielwörter nach gemeinsamen Wurzeln oder Regeln gruppieren und mit den nützlichsten Hinweisen beginnen.
- **Umgekehrt:** Mit einer Wurzel oder Lautregel beginnen und passende Wörter sammeln.

Die [Skill-Anleitung](SKILL.md) bewertet nach Reichweite der Wortfamilie (30 %), Abdeckung von Schriftbild, Laut und Bedeutung (20 %), etymologischer Genauigkeit (20 %), Anschaulichkeit (20 %) und Lernaufwand (10 %). Diese Gewichte helfen bei der Auswahl; sie messen keinen Lernerfolg.

## Merkstrategien

| | Ansatz |
|---|---|
| A | Morpheme: predict → predictable → unpredictability |
| B | Historische Laut- und Schreibentsprechungen: tongue / Zunge; forêt / forest als Merkhilfe, ohne Aussage zur Entlehnungsrichtung |
| C | Laut-Schrift-Zuordnung: compete als Merkhilfe für competition |
| D | Sprachübergreifende Anker: heart / Herz / cœur; gemeinsame Herkunft gesondert prüfen |
| E | Minimale Schreibänderung: p + light → plight (Merkhilfe) |
| F | Schlüsselwortmethode: eine Szene mit einem ähnlich klingenden Wort, wenn kein direkterer Hinweis hilft |
| G | Kernbedeutung: Lesarten etwa von yield anhand von Beispielen verbinden |
| H | Verwechslungsgefahr: complement / compliment |
| I | Komposita und trennbare Präfixe: Hand + Schuh → Handschuh |
| J | Aussprache nach Schriftbild als Merkhilfe: Wed-nes-day |
| K | Vertraute Wortteile: enter + prise als Schreibhilfe für enterprise; entre ≠ enter |

## Was das englische Hilfsprogramm macht

Das [Skript](scripts/wordseg.py) ordnet CMUdict-Aussprachen per dynamischer Programmierung dem Schriftbild zu, findet Wortteile mit Aho–Corasick, sortiert Unterteilungen nach Kosten und schlägt ähnlich klingende oder geschriebene Wörter vor. Zur Laufzeit fragt es bis zu 40.000 englische Häufigkeitseinträge vor der Filterung ab. Die Schreibtabelle entsteht separat aus einer Liste mit 30.000 Einträgen. Gefilterte französische und deutsche ASCII-Formen dienen als Bausteine, nicht zur Ausspracheanalyse dieser Sprachen. Der Skill kann auch Wörter mit diakritischen Zeichen erklären.

`--profile general` markiert Wörter aus den mitgelieferten Schulwortlisten als vertraut. Das Standardprofil `raelon` berücksichtigt zusätzlich CET-4 und häufige französische und deutsche Formen. Das Profil legt die Markierungen und den englischen Grundwortschatz für `--chains` fest. Es misst nicht deinen Wortschatz. Der Skill kann beim Erstellen der Lernkarte einen markierten Vorschlag bevorzugen. `--json` liefert strukturierte Ausgabe. Eine Unterteilung kann eine Merkhilfe sein, ohne die Wortherkunft zu erklären. Beim Lautvergleich wird die Betonung ignoriert; auch andere Aussprachevarianten können einfließen. Prüfe vor der Verwendung als Merkhilfe die gemeinte Bedeutung und Aussprache.

Beim Verpacken des Skills auch `scripts/` und `references/` aufnehmen. Die [wortübergreifende Suche](scripts/anchors.py) nutzt vertraute Wörter aus `--anchors` und gespeicherte Vorschläge aus `--reuse`.

```bash
uv run --no-project --with wordfreq --with cmudict scripts/wordseg.py customer --anchors cute,stop,match,er --k 3
```

## Auswertung und Datenquellen

Laut [Forschungsprotokoll](research/RESEARCH_LOG.md) tauchten **27 von 28** zurückgehaltenen Wortpaaren in mindestens einer Suchrichtung in den Verwechslungshinweisen auf. Sechs Paare teilten mindestens ein Wort mit der Entwicklungs- oder Validierungsmenge. Das misst weder Treffer bei unbekanntem Wortschatz oder in beiden Richtungen noch die Richtigkeit der Erklärungen oder den Lernerfolg. In einem separaten Kurztest zeigte `fare` den Treffer `fair`; in den ersten vier Vorschlägen zu `fair` fehlte `fare`. Siehe [Wortpaare aus dem Test](research/listening_pairs.txt) und [Datenquellen](DATA_SOURCES.md).

## Quellen

- Balepur et al. (2024), [A SMART Mnemonic Sounds like “Glue Tonic”](https://aclanthology.org/2024.emnlp-main.786/).
- Lee, McNichols & Lan (2024), [Exploring Automated Keyword Mnemonics Generation](https://aclanthology.org/2024.findings-emnlp.316/).
- Wang, Thomas & Ouellette (1992), [Keyword Mnemonic and Retention of Second-Language Vocabulary Words](https://stars.library.ucf.edu/facultybib1990/601/).
