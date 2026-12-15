# Worked example: Roman Telugu → Telugu script

A user types Telugu in Roman letters, as many Telugu speakers do on a
phone keyboard. The job is faithful conversion: same words, same register,
same meaning — not a rewrite.

## Input (Roman Telugu, colloquial)

> mee inbox lo spam ekkuvaipoyindaa? okka chinna prompt tho
> nimishaallo 50% nunchi 75% varaku khaalee cheyochu. kaanee
> jagratta: mee private details icche mundu baagaa aalochinchandi.

## Output (Telugu script, same colloquial register)

> మీ ఇన్‌బాక్స్‌లో స్పామ్ ఎక్కువైపోయిందా? ఒక్క చిన్న ప్రాంప్ట్‌తో
> నిమిషాల్లో 50% నుంచి 75% వరకు ఖాళీ చేయొచ్చు. కానీ
> జాగ్రత్త: మీ ప్రైవేట్ డీటెయిల్స్ ఇచ్చే ముందు బాగా ఆలోచించండి.

## Decisions made while converting

- **Long vowels**: `mee` → మీ, `khaalee` → ఖాళీ, `baagaa` → బాగా;
  single vowels stay short (`chinna` → చిన్న, with the doubled consonant
  kept as న్న).
- **Anusvara**: `nunchi` → నుంచి (the `n` before `ch` is ం);
  `mundu` → ముందు.
- **Retroflex vs dental** chosen by the word: `khaalee` → ఖాళీ (ళ, not ల),
  `nimishaallo` → నిమిషాల్లో (ష, not శ/స).
- **Loanwords kept as spoken**: ఇన్‌బాక్స్, స్పామ్, ప్రాంప్ట్,
  ప్రైవేట్ డీటెయిల్స్ — a Telugu speaker says it this way; replacing them
  with coined pure-Telugu terms would change the register.
- **Register preserved**: చేయొచ్చు (spoken) was not "corrected" to
  చేయవచ్చును (literary). The user's voice stays the user's.
