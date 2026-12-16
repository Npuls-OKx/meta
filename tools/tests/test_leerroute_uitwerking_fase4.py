"""Testgevallen voor fase 4 van de leerroute-uitwerking van Jochem (issue #610).

Vier soorten: de inleiding per fase in de generator, grijs door overerving in de tekenaar,
per business-eis (BE-1 tot en met BE-7) een toets op de echte regeltabel, en de lijnen in de
beelden (BE-8, over alle beelden van de leerroute-uitwerking: eigen ankerpunten, de keten in de breedte,
hoogstens tien kruisingen per beeld).

BE-7 (Must): elk eerder ontstaan object hangt aan zijn keten; een persoon is via zijn verbintenis
herleidbaar tot het aanbod. BE-8 (Must): geen gedeeld ankerpunt, de keten in de breedte op volgorde
specificatie, aanbod, groep, verbintenis, persoon, en hoogstens tien kruisingen per beeld.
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


def los_in_eerder_ontstaan(rijen_beeld, soorten=("bestaat",)):
    """De objecten van de gegeven soorten (standaard eerder ontstaan, zonder naast) zonder relatie naar een
    ander object in het beeld.
    Een relatie telt als het andere eind in het beeld staat: op type (of de generalisatie Persoon van een
    student of medewerker) en, als de relatie een instantie noemt, op die instantie."""
    alle = [(r["objecttype"], r["instantie"]) for r in rijen_beeld if r["soort"] != "stroomt"]
    algemeen = {"Student": "Persoon", "Medewerker": "Persoon"}

    def typen(t):
        return {t, algemeen.get(t)}

    def staat_er(t, inst, behalve):
        return any(t in typen(a) and inst in (None, b) and (a, b) != behalve for a, b in alle)

    def relaties(r):
        return [x for x in [r.get("relatie")] + list(r.get("relaties") or []) if x]

    los = []
    for r in rijen_beeld:
        if r["soort"] not in soorten or r.get("naast"):
            continue
        zelf = (r["objecttype"], r["instantie"])
        eigen = any(staat_er(x["naar"] if x["van"] in typen(r["objecttype"]) else x["van"], x.get("instantie"), zelf)
                    for x in relaties(r) if x["soort"] != "Specialization")
        def ander_eind(o, x):
            return x["naar"] if x["van"] in typen(o["objecttype"]) else x["van"]

        naar_mij = any(x["soort"] != "Specialization" and (o["objecttype"], o["instantie"]) != zelf
                       and ander_eind(o, x) in typen(r["objecttype"]) and x.get("instantie") in (None, r["instantie"])
                       for o in rijen_beeld for x in relaties(o))
        if not (eigen or naar_mij):
            los.append(zelf)
    return los


class InleidingTests(unittest.TestCase):
    def fase(self, **extra):
        return {"nummer": 4, "naam": "Roosteren", "bron": "ks", "stappen": ["Roosteren"], "verwacht": ["Lesgroep"], **extra}

    def test_given_fase_with_inleiding_when_section_built_then_inleiding_precedes_the_chips(self):
        # given
        f = self.fase(inleiding="Fase 4 maakt het onderwijs uitvoerbaar.\n\n| Stap | Beelden |\n|---|---|\n| Roosteren | F4-09 |")
        # when
        tekst = gv.fase_sectie(f, [], [])
        # then
        self.assertIn("Fase 4 maakt het onderwijs uitvoerbaar.", tekst)
        self.assertIn("| Roosteren | F4-09 |", tekst)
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

    def test_given_two_related_bestaat_objects_when_grouped_then_a_line_in_the_left_column_and_no_reference(self):
        # given
        r = {"regels": [
            {"fase": 4, "stap": "S", "beeld": "B", "soort": "bestaat", "objecttype": "Onderwijseenheid aanbod", "instantie": "B1-K1", "herkomst": "F2-08", "bron": "b"},
            {"fase": 4, "stap": "S", "beeld": "B", "soort": "bestaat", "objecttype": "Plaatsingsgroep", "instantie": "APO26-1A", "herkomst": "F3-05", "bron": "b",
             "relatie": {"soort": "Association", "van": "Plaatsingsgroep", "naar": "Onderwijseenheid aanbod", "label": "is gepland op", "voorstel": True, "instantie": "B1-K1"}},
            {"fase": 4, "stap": "S", "beeld": "B", "soort": "ontstaat", "wie": "planner", "objecttype": "Lesgroep", "instantie": "101-A", "bron": "b"}]}
        # when
        (blok,) = tv.groepeer(r)
        # then
        self.assertEqual(len(blok["linkslijnen"]), 1)
        self.assertEqual(blok["linkslijnen"][0]["doel"], ("Onderwijseenheid aanbod", "B1-K1"))
        self.assertFalse([v for v in blok["bestaand"][1]["verwijzingen"] if "is gepland op" in v])
        self.assertIn('d="M', tv.regel_ontstaat(blok, set()))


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
        herkomst = {r["herkomst"] for r in fase4(t) if r["beeld_id"] == "F4-02" and r["soort"] == "bestaat"}
        # then
        self.assertTrue(herkomst)
        self.assertTrue(all(h.startswith("F1-") for h in herkomst), herkomst)

    def test_be2_given_groepen_bijwerken_when_read_then_plaatsingsgroep_from_f2_08(self):
        # given
        t = tabel()
        # when
        rijen = [r for r in fase4(t) if r["beeld_id"] == "F4-05"]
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
        lesgroepen = [r for r in fase4(t) if r["beeld_id"] == "F4-09" and r["objecttype"] == "Lesgroep" and r["soort"] == "verandert"]
        # then
        self.assertTrue(lesgroepen)
        self.assertTrue(all(r.get("toestand") == "geroosterd" for r in lesgroepen))

    def test_be7_given_eerder_ontstaan_in_f4_05_f4_06_f4_09_f4_10_when_read_then_no_object_stands_loose(self):
        # given
        t = tabel()
        for bid in ("F4-05", "F4-06", "F4-09", "F4-10"):
            # when
            los = los_in_eerder_ontstaan([r for r in t["regels"] if r["beeld_id"] == bid])
            # then
            self.assertEqual(los, [], bid)

    def test_be7_given_a_loose_object_in_eerder_ontstaan_when_checked_then_it_is_reported(self):
        # given
        rijen_beeld = [r for r in tabel()["regels"] if r["beeld_id"] == "F4-05"]
        rijen_beeld.insert(0, {"beeld_id": "F4-05", "soort": "bestaat", "objecttype": "Onderwijsvorm",
                               "instantie": "Los", "herkomst": "F2-01"})
        # when
        los = los_in_eerder_ontstaan(rijen_beeld)
        # then
        self.assertEqual(los, [("Onderwijsvorm", "Los")])

    def test_be3_given_verdelen_when_read_then_every_stroom_from_f4_11_lies_on_a_line_of_the_hoofdplaat(self):
        # given
        lijnen = {x["id"]: (x["van"], x["naar"]) for x in
                  json.loads((MAP / "stromen.json").read_text(encoding="utf-8"))["stromen"]}
        # when
        verdeel = [r for r in fase4(tabel()) if r["soort"] == "stroomt" and int(r["beeld_id"][3:]) >= 9]
        # then
        self.assertEqual(sorted({r["beeld_id"] for r in verdeel}), ["F4-11", "F4-12", "F4-13", "F4-14"])
        for r in verdeel:
            self.assertEqual(lijnen.get(r["pijl"]), (r["van"], r["naar"]), r["beeld_id"])

    def test_be5_given_fijnmazig_plannen_when_read_then_each_lokaaltype_follows_the_onderwijsvorm_of_its_own_specification(self):
        # given
        rijen = [r for r in fase4(tabel()) if r["beeld_id"] == "F4-06"]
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
        self.assertEqual(ontstaat, ["F4-10"])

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


    def test_be2_given_detailleren_when_read_then_f4_01_sends_the_grofmazige_specificaties_before_the_lms_works_them_out(self):
        # given
        t = tabel()
        lijnen = {x["id"]: x for x in json.loads((MAP / "stromen.json").read_text(encoding="utf-8"))["stromen"]
                  if x["naar"] == "Leer management systeem (LMS)"}
        # when
        f401 = [r for r in fase4(t) if r["beeld_id"] == "F4-01"]
        f402 = [r for r in fase4(t) if r["beeld_id"] == "F4-02"]
        # then
        self.assertTrue(f401 and all(r["soort"] == "stroomt" for r in f401))
        self.assertEqual({lijnen[r["pijl"]]["label"] for r in f401}, {"Onderwijs specificatie"})
        self.assertTrue(all(r["objecttype"].endswith("specificatie") for r in f401))
        self.assertIn("grofmazig", " ".join(r["instantie"] for r in f401))
        self.assertTrue(any(r["soort"] == "verandert" and r.get("wie") == "onderwijsontwikkelaar" for r in f402))
        self.assertFalse(any(r.get("pijl") == "id-d23841b89bed4935b2aebdeb12ee2acf" for r in fase4(t)))

    def test_be3_given_a_stroom_in_fase_4_when_read_then_every_sent_object_arose_earlier(self):
        # given
        regels = tabel()["regels"]
        # when
        zonder = []
        for i, r in enumerate(regels):
            if r["fase"] == 4 and r["soort"] == "stroomt":
                if not any(q["soort"] in ("ontstaat", "verandert") and (q["objecttype"], q["instantie"]) == (r["objecttype"], r["instantie"])
                           for q in regels[:i]):
                    zonder.append((r["beeld_id"], r["objecttype"], r["instantie"]))
        # then
        self.assertEqual(zonder, [])

    def test_be2_given_detailleren_when_read_then_the_lms_reports_only_the_identificatie_back_as_voorstel(self):
        # given
        regels = tabel()["regels"]
        # when
        terug = [r for r in regels if r["fase"] == 4 and r["soort"] == "stroomt" and r["van"] == "Leer management systeem (LMS)"
                 and r["naar"] == "Onderwijscatalogus"]
        # then
        self.assertEqual({r["beeld_id"] for r in terug}, {"F4-03"})
        self.assertTrue(all(r.get("voorstel") for r in terug))
        self.assertEqual({r["objecttype"] for r in terug}, {"Leeronderdeel specificatie"})
        self.assertIn("identificatie", next(r["zin"] for r in terug if r.get("zin")))

    def test_be7_given_the_docent_when_read_then_he_hangs_on_the_lesgroep_like_the_students_and_travels_with_it(self):
        # given
        regels = tabel()["regels"]
        rij = lambda bid, typ: [r for r in regels if r["beeld_id"] == bid and r["objecttype"] == typ]
        rel = lambda r: [r.get("relatie") or {}] + list(r.get("relaties") or [])
        # when
        concept = [x for r in rij("F4-08", "Lesgroep") for x in rel(r) if x.get("naar") == "Expertise of functieprofiel"]
        groepeert = [r["instantie"] for r in rij("F4-10", "Leergelegenheid verbintenis")
                     if any(x.get("label") == "Groepeert tot" for x in rel(r))]
        reist = {bid: {r["objecttype"] for r in regels if r["beeld_id"] == bid} for bid in ("F4-12", "F4-13")}
        # then
        self.assertTrue(concept and all(x.get("voorstel") for x in concept))
        self.assertEqual(len(groepeert), 2)
        self.assertTrue(any(i.startswith("Docent 4711") for i in groepeert))
        for bid, typen in reist.items():
            self.assertTrue({"Lesgroep", "Medewerker", "Leergelegenheid verbintenis"} <= typen, bid)

    def test_be3_given_the_docent_sent_to_the_lms_without_passing_the_studentkeuzesysteem_when_checked_then_it_is_reported(self):
        # given
        regels = [r for r in tabel()["regels"] if not (r["beeld_id"] == "F4-12" and r["objecttype"] != "Student")]
        # when
        fout = {(b, typ) for b, _, typ, _ in zender_kent_niet(regels)}
        # then
        self.assertIn(("F4-13", "Lesgroep"), fout)
        self.assertIn(("F4-13", "Leergelegenheid verbintenis"), fout)

    def test_be3_given_a_stroom_in_fase_4_when_read_then_the_sender_received_or_made_every_object(self):
        # given
        regels = tabel()["regels"]
        # when
        fout = zender_kent_niet(regels)
        # then
        self.assertEqual(fout, [])

    def test_be3_given_a_system_that_never_received_an_object_when_it_sends_it_then_it_is_reported(self):
        # given
        regels = [r for r in tabel()["regels"] if r["fase"] < 4]
        regels += [r for r in tabel()["regels"] if r["fase"] == 4 and r["beeld_id"] != "F4-07"]
        # when
        fout = zender_kent_niet(regels)
        # then
        self.assertIn(("F4-11", "Roostersysteem", "Planningsgroep"), [(b, s, t) for b, s, t, _ in fout])

    def test_be3_given_a_stroom_in_fase_4_when_read_then_every_object_the_label_names_is_sent(self):
        # given
        t = tabel()
        lijnen = {x["id"] + x["van"] + x["naar"]: x["label"].lower()
                  for x in json.loads((MAP / "stromen.json").read_text(encoding="utf-8"))["stromen"]}
        # een woord uit het label van de hoofdplaat, en de objecttypen die het noemt
        noemt = {"plaatsingsgroep": {"Plaatsingsgroep"}, "planningsgroep": {"Planningsgroep"}, "student": {"Student"},
                 "specificatie": {"Onderwijseenheid specificatie", "Leeronderdeel specificatie", "Toetsonderdeel specificatie"},
                 "leergelegenheid": {"Leergelegenheid"}, "opleidingsprogramma": {"Opleidingsprogramma aanbod verbintenis"},
                 "onderwijseenheid verbintenis": {"Onderwijseenheid aanbod verbintenis"}}
        per_beeld, ontvangen = {}, {}
        for r in t["regels"]:
            if r["soort"] != "stroomt":
                continue
            if r["fase"] == 4 and r["pijl"] + r["van"] + r["naar"] in lijnen:
                label, typen, al = per_beeld.setdefault(
                    r["beeld_id"], (lijnen[r["pijl"] + r["van"] + r["naar"]], set(), set(ontvangen.get(r["naar"], ()))))
                typen.add(r["objecttype"])
            ontvangen.setdefault(r["naar"], set()).add(r["objecttype"])
        # when: een object dat de ontvanger al eerder kreeg, hoeft niet opnieuw mee (besluit B1, reviewronde 3)
        mist = [(b, woord) for b, (label, typen, al) in per_beeld.items() for woord, moet in noemt.items()
                if woord in label and not (typen & moet) and not (al & moet)]
        # then
        self.assertEqual(mist, [])

    def test_be7_given_roosteren_in_f4_09_and_f4_10_when_read_then_nothing_floats_on_either_side(self):
        for bid in ("F4-09", "F4-10"):
            # given
            rijen = [r for r in tabel()["regels"] if r["beeld_id"] == bid]
            # when
            los = los_in_eerder_ontstaan(rijen, ("bestaat", "ontstaat", "verandert"))
            # then
            self.assertEqual(los, [], bid)
            self.assertFalse(any(r.get("naast") for r in rijen), bid)

    def test_be7_given_roosteren_when_split_then_f4_09_holds_the_gelegenheden_and_f4_10_the_verbintenissen(self):
        # given
        rijen = tabel()["regels"]
        # when
        typen = {bid: {r["objecttype"] for r in rijen if r["beeld_id"] == bid} for bid in ("F4-09", "F4-10")}
        stap = {r["stap"] for r in rijen if r["beeld_id"] in ("F4-09", "F4-10")}
        # then
        self.assertEqual(stap, {"Roosteren"})
        self.assertFalse({t for t in typen["F4-09"] if t.endswith("verbintenis")})
        self.assertFalse(typen["F4-09"] & {"Student", "Medewerker"})
        self.assertTrue({"Lesgelegenheid", "Onderwijslocatie", "Lesgroep"} <= typen["F4-09"])
        self.assertTrue({"Student", "Medewerker", "Leergelegenheid verbintenis"} <= typen["F4-10"])
        self.assertFalse(typen["F4-10"] & {"Onderwijslocatie", "Onderwijslocatie type", "Planningsgroep"})

    def test_be7_given_f4_10_when_read_then_each_person_hangs_on_a_verbintenis_and_each_verbintenis_on_its_aanbod(self):
        # given
        rijen = [r for r in tabel()["regels"] if r["beeld_id"] == "F4-10"]
        relaties = [(x["van"], x["naar"], x.get("instantie"), r["objecttype"], r["instantie"])
                    for r in rijen for x in [r.get("relatie")] + list(r.get("relaties") or []) if x]
        aanbod = {"Onderwijseenheid aanbod", "Leergelegenheid", "Lesgelegenheid"}

        def raakt(rij, andere):
            # een relatie tussen deze rij en een object van een van de andere typen, op een van beide rijen
            zelf = (rij["objecttype"], rij["instantie"])
            for van, naar, inst, t_rij, i_rij in relaties:
                eind = {van, naar}
                if (t_rij, i_rij) == zelf and eind & andere:
                    return True
                if rij["objecttype"] in eind and inst in (None, rij["instantie"]) and t_rij in andere:
                    return True
            return False
        # when
        personen = [r["instantie"] for r in rijen if r["objecttype"] in ("Student", "Medewerker")
                    and not raakt(r, {t for t in cv_types() if t.endswith("verbintenis")})]
        verbintenissen = [r["instantie"] for r in rijen if r["objecttype"].endswith("verbintenis") and not raakt(r, aanbod)]
        # then
        self.assertEqual(personen, [])
        self.assertEqual(verbintenissen, [])

    def test_be7_given_a_verbintenis_without_aanbod_when_checked_then_it_is_reported(self):
        # given
        rijen = [r for r in tabel()["regels"] if r["beeld_id"] == "F4-10"]
        rijen.append({"beeld_id": "F4-10", "soort": "ontstaat", "objecttype": "Leergelegenheid verbintenis", "instantie": "Los"})
        # when
        los = los_in_eerder_ontstaan(rijen, ("ontstaat",))
        # then
        self.assertEqual(los, [("Leergelegenheid verbintenis", "Los")])


# de systemen in de inleidingstabel van fase 4, met hun naam op de hoofdplaat
SYSTEEM = {"onderwijscatalogus": "Onderwijscatalogus", "LMS": "Leer management systeem (LMS)",
           "kernregistratie": "Kernregistratie systeem studenten (KRS)", "planningssysteem": "Planningssysteem",
           "roostersysteem": "Roostersysteem", "studentkeuzesysteem": "Student Keuze Systeem (SKS)"}


def zender_kent_niet(regels):
    """Elke stroom in fase 4 waarvan de zender het object niet kent. Een systeem kent een object als het
    dat eerder ontving of verstuurde, of als het in een stap van fase 4 ontstond of veranderde die de
    inleidingstabel aan dat systeem toewijst. Een object dat voor fase 4 ontstond en nog nooit over een
    lijn ging, heeft geen bekend systeem; dat telt de toets niet mee."""
    t = tabel()
    f4 = next(f for f in t["fasen"] if f["nummer"] == 4)
    stap_systeem = {}
    for regel in f4["inleiding"].splitlines():
        cellen = [c.strip() for c in regel.strip("|").split("|")]
        if len(cellen) >= 4 and cellen[0] in f4["stappen"]:
            stap_systeem[cellen[0]] = {SYSTEEM[s.strip()] for s in cellen[1].split(",")}
    kent, gestroomd, fout = {}, set(), []
    for r in regels:
        k = (r["objecttype"], r["instantie"])
        if r["soort"] == "stroomt":
            if r["fase"] == 4 and k not in kent.get(r["van"], set()) and k in gestroomd | set().union(*kent.values()):
                fout.append((r["beeld_id"], r["van"], r["objecttype"], r["instantie"]))
            kent.setdefault(r["van"], set()).add(k)
            kent.setdefault(r["naar"], set()).add(k)
            gestroomd.add(k)
        elif r["soort"] in ("ontstaat", "verandert") and r["fase"] == 4:
            for s in stap_systeem.get(r["stap"], ()):
                kent.setdefault(s, set()).add(k)
    return fout


def cv_types():
    return {o["naam"] for o in json.loads(MODEL.read_text(encoding="utf-8"))["objecttypen"]}


class VariantenFaseVierTests(unittest.TestCase):
    """Besluit A en B van de opdrachtgever, 16 december 2026 (#610)."""

    def variant(self, vorm):
        return json.loads((MAP / f"leerroute-uitwerking-model-lr1-{vorm}.json").read_text(encoding="utf-8"))

    def test_be2_given_variant_catalogus_when_read_then_the_catalogus_sends_the_fijnmazige_ontwerp_on_its_own_line(self):
        # given
        v = self.variant("catalogus")
        # when
        stroom = [r for r in v["regels"] if r["soort"] == "stroomt"]
        fase = v["fasen"][0]
        # then
        self.assertEqual({r["pijl"] for r in stroom}, {"id-d23841b89bed4935b2aebdeb12ee2acf"})
        self.assertEqual({(r["van"], r["naar"]) for r in stroom}, {("Onderwijscatalogus", "Leer management systeem (LMS)")})
        self.assertEqual(fase["vervangt"], ["F4-01", "F4-02"])
        self.assertTrue(any(r["soort"] == "verandert" and r["beeld_id"] == "F4-D01" for r in v["regels"]))

    def test_be2_given_variant_capaciteitsgestuurd_when_read_then_the_group_goes_to_rooster_in_fase_6_before_the_choice(self):
        # given
        v = self.variant("capaciteitsgestuurd")
        # when
        ids = [r["beeld_id"] for r in v["regels"]]
        naar_rooster = [r for r in v["regels"] if r.get("naar") == "Roostersysteem"]
        tekst = json.dumps(v, ensure_ascii=False)
        # then
        self.assertFalse(any(i.startswith("F4-") for i in ids))
        self.assertEqual({r["beeld_id"] for r in naar_rooster}, {"F6-C02"})
        self.assertLess(ids.index("F6-C02"), ids.index("F6-C03"))
        self.assertNotIn("pas geroosterd na de toewijzing", tekst)
        self.assertNotIn(4, [f["nummer"] for f in v["fasen"]])


class LijnenTests(unittest.TestCase):
    """BE-8: geen twee lijnen delen een ankerpunt, en de keten staat in de breedte op volgorde."""

    def test_be8_given_two_lines_with_one_endpoint_when_measured_then_a_shared_anchor(self):
        # given
        svg = ('<path d="M0 0H50V40H100" stroke="#444" fill="none"/>'
               '<path d="M0 0H60V-40H100" stroke="#444" fill="none"/>')
        # when
        _, gedeeld = tv.lijnmaat(svg)
        # then
        self.assertEqual(gedeeld, 2)

    def test_be8_given_a_horizontal_through_a_vertical_when_measured_then_one_crossing(self):
        # given
        svg = ('<path d="M0 20H100" stroke="#444" fill="none"/>'
               '<path d="M50 0V40" stroke="#444" fill="none"/>')
        # when
        kruisingen, _ = tv.lijnmaat(svg)
        # then
        self.assertEqual(kruisingen, 1)

    def test_be8_given_every_beeld_when_drawn_then_no_two_lines_share_an_anchor(self):
        # given
        beelden = sorted((MAP / "img/regels").glob("*.svg"))
        # when
        gedeeld = [b.name for b in beelden if tv.lijnmaat(b.read_text(encoding="utf-8"))[1]]
        # then
        self.assertTrue(beelden)
        self.assertEqual(gedeeld, [])

    def test_be8_given_every_beeld_when_drawn_then_none_has_more_than_ten_crossings(self):
        # given
        beelden = sorted((MAP / "img/regels").glob("*.svg"))
        # when
        druk = {b.name: k for b in beelden if (k := tv.lijnmaat(b.read_text(encoding="utf-8"))[0]) > 10}
        # then
        self.assertTrue(beelden)
        self.assertEqual(druk, {})

    def test_be8_given_eleven_crossings_when_measured_then_above_the_limit(self):
        # given
        svg = '<path d="M0 20H300" stroke="#444" fill="none"/>' + "".join(
            f'<path d="M{10 + 20 * i} 0V40" stroke="#444" fill="none"/>' for i in range(11))
        # when
        kruisingen, _ = tv.lijnmaat(svg)
        # then
        self.assertGreater(kruisingen, 10)

    def test_be8_given_every_beeld_with_eerder_ontstaan_when_drawn_then_the_chain_runs_in_order_in_the_width(self):
        # given
        t = tabel()
        uitz = {u["objecttype"] for u in t.get("scope_uitzonderingen", [])}
        blokken = [b for b in tv.groepeer(t) if b["soort"] != "stroomt" and b.get("bestaand")]
        # when
        fout = {}
        for blok in blokken:
            tv.POSITIES.clear()
            tv.regel_ontstaat(blok, uitz)
            if (f := volgorde_fouten(blok["bestaand"], tv.POSITIES)):
                fout[blok["beeld_id"]] = f
        # then
        self.assertGreaterEqual(len(blokken), 10)
        self.assertEqual(fout, {})

    def test_be8_given_a_person_left_of_a_specificatie_when_checked_then_it_is_reported(self):
        # given
        links = [{"type": "Student", "instantie": "Jochem"}, {"type": "Onderwijseenheid specificatie", "instantie": "B1-K1"}]
        posities = {("Student", "Jochem"): (10, 0, 100), ("Onderwijseenheid specificatie", "B1-K1"): (200, 0, 100)}
        # when
        fout = volgorde_fouten(links, posities)
        # then
        self.assertEqual(fout, [("Onderwijseenheid specificatie", "Student")])


# de keten in de breedte (BE-8): specificatie, aanbod, groep, verbintenis, persoon
KETEN = {"Onderwijsspecificatie": 1, "Resultaatstructuur": 1, "Onderwijsaanbod": 2, "Onderwijsverbintenis": 4}


def schakel(objecttype):
    if objecttype in tv.PERSONEN:
        return 5
    if objecttype in tv.GROEPEN:
        return 3
    kolom = {o["naam"]: o.get("kolom") for o in json.loads(MODEL.read_text(encoding="utf-8"))["objecttypen"]}
    return KETEN.get(kolom.get(objecttype))


def volgorde_fouten(links, posities):
    """De paren in de kolom eerder ontstaan waarvan de latere schakel links van de eerdere staat."""
    punten = [(posities[(it["type"], it["instantie"])][0], schakel(it["type"]), it["type"]) for it in links
              if (it["type"], it["instantie"]) in posities and schakel(it["type"])]
    return sorted({(a[2], b[2]) for a in punten for b in punten if a[1] < b[1] and a[0] > b[0]})

if __name__ == "__main__":
    unittest.main()
