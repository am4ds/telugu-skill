# Telugu skill for AI agents

An agent skill (`SKILL.md`) that teaches AI coding/personal agents to write
correct Telugu — the language, not English transliterated into Telugu
script — plus a dependency-free Telugu prosody (**chandassu**) checker
that scans verses against classical metres.

Built by a Telugu poet who kept watching agents break Telugu: wrong
register, broken conjuncts, and verses claimed to be in Utpalamala that
did not scan. The rules in `SKILL.md` are the corrections; the checker is
the proof.

## What's inside

| Path | What |
|---|---|
| `SKILL.md` | The skill: language-vs-script rule, colloquial vs formal register, Roman Telugu conversion, poetry tone, common agent mistakes |
| `tools/chandassu.py` | Stdlib-only Python CLI: syllabify, weigh laghu/guru, group ganas, check metres |
| `tests/test_chandassu.py` | unittest suite; every metre verified against real classical lines |
| `examples/` | Roman→Telugu conversion, a verse checked line by line, an honest scan of the author's own drafts |

## Install

This is a plain skill folder. Copy it wherever your agent loads skills:

```bash
git clone https://github.com/am4ds/telugu-skill.git
cp -r telugu-skill ~/.muse/skills/telugu        # Muse Code (example path)
cp -r telugu-skill ~/.claude/skills/telugu      # Claude Code (example path)
```

Adjust the destination to your agent's skill directory; the folder just
needs `SKILL.md` at its root with `tools/` beside it. No dependencies:
the checker runs on Python 3 standard library alone.

## Usage

```bash
# Scan a line: aksharas, weights (L = laghu, G = guru), ganas
$ python3 tools/chandassu.py scan "మనోబుద్ధ్యహంకారచిత్తాని నాహం"
మనోబుద్ధ్యహంకారచిత్తాని నాహం
  aksharas (12): మ నో బు ద్ధ్య హం కా ర చి త్తా ని నా హం
  weights:       L G G L G G L G G L G G
  ganas:         ya(య) ya(య) ya(య) ya(య)

# Check a verse against a metre
$ python3 tools/chandassu.py check --metre utpalamala \
    "పుణ్యుడు రామచంద్రుడట పోయి ముదంబున గాంచె దండకా"
line 1: PASS
  పుణ్యుడు రామచంద్రుడట పోయి ముదంబున గాంచె దండకా
  పు ణ్యు డు రా మ చం ద్రు డ ట పో యి ము దం బు న గాం చె దం డ కా
  G L L G L G L L L G L L G L L G L G L G
  G L L G L G L L L G L L G L L G L G L G  (expected)
  matches utpalamala (bha-ra-na-bha-bha-ra-va)
OVERALL: PASS (utpalamala)

# Jaati metres too; stdin works for whole verses
$ python3 tools/chandassu.py check --metre ataveladi < verse.txt
```

Exit code is 0 on PASS, 1 on FAIL, so it drops into scripts and CI.

## Supported metres

Vruttas (exact laghu/guru pattern per line):

| Metre | తెలుగు | Ganas | Aksharas/line | Verified against |
|---|---|---|---|---|
| utpalamala | ఉత్పలమాల | bha-ra-na-bha-bha-ra-va | 20 | classical lakshana example verse |
| champakamala | చంపకమాల | na-ja-bha-ja-ja-ja-ra | 21 | Peddana, *Manucharitram* |
| shardoolam | శార్దూలం | ma-sa-ja-sa-ta-ta-ga | 19 | Potana, *Bhagavatam* opening |
| mattebham | మత్తేభం | sa-bha-ra-na-ma-ya-va | 20 | Potana, *Bhagavatam* |
| sragdhara | స్రగ్ధర | ma-ra-bha-na-ya-ya-ya | 21 | Potana, *Bhagavatam* |
| bhujanga-prayatam | భుజంగ ప్రయాతం | ya-ya-ya-ya | 12 | Shankaracharya, *Nirvana Shatakam* |
| totakam | తోటకం | sa-sa-sa-sa | 12 | *Totakashtakam* |
| indravajra | ఇంద్రవజ్రం | ta-ta-ja-ga-ga | 11 | lakshana definition line |
| upendravajra | ఉపేంద్రవజ్రం | ja-ta-ja-ga-ga | 11 | lakshana definition line |

Jaati/upajaati (gana-count level: surya/indra segmentation):

| Metre | తెలుగు | Structure | Verified against |
|---|---|---|---|
| ataveladi | ఆటవెలది | odd lines 3 surya + 2 indra; even lines 5 surya | Vemana |
| tetageeti | తేటగీతి | 1 surya + 2 indra + 2 surya | textbook example line |
| seesam | సీసం | 6 indra + 2 surya per line | Potana, *Bhagavatam* |

Laghu/guru rules: long vowel, anusvara (ం) or visarga (ః), short vowel
before a conjunct, and halant-closed syllables are guru; ardhanusvara (ఁ)
does not add weight. See the module docstring for details.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

19 tests, all passing. Test verses are public-domain classical lines;
each one genuinely scans under the implemented rules.

## Limitations (honest list)

- **Yati and prasa are not enforced.** Yati positions are listed for the
  great vruttas, but pass/fail is the gana pattern (and gana counts for
  jaatis). A verse can PASS here and still break yati/prasa rules.
- **Seesam's ettugeeti** (the closing geeti) is not checked.
- **Line-final weight across lines:** classical padas often end mid-word;
  the last syllable's weight can depend on the next line's opening
  conjunct (e.g. Potana's లోకర + క్షైకారంభకు). Checked standalone, such
  a line may show a false final mismatch.
- **Jaati segmentation is permissive:** any valid surya/indra segmentation
  passes, which can accept a segmentation a traditionalist would not
  choose (yati placement in jaatis is not checked).
- **Not yet supported:** kandam, dvipada, taruvoja, akkara, utsaha,
  dandakam, and the many other vruttas. They are omitted rather than
  approximated.
- Rare classical licences (e.g. optional laghu before certain conjuncts)
  are not modelled.

## Licence

MIT — see `LICENSE`. Classical verses quoted in tests/examples are public
domain.
