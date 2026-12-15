# Worked example: checking a verse line by line

Vemana's Ataveladi on salt and camphor, checked with the bundled tool:

```bash
python3 tools/chandassu.py check --metre ataveladi \
  "ఉప్పు కప్పురంబు నొక్క పోలిక నుండు" \
  "చూడ చూడ రుచుల జాడ వేరు" \
  "పురుషులందు పుణ్య పురుషులు వేరయా" \
  "విశ్వదాభిరామ వినుర వేమ"
```

Real output:

```text
line 1: PASS
  ఉప్పు కప్పురంబు నొక్క పోలిక నుండు
  ఉ ప్పు క ప్పు రం బు నొ క్క పో లి క నుం డు
  G L G L G L G L G L L G L
  ganas: ha ha ha ra sala
line 2: PASS
  చూడ చూడ రుచుల జాడ వేరు
  చూ డ చూ డ రు చు ల జా డ వే రు
  G L G L L L L G L G L
  ganas: ha ha na ha ha
line 3: PASS
  పురుషులందు పుణ్య పురుషులు వేరయా
  పు రు షు లం దు పు ణ్య పు రు షు లు వే ర యా
  L L L G L G L L L L L G L G
  ganas: na ha ha nala ra
line 4: PASS
  విశ్వదాభిరామ వినుర వేమ
  వి శ్వ దా భి రా మ వి ను ర వే మ
  G L G L G L L L L G L
  ganas: ha ha ha na ha
OVERALL: PASS (ataveladi)
```

Reading it: odd lines segment into 3 surya ganas + 2 indra ganas, even
lines into 5 surya ganas — exactly the Ataveladi definition. `ha` (హ,
also called gala) is the GL surya gana; `na` is LLL.

## When a line fails

The checker names the first mismatch so you fix one word, not the line:

```bash
$ python3 tools/chandassu.py check --metre utpalamala \
    "పుణ్యుడు రామచంద్రుడట పోయి ముదంబున గాంచె దండక"
line 1: FAIL
  పుణ్యుడు రామచంద్రుడట పోయి ముదంబున గాంచె దండక
  పు ణ్యు డు రా మ చం ద్రు డ ట పో యి ము దం బు న గాం చె దం డ క
  G L L G L G L L L G L L G L L G L G L L
  G L L G L G L L L G L L G L L G L G L G  (expected)
  first mismatch at akshara 20 (క): expected G, got L
OVERALL: FAIL (utpalamala)
```

The final క needs to be guru — దండకా, as the classical line has it.
