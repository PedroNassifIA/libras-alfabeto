import json
import re
import unittest
from importlib import resources

import libras_alfabeto as la


def _raw():
    text = resources.files("libras_alfabeto").joinpath("data").joinpath("alfabeto.json").read_text(encoding="utf-8")
    return json.loads(text)


class DatasetTest(unittest.TestCase):
    def test_has_27_letters(self):
        self.assertEqual(len(la.LETTERS), 27)

    def test_letters_are_a_to_z_plus_c_cedilla(self):
        expected = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ") | {"Ç"}
        self.assertEqual({item.letter for item in la.LETTERS}, expected)

    def test_indexes_are_1_to_27_without_gaps(self):
        self.assertEqual([item.index for item in la.LETTERS], list(range(1, 28)))

    def test_c_cedilla_comes_right_after_c(self):
        order = [item.letter for item in la.LETTERS]
        self.assertEqual(order.index("Ç"), order.index("C") + 1)

    def test_exactly_the_seven_letters_with_movement(self):
        moving = [item.letter for item in la.letters_with_movement()]
        self.assertEqual(sorted(moving), sorted(["Ç", "H", "J", "K", "X", "Y", "Z"]))

    def test_static_and_moving_cover_everything(self):
        self.assertEqual(len(la.static_letters()) + len(la.letters_with_movement()), 27)

    def test_minimal_pairs_use_known_letters(self):
        known = {item.letter for item in la.LETTERS}
        for pair in la.MINIMAL_PAIRS:
            self.assertEqual(len(set(pair.letters)), 2)
            self.assertTrue(set(pair.letters) <= known, pair)
            self.assertTrue(pair.description_pt and pair.description_en)

    def test_every_source_is_https_and_described(self):
        self.assertTrue(la.SOURCES)
        for source in la.SOURCES:
            self.assertTrue(source.url.startswith("https://"), source.url)
            self.assertTrue(source.title and source.used_for)

    def test_cites_an_official_ines_source(self):
        ines = [s for s in la.SOURCES if s.kind == "official" and "INES" in s.publisher]
        self.assertTrue(ines)
        self.assertTrue(any(s.url.endswith(".ines.gov.br/") for s in ines))

    def test_raw_json_has_no_unexpected_keys(self):
        raw = _raw()
        allowed = {"letter", "index", "has_movement"}
        for item in raw["letters"]:
            self.assertEqual(set(item), allowed)

    def test_dataset_has_no_email_addresses(self):
        text = json.dumps(_raw(), ensure_ascii=False)
        self.assertIsNone(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text))


class LookupTest(unittest.TestCase):
    def test_get_letter_is_case_insensitive(self):
        self.assertEqual(la.get_letter("a"), la.get_letter("A"))
        self.assertEqual(la.get_letter("ç").letter, "Ç")

    def test_get_letter_rejects_unknown(self):
        with self.assertRaises(KeyError):
            la.get_letter("1")
        with self.assertRaises(ValueError):
            la.get_letter("AB")

    def test_is_letter(self):
        self.assertTrue(la.is_letter("z"))
        self.assertFalse(la.is_letter("á"))
        self.assertFalse(la.is_letter(""))

    def test_movement_flags(self):
        self.assertTrue(la.get_letter("J").has_movement)
        self.assertTrue(la.get_letter("A").is_static)

    def test_minimal_pairs_for(self):
        partners = {p for pair in la.minimal_pairs_for("v") for p in pair.letters} - {"V"}
        self.assertEqual(partners, {"U", "W"})
        self.assertEqual(la.minimal_pairs_for("A"), [])


class SpellTest(unittest.TestCase):
    def letters(self, words):
        return ["".join(item.letter for item in word) for word in words]

    def test_spell_simple_word(self):
        self.assertEqual(self.letters(la.spell("Libras")), ["LIBRAS"])

    def test_spell_keeps_c_cedilla(self):
        self.assertEqual(self.letters(la.spell("maçã", strict=False)), ["MAÇA"])

    def test_spell_splits_words(self):
        self.assertEqual(self.letters(la.spell("oi  tudo bem")), ["OI", "TUDO", "BEM"])

    def test_spell_strict_rejects_accents_and_digits(self):
        with self.assertRaises(ValueError):
            la.spell("mão")
        with self.assertRaises(ValueError):
            la.spell("R2D2")

    def test_spell_lenient_drops_unknown(self):
        self.assertEqual(self.letters(la.spell("Mãozinha!", strict=False)), ["MAOZINHA"])
        self.assertEqual(la.spell("123 ?", strict=False), [])


if __name__ == "__main__":
    unittest.main()
