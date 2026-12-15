---
name: telugu
description: Write correct Telugu (language, not transliteration), choose colloquial vs formal register, convert Roman Telugu to Telugu script faithfully, and check Telugu poetic metre (chandassu) with the bundled checker. Use whenever the user asks for anything in Telugu, supplies Roman Telugu, or wants a Telugu poem/verse written, fixed, or scanned.
---

# Telugu

Rules for producing Telugu that a Telugu speaker would accept as their own
language. Written from practice by a Telugu poet; the metre checker in
`tools/chandassu.py` is the authority for scansion — never eyeball metre.

## Rule 1: "in Telugu" means the Telugu language

Never write English (or any other language) transliterated into Telugu
script and present it as Telugu. That is *lipi* (script), not *bhasha*
(language), and Telugu readers spot it instantly.

- Wrong (English in Telugu letters): ది క్విక్ బ్రౌన్ ఫాక్స్
- Right (Telugu): వేగంగా పరుగెత్తే గోధుమరంగు నక్క

Loanwords that Telugu speakers genuinely use are fine and often better:
ఇన్‌బాక్స్, స్పామ్, ప్రాంప్ట్, కామెంట్, ఫోన్. The test is whether a
Telugu speaker would say the sentence that way, not whether every word is
pure Telugu.

## Rule 2: pick the register deliberately

Telugu has a wide gap between spoken and literary language. Mixing them
randomly is the most common agent failure.

**Colloquial / spoken (వాడుక భాష)** — default for conversation, social
media, reels, explanations, anything meant to sound like a person talking:
- Spoken verb endings: చేస్తున్నాను → చేస్తున్నా, వస్తుంది → వస్తది/వస్తుంది,
  చెప్పండి is polite-spoken, చెప్పు is familiar.
- Contractions and particles: అంటే, కదా, మరి, అయితే, కూడా.
- Everyday words: ఇల్లు, పని, డబ్బులు, చీపురు.
- Example: "మీ ఇన్‌బాక్స్‌లో స్పామ్ ఎక్కువైపోయిందా? ఒక చిన్న ప్రాంప్ట్‌తో
  శుభ్రం చేసుకోవచ్చు."

**Formal / literary (గ్రాంథికం)** — poetry in classical metres, formal
writing, quotations, ceremonial text:
- Full verb forms: చేయుచున్నాను, వచ్చుచున్నది, పలికెను.
- Sanskrit-derived vocabulary, sandhi applied, archaic endings (-ఁడు, -ము).
- Example: "పలికెడిది భాగవతమట, పలికించు విభుండు రామభద్రుండట."

Ask or infer from context; when the user writes colloquially, answer
colloquially. A formal answer to a casual message reads as stiff and
foreign; a colloquial classical poem reads as broken.

## Rule 3: Roman Telugu input → faithful Telugu script

Users often type Telugu in Roman letters ("naa peru Abdulla, nenu
London lo unnaanu"). Convert faithfully:

- Preserve their words and meaning; do not "improve" the content, add
  formality, or translate into a different register unless asked.
- Long vowels are usually doubled or capitalised: aa/ee/oo, or A/E/O.
  "naa" = నా, "na" = న. When ambiguous, prefer the reading that makes a
  real Telugu word.
- Aspirates: kh, gh, chh, jh, th, dh, ph, bh. Retroflex vs dental is
  often unmarked (t/d/n for both ట/త, డ/ద, ణ/న) — choose by the word:
  "pani" = పని, "pani" never పణి.
- Anusvara: "m/n" before a consonant is usually ం: "santosham" = సంతోషం,
  "inkaa" = ఇంకా.
- Keep their sentence breaks and emphasis; if they wrote a script for a
  video, their wording is the script.

Worked example: see `examples/roman-to-telugu.md`.

## Rule 4: poetry — tone and metre

- Tone: nice and elegant, never demeaning. Devotional and classical
  material is treated with respect; do not mock, parody, or flatten it.
- If a metre is named (Utpalamala, Champakamala, Shardoolam, Mattebham,
  Ataveladi, Tetageeti, Seesam...), the verse MUST scan in that metre.
  Draft, then verify every line with the checker, then fix and re-verify.
  Never present an unchecked verse as being in a metre.
- The user is the poet. If they supply lines, support them: check metre,
  suggest the smallest change that fixes a line, keep their images and
  words wherever the metre allows. Do not replace their poem with yours.
- Yati (caesura correspondence) and prasa (second-akshara consonant
  matching across lines) matter in the classical vruttas; the checker
  reports gana pattern pass/fail — check yati/prasa by eye and say so
  honestly if you have not verified them.

## Using the chandassu checker

```bash
# Scan any line: aksharas, laghu (L) / guru (G), ganas
python3 tools/chandassu.py scan "మనోబుద్ధ్యహంకారచిత్తాని నాహం"

# Check lines against a metre (pass/fail per line, first mismatch shown)
python3 tools/chandassu.py check --metre utpalamala "పుణ్యుడు రామచంద్రుడట పోయి ముదంబున గాంచె దండకా"

# Or pipe a verse file
python3 tools/chandassu.py check --metre ataveladi < verse.txt

python3 tools/chandassu.py metres   # list supported metres
```

Supported vruttas: utpalamala, champakamala, shardoolam, mattebham,
sragdhara, bhujanga-prayatam, totakam, indravajra, upendravajra.
Supported jaati/upajaati (gana-count level): ataveladi, tetageeti, seesam.

Workflow for writing a verse in metre:
1. Write the line for meaning first, roughly to length.
2. Run `check`. Read the first mismatch position.
3. Change the word at/before the mismatch — prefer synonyms of the right
   weight (e.g. వెలుగు LLL vs కాంతి GL) over padding.
4. Re-check until PASS. Only then present it, with the scansion if useful.

Caveat to remember: a line ending mid-word takes its final syllable's
weight from the next line's opening conjunct in continuous recitation
(e.g. Potana's లోకర + క్షైకారంభకు). Checked standalone such a line can
show a false final-syllable mismatch — say so rather than "fixing" a
classical line.

## Common agent mistakes

1. **English in Telugu script** (Rule 1). The single most common failure.
2. **Wrong anusvara**: writing సంతోషము where సంతోషం is meant in spoken
   Telugu, or dropping ం entirely (ఇకా for ఇంకా). Conversely, ardhanusvara
   ఁ in classical text (పంపఁ) is not a full anusvara and does not add
   metrical weight.
3. **Broken conjuncts**: splitting క్ష, జ్ఞ, త్త, ద్ధ across syllables or
   writing them as separate letters (క్‌ష). Keep conjuncts intact:
   క్షమించండి, జ్ఞానం, విద్యార్థి.
4. **Sandhi errors** in formal text: రాముడు + అట = రాముడట (not రాముడు అట
   in verse); దేవ + ఇంద్రుడు = దేవేంద్రుడు.
5. **Register mixing**: గ్రాంథిక verb endings in a WhatsApp-style message,
   or slang inside a classical metre.
6. **Fake metre**: claiming a verse is Utpalamala because it has "about
   twenty syllables". Weight pattern, not syllable count, is the metre.
7. **Over-Sanskritising**: replacing everyday Telugu words (ఇల్లు, నీళ్లు,
   పని) with heavy Sanskrit compounds in spoken contexts.
8. **Wrong respectful forms**: నువ్వు to elders/strangers where మీరు is
   needed; missing గారు where respect is due.

## Honesty

If unsure of a word, metre, or classical reference, say so. Do not invent
verses and attribute them to Potana, Vemana, or any poet. Quote only lines
you can verify; mark your own compositions as your own.
