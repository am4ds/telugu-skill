# Scan report: the author's own drafts (honest results)

Two drafts from the author's Telugu Poems work were scanned with this
checker on 14 December 2026. Reported exactly as found — not adjusted.

## Champakamala draft (scaffold, awaiting the author's edits)

```text
line 1: PASS   మనసు నివాస ఆకస సమాన తలాపు సురాగ వారుణా
line 2: FAIL   కనులు విలాస వెలుగు వికాస కలాల నిరాగ నీరజా
               first mismatch at akshara 7 (వె): expected G, got L
line 3: PASS   తనువు నిరాగ చీకటి వితాన తలాపు సురాగ తారకా
line 4: PASS   మనసు సురాగ వారుణ సమాన నివాస తలాపు ఆకసా
```

Line 2's third gana needs bha (GLL); వెలుగు is LLL because వె is short.
A GLL word in that slot (e.g. కాంతులు is GLL? కాం G తు L లు L — yes)
would repair the metre; the choice of image is the author's.

## Utpalamala draft ("పచ్చని పండుటాకులు", awaiting the author's correction)

```text
line 1: FAIL   పచ్చని పండుటాకులు తొలఁగుచు గాలికి తోడుగా పడున్
               first mismatch at akshara 10 (లఁ): expected G, got L
line 2: FAIL   అచ్చట రాలు యాకులు మెలఁగుచు చేయిని జాచి పట్టునా
               first mismatch at akshara 10 (లఁ): expected G, got L
line 3: PASS   వచ్చుచు నూత్న అంకురము ఆశ జనించెను ధాత్రి శోభతో
line 4: PASS   అచ్చము తత్త్వమే ప్రకృతి ఆ వ్యతిరేకము గాదు ధర్మమే
```

Cause: the earlier hand-checker used for this draft counted ardhanusvara
(ఁ) as guru. It is not — classical lines such as Potana's Mattebham
"దండ్రి పంపఁ జని" only scan if పఁ is laghu (see the test suite).
So తొలఁగుచు / మెలఁగుచు leave akshara 10 light where Utpalamala needs
guru. The draft needs a different word in that slot; flagged for the
author rather than silently rewritten.
