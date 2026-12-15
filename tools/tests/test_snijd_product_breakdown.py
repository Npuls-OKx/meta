"""Testgevallen voor tools/scripts/snijd-product-breakdown.py.

Een uitsnede moet het product op naam vinden, binnen de plaat blijven en de bron ongemoeid laten.
"""

import importlib.util
import unittest
from pathlib import Path

WORTEL = Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location(
    "snijd_pb", WORTEL / "tools/scripts/snijd-product-breakdown.py")
snijd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(snijd)

BRON = snijd.BRON.read_text(encoding="utf-8")


class VakkenTests(unittest.TestCase):
    def test_given_the_plate_when_boxes_are_read_then_known_products_are_found(self):
        namen = [v["naam"] for v in snijd.vakken(BRON)]
        self.assertIn("Leerroutes", namen)
        self.assertIn("Koppelvlakspecificaties", namen)

    def test_given_a_multiline_title_when_boxes_are_read_then_the_lines_are_joined(self):
        namen = [v["naam"] for v in snijd.vakken(BRON)]
        self.assertIn("Leerroute scenario uitwerking in het informatiemodel", namen)


class ZoekTests(unittest.TestCase):
    def test_given_an_exact_name_when_searched_then_it_wins_over_a_prefix(self):
        vak = snijd.zoek(snijd.vakken(BRON), "leerroute scenario")
        self.assertEqual(vak["naam"], "Leerroute scenario")

    def test_given_an_unknown_name_when_searched_then_it_fails(self):
        with self.assertRaises(ValueError):
            snijd.zoek(snijd.vakken(BRON), "Bestaat niet")


class VensterTests(unittest.TestCase):
    def test_given_a_group_when_cropped_then_the_window_keeps_the_ratio_inside_the_plate(self):
        plaat = snijd.doek(BRON)
        groep = [snijd.zoek(snijd.vakken(BRON), "Leerroutes")]
        x, y, b, h = snijd.venster(groep, plaat, verhouding=2.0)
        self.assertAlmostEqual(b / h, 2.0, places=1)
        self.assertGreaterEqual(x, plaat[0])
        self.assertLessEqual(y + h, plaat[1] + plaat[3] + 0.1)


class UitsnedeTests(unittest.TestCase):
    def test_given_a_group_when_cut_then_both_files_carry_the_marker_and_the_source_is_untouched(self):
        voor = snijd.BRON.read_text(encoding="utf-8")
        groot, klein = snijd.maak_uitsnede(voor, ["Leerroutes+Persona's"])
        self.assertIn('id="okx-markering"', groot)
        self.assertIn('id="okx-markering"', klein)
        self.assertEqual(voor, snijd.BRON.read_text(encoding="utf-8"))

    def test_given_a_route_when_drawn_then_each_group_gets_a_number(self):
        route = snijd.maak_route(BRON, ["Leerroutes", "Interactieketens"], vanaf=5)
        self.assertIn(">5</text>", route)
        self.assertIn(">6</text>", route)


if __name__ == "__main__":
    unittest.main()
