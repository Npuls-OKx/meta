"""Testgevallen voor fase 4 van de leerroute-uitwerking van Jochem (issue #610).

Drie soorten: de inleiding per fase in de generator, grijs door overerving in de tekenaar,
en per business-eis (BE-1 tot en met BE-5) een toets op de echte regeltabel.
"""

import importlib.util
import json
import unittest
from pathlib import Path

WORTEL = Path(__file__).resolve().parent.parent.parent
MAP = WORTEL / "architecture/model/informatiemodel"
REGELS = MAP / "leerroute-uitwerking-model-lr1.json"
SCHEMA = MAP / "leerroute-uitwerking-model-lr1.schema.json"
MODEL = MAP / "informatiemodel.json"
CONCEPT = MAP / "conceptplaat-onderwijsontwerp.json"


def laad(naam, pad):
    spec = importlib.util.spec_from_file_location(naam, WORTEL / pad)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gv = laad("genereer_lr1_fase4", "tools/scripts/genereer-leerroute-uitwerking-model-lr1.py")
tv = laad("teken_lr1_fase4", "tools/scripts/teken-leerroute-uitwerking-model.py")
cv = laad("controleer_lr1_fase4", "tools/scripts/controleer-leerroute-uitwerking-model.py")

TREDEN = ["Detailleren", "Groepen bijwerken", "Fijnmazig plannen", "Conceptrooster", "Roosteren", "Verdelen"]


def tabel():
    return json.loads(REGELS.read_text(encoding="utf-8"))


def fase4(t):
    return [r for r in t["regels"] if r["fase"] == 4]


def items(lijst):
    for it in lijst:
        if "type" in it:
            yield it
            yield from items(it.get("kinderen", []))


class InleidingTests(unittest.TestCase):
    def fase(self, **extra):
        return {"nummer": 4, "naam": "Roosteren", "bron": "ks", "stappen": ["Roosteren"], "verwacht": ["Lesgroep"], **extra}

    def test_given_fase_with_inleiding_when_section_built_then_inleiding_precedes_the_chips(self):
        # given
        f = self.fase(inleiding="Fase 4 maakt het onderwijs uitvoerbaar.\n\n| Stap | Beelden |\n|---|---|\n| Roosteren | F4-08 |")
        # when
        tekst = gv.fase_sectie(f, [], [])
        # then
        self.assertIn("Fase 4 maakt het onderwijs uitvoerbaar.", tekst)
        self.assertIn("| Roosteren | F4-08 |", tekst)
        self.assertLess(tekst.index("uitvoerbaar"), tekst.index("**Ontstaat:**"))

    def test_given_fase_without_inleiding_when_section_built_then_heading_directly_followed_by_chips(self):
        # given
        f = self.fase()
        # when
        tekst = gv.fase_sectie(f, [], [])
        # then
        self.assertTrue(tekst.startswith("## Fase 4: Roosteren\n\n**Ontstaat:**"), tekst[:80])

    def test_given_inleiding_and_conceptplaat_alias_when_validated_then_schema_accepts_them(self):
        # given
        t = tabel()
        # when
        fouten, _ = cv.schemavalidatie(t, SCHEMA)
        # then
        self.assertEqual(fouten, [])
        self.assertTrue(next(f for f in t["fasen"] if f["nummer"] == 4).get("inleiding"))
        self.assertIn("conceptplaat", json.loads(SCHEMA.read_text(encoding="utf-8"))["properties"]["scope_uitzonderingen"]["items"]["properties"])


class GrijsDoorOverervingTests(unittest.TestCase):
    def blok(self):
        r = {"scope_uitzonderingen": [{"objecttype": "Les specificatie", "motivering": "besluit",
                                       "conceptplaat": "Les specificatie / toets specificatie"}],
             "regels": [
                 {"fase": 4, "stap": "Detailleren", "soort": "ontstaat", "wie": "ontwikkelaar", "objecttype": "Les specificatie", "instantie": "Les 1", "bron": "b"},
                 {"fase": 4, "stap": "Detailleren", "soort": "ontstaat", "wie": "ontwikkelaar", "objecttype": "Toetsinstrument", "instantie": "Formulier",
                  "plaat": "onderwijsontwerp", "aanname": True, "bron": "b",
                  "relatie": {"soort": "Aggregation", "van": "Les specificatie / toets specificatie", "naar": "Toetsinstrument", "nesting": True}},
                 {"fase": 4, "stap": "Detailleren", "soort": "ontstaat", "wie": "ontwikkelaar", "objecttype": "Leeruitkomst", "instantie": "Voert gesprek", "bron": "b",
                  "relatie": {"soort": "Aggregation", "van": "Les specificatie", "naar": "Leeruitkomst", "nesting": True}},
                 {"fase": 4, "stap": "Detailleren", "soort": "ontstaat", "wie": "ontwikkelaar", "objecttype": "Toets", "instantie": "Check",
                  "plaat": "onderwijsontwerp", "aanname": True, "bron": "b",
                  "relatie": {"soort": "Association", "van": "Toetsinstrument", "naar": "Toets", "label": "hangt aan", "instantie": "Formulier"}},
                 {"fase": 4, "stap": "Detailleren", "soort": "ontstaat", "wie": "ontwikkelaar", "objecttype": "Toetsvorm", "instantie": "Los",
                  "plaat": "onderwijsontwerp", "aanname": True, "bron": "b"}]}
        (blok,) = tv.groepeer(r)
        return {it["type"]: it for it in items(blok["objecten"])}

    def test_given_concept_child_nested_under_out_of_scope_type_via_alias_when_grouped_then_child_is_grey(self):
        # given / when
        alle = self.blok()
        # then
        self.assertTrue(alle["Toetsinstrument"].get("grijs"))

    def test_given_informatiemodel_child_under_out_of_scope_type_when_grouped_then_keeps_own_scope(self):
        # given / when
        alle = self.blok()
        # then
        self.assertFalse(alle["Leeruitkomst"].get("grijs"))

    def test_given_concept_object_related_to_grey_concept_object_when_grouped_then_inherits_grey(self):
        # given / when
        alle = self.blok()
        # then
        self.assertTrue(alle["Toets"].get("grijs"))
        self.assertFalse(alle["Toetsvorm"].get("grijs"))

    def test_given_grey_concept_object_when_drawn_then_fill_is_grey(self):
        # given
        it = {"type": "Toets", "instantie": "Check", "plaat": "onderwijsontwerp", "aanname": True, "grijs": True}
        # when
        kleur = tv._kleur(it, set())
        # then
        self.assertIn(tv.GRIJS, kleur)


class FaseVierBusinessEisenTests(unittest.TestCase):
    def test_be1_given_fase_4_when_read_then_six_steps_in_order_and_each_row_on_a_step(self):
        # given
        t = tabel()
        # when
        f = next(x for x in t["fasen"] if x["nummer"] == 4)
        # then
        self.assertEqual(f["stappen"], TREDEN)
        self.assertEqual({r["stap"] for r in fase4(t)} - set(TREDEN), set())
        self.assertEqual(f["naam"], "Detailleren, plannen en roosteren")

    def test_be2_given_detailleren_when_read_then_the_design_comes_from_fase_1(self):
        # given
        t = tabel()
        # when
        herkomst = {r["herkomst"] for r in fase4(t) if r["beeld_id"] == "F4-01" and r["soort"] == "bestaat"}
        # then
        self.assertTrue(herkomst)
        self.assertTrue(all(h.startswith("F1-") for h in herkomst), herkomst)

    def test_be2_given_groepen_bijwerken_when_read_then_plaatsingsgroep_from_f2_08(self):
        # given
        t = tabel()
        # when
        rijen = [r for r in fase4(t) if r["beeld_id"] == "F4-04"]
        # then
        self.assertIn(("Plaatsingsgroep", "F2-08"), {(r["objecttype"], r.get("herkomst")) for r in rijen if r["soort"] == "bestaat"})
        self.assertTrue(all(r["toestand"] == "bevestigd" for r in rijen if r["soort"] == "verandert" and r["objecttype"] == "Planningsgroep"))

    def test_be3_given_resultaatstructuur_when_streamed_then_only_in_f2_10_and_no_return_from_rooster(self):
        # given
        t = tabel()
        # when
        svs = [r["beeld_id"] for r in t["regels"] if r["soort"] == "stroomt" and r.get("van") == "Onderwijscatalogus"
               and r.get("naar") == "Student volg systeem (SVS)"]
        terug = [r["beeld_id"] for r in fase4(t) if r["soort"] == "stroomt" and r.get("van") == "Roostersysteem"
                 and r.get("naar") == "Planningssysteem"]
        # then
        self.assertEqual(set(svs), {"F2-10"})
        self.assertEqual(terug, [])

    def test_be4_given_roosteren_when_read_then_every_changed_lesgroep_is_geroosterd(self):
        # given
        t = tabel()
        # when
        lesgroepen = [r for r in fase4(t) if r["beeld_id"] == "F4-08" and r["objecttype"] == "Lesgroep" and r["soort"] == "verandert"]
        # then
        self.assertTrue(lesgroepen)
        self.assertTrue(all(r.get("toestand") == "geroosterd" for r in lesgroepen))

    def test_be5_given_fijnmazig_plannen_when_read_then_each_lokaaltype_follows_the_onderwijsvorm_of_its_own_specification(self):
        # given
        rijen = [r for r in fase4(tabel()) if r["beeld_id"] == "F4-05"]
        vormen = {r["instantie"]: r for r in rijen if r["objecttype"] == "Onderwijsvorm"}
        specificaties = {r["instantie"] for r in rijen if r["objecttype"] == "Leeronderdeel specificatie"}
        # when
        lokaaltypen = [r for r in rijen if r["objecttype"] == "Onderwijslocatie type"]
        # then
        self.assertEqual(len(lokaaltypen), 2)
        gebruikt = [r["relatie"]["instantie"] for r in lokaaltypen]
        self.assertEqual(len(set(gebruikt)), len(lokaaltypen), "elk lokaaltype hangt aan een eigen onderwijsvorm")
        for lt in lokaaltypen:
            vorm = vormen[lt["relatie"]["instantie"]]
            self.assertEqual(vorm["herkomst"], "F2-01")
            self.assertIn(vorm["relatie"]["instantie"], specificaties)
        # het practicum in de leerapotheek hoort bij medicatiebewaking, de simulatieruimte bij de baliegesprekken
        verwacht = {"Simulatieruimte": "Baliegesprekken", "Leerapotheek": "Medicatiebewaking"}
        for lt in lokaaltypen:
            sleutel = next(k for k in verwacht if lt["instantie"].startswith(k))
            self.assertTrue(vormen[lt["relatie"]["instantie"]]["relatie"]["instantie"].startswith(verwacht[sleutel]),
                            lt["instantie"])

    def test_be2_given_roosteren_when_read_then_the_verbintenis_op_de_eenheid_arises_there(self):
        # given
        t = tabel()
        # when
        ontstaat = [r["beeld_id"] for r in t["regels"] if r["objecttype"] == "Onderwijseenheid aanbod verbintenis"
                    and r["soort"] == "ontstaat" and not r.get("nieuwe_instantie")]
        # then
        self.assertEqual(ontstaat, ["F4-08"])

    def test_be5_given_fase_4_when_read_then_every_type_exists_on_a_plate_and_no_planninggroep(self):
        # given
        t = tabel()
        model = {o["naam"] for o in json.loads(MODEL.read_text(encoding="utf-8"))["objecttypen"]}
        concept = json.loads(CONCEPT.read_text(encoding="utf-8"))
        concept_namen = {o["naam"] for o in concept.get("objecttypen", concept.get("elementen", []))}
        # when
        onbekend = {r["objecttype"] for r in fase4(t)
                    if r["soort"] != "stroomt" and r["objecttype"] not in (model | concept_namen)}
        # then
        self.assertEqual(onbekend, set())
        self.assertNotIn("planninggroep", REGELS.read_text(encoding="utf-8").lower())


if __name__ == "__main__":
    unittest.main()
