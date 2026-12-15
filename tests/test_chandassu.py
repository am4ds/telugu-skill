#!/usr/bin/env python3
"""Tests for tools/chandassu.py — stdlib unittest only.

Every verse below is a real classical line (public domain) that scans
under the standard laghu/guru rules. Run from the repo root:

    python3 -m unittest discover -s tests -v
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import chandassu as ch  # noqa: E402


class TestSyllabification(unittest.TestCase):
    def test_conjuncts_stay_with_onset(self):
        aks, w = ch.weights_of("మనోబుద్ధ్యహంకారచిత్తాని నాహం")
        self.assertEqual(aks, ["మ", "నో", "బు", "ద్ధ్య", "హం", "కా",
                               "ర", "చి", "త్తా", "ని", "నా", "హం"])
        self.assertEqual(w, "LGGLGGLGGLGG")

    def test_final_halant_is_coda(self):
        aks, w = ch.weights_of("పడున్")
        self.assertEqual(aks, ["ప", "డున్"])
        self.assertEqual(w, "LG")

    def test_ardhanusvara_is_not_guru(self):
        # పంపఁ జని: పఁ is laghu (see Mattebham test below, where the
        # metre only scans if ardhanusvara does not add weight).
        _, w = ch.weights_of("పంపఁ జని")
        self.assertEqual(w, "GLLL")

    def test_anusvara_and_visarga_are_guru(self):
        self.assertEqual(ch.weights_of("కంచు")[1], "GL")
        self.assertEqual(ch.weights_of("గః")[1], "G")

    def test_short_before_conjunct_is_guru(self):
        # పు in పుణ్యుడు is guru because ణ్య is a conjunct.
        self.assertEqual(ch.weights_of("పుణ్యుడు")[1], "GLL")

    def test_rejects_non_telugu(self):
        with self.assertRaises(ValueError):
            ch.split_aksharas("hello")


class TestVruttas(unittest.TestCase):
    def assertVerse(self, metre, lines):
        for i, r in enumerate(ch.check_verse(metre, lines)):
            self.assertTrue(r["ok"], "%s line %d: %s" % (metre, i + 1, r["detail"]))

    def test_utpalamala_classic_example(self):
        # The standard lakshana example verse.
        self.assertVerse("utpalamala", [
            "పుణ్యుడు రామచంద్రుడట పోయి ముదంబున గాంచె దండకా",
            "రణ్యము దాపసోత్తమ శరణ్యము నుద్దత బర్హిబర్హలా",
            "వణ్యము గౌతమీ విమల వాఃకణ పర్యటన ప్రభూత సా",
            "ద్గుణ్యము నుల్లసత్తరు నికుంజ వరేణ్యము నగ్రగణ్యమున్",
        ])

    def test_champakamala_peddana_manucharitram(self):
        # Allasani Peddana, Manucharitram (lines 1 and 3; line 2's final
        # syllable takes its weight from line 3's opening conjunct, so it
        # is not checked standalone — see README limitations).
        self.assertVerse("champakamala", [
            "అటజని కాంచె భూమిసురు డంబర చుంబి శిరస్సరజ్ఝరీ",
            "స్ఫుట నటనానుకూల పరిఫుల్ల కలాప కలాపి జాలమున్",
        ])

    def test_shardoolam_potana_bhagavatam(self):
        # Potana, opening verse, pada 2 (pada 1 ends mid-word: లోకర +
        # క్షైకారంభకు, so pada 1 standalone under-weighs its last syllable).
        self.assertVerse("shardoolam", [
            "క్షైకారంభకు భక్తపాలన కళాసంరంభకున్ దానవో",
        ])

    def test_mattebham_potana_bhagavatam(self):
        self.assertVerse("mattebham", [
            "సవరక్షార్థము దండ్రి పంపఁ జని విశ్వామిత్రుఁడుం దోడరా",
            "జవభిన్నార్యమ ఘోటకం గరవిరాజ త్ఖేటకం దాటకన్",
        ])

    def test_sragdhara_potana_bhagavatam(self):
        self.assertVerse("sragdhara", [
            "కూలున్ గుఱ్ఱంబులేనుంగులు ధరఁ గెడయుం గుప్పలై నుగ్గునూచై",
            "వ్రాలున్దేరుల్ హతంబై వడిఁబడు సుభటవ్రాతముల్ శోణితంబుల్",
        ])

    def test_bhujanga_prayatam_shankara(self):
        # Adi Shankaracharya, Nirvana Shatakam, in Telugu script.
        self.assertVerse("bhujanga-prayatam", [
            "మనోబుద్ధ్యహంకారచిత్తాని నాహం",
            "న చ శ్రోత్రజిహ్వే న చ ఘ్రాణనేత్రే",
        ])

    def test_totakam_shankara(self):
        # Totakashtakam, in Telugu script.
        self.assertVerse("totakam", [
            "విదితాఖిలశాస్త్రసుధాజలధే",
            "మహితోపనిషత్కథితార్థనిధే",
        ])

    def test_indravajra_lakshana_line(self):
        # The definition line itself, in Telugu script.
        self.assertVerse("indravajra", ["స్యాదింద్రవజ్రా యది తౌ జగౌ గః"])

    def test_upendravajra_lakshana_line(self):
        self.assertVerse("upendravajra", ["ఉపేంద్రవజ్రా జతజాస్తతో గౌ"])

    def test_mismatch_reports_position(self):
        r = ch.check_line("utpalamala",
                          "పుణ్యుడు రామచంద్రుడట పోయి ముదంబున గాంచె దండక")  # short final
        self.assertFalse(r["ok"])
        self.assertIn("akshara 20", r["detail"])


class TestJaatis(unittest.TestCase):
    def assertVerse(self, metre, lines):
        for i, r in enumerate(ch.check_verse(metre, lines)):
            self.assertTrue(r["ok"], "%s line %d: %s" % (metre, i + 1, r["detail"]))

    def test_ataveladi_vemana(self):
        self.assertVerse("ataveladi", [
            "ఉప్పు కప్పురంబు నొక్క పోలిక నుండు",
            "చూడ చూడ రుచుల జాడ వేరు",
            "పురుషులందు పుణ్య పురుషులు వేరయా",
            "విశ్వదాభిరామ వినుర వేమ",
        ])

    def test_tetageeti_textbook_line(self):
        self.assertVerse("tetageeti", [
            "జాతి మత వర్గ భేదంబు బాతి పెట్టి",
        ])

    def test_seesam_potana_bhagavatam(self):
        # Gana-count level only; ettugeeti not checked (README).
        self.assertVerse("seesam", [
            "మందార మకరంద మాధుర్యమున దేలు మధుపంబు వోవునే మదనములకు",
            "నిర్మల మందాకినీ వీచికల దూగు రాయంచ జనునె తరంగిణులకు",
        ])


if __name__ == "__main__":
    unittest.main()
