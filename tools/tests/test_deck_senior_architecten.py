"""Testgevallen voor het deck voor de senior architecten (issue #620).

Het deck staat in `presentaties/src/261216_senior_architecten.md`, de export in
`presentaties/export/261216_senior_architecten/`. Elk testgeval noemt zijn technische eis (TE)
uit `eisen/620-deck-senior-architecten/bron/eisen.json` vooraan de docstring.

De tests lezen het deck en de gecommitte export met de standaardbibliotheek. Ze draaien geen
export, gebruiken geen netwerk en slaan niets over. Zolang het deck of de export ontbreekt, zijn
de toetsen op het deck rood. De testgevallen met een zelfgemaakt voorbeeld bewijzen dat een
controle een fout ook vangt; die zijn ook zonder deck groen.

De splitsing in slides volgt `tel()` uit `presentaties/tel-woorden.py`: na de deckkop splitst de
regel `\\n---\\n` het bestand. Zichtbare tekst is de uitvoer van `zichtbare_tekst()` uit
datzelfde script, met de witruimte samengevoegd.
"""

import datetime
import hashlib
import html
import importlib.util
import json
import re
import subprocess
import unicodedata
import sys
import unittest
import zipfile
import zlib
from html.parser import HTMLParser
from pathlib import Path

WORTEL = Path(__file__).resolve().parent.parent.parent
DECK_NAME = "261216_senior_architecten"
DECK_REL = f"presentaties/src/{DECK_NAME}.md"
DECK_PATH = WORTEL / DECK_REL
PUBLIC = WORTEL / "presentaties" / "src" / "public"
MANIFEST = WORTEL / "presentaties" / "platen.json"
EXPORT_PDF_REL = f"presentaties/export/{DECK_NAME}/{DECK_NAME}.pdf"
EXPORT_PPTX_REL = f"presentaties/export/{DECK_NAME}/{DECK_NAME}.pptx"
BREAKDOWN_SVG = WORTEL / "architecture" / "product-breakdown" / "img" / "product-breakdown-v0.2.0.svg"

_spec = importlib.util.spec_from_file_location("tel_woorden_620", WORTEL / "presentaties" / "tel-woorden.py")
tel_woorden = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tel_woorden)

LABELS = ["TITEL", "INHOUDSOPGAVE", "CONTEXT", "LAGEN", "ROUTE", "BREDE WERKING", "WERKWIJZE", "VRAAG"]
FRONTMATTER_KEYS = ["theme", "title", "info", "author", "colorSchema", "transition", "mdc", "fonts"]
SOURCE_DECKS = [
    "260921_alignment_npuls_pijlers.md",
    "261108_product_breakdown_en_projectopzet.md",
    "261113_meekijksessie.md",
]
LAYERS = ["Sector", "Domein", "Solution", "Implementatie"]
PRODUCTS = [
    "Releasebeheer", "Backlog", "Roadmap", "Leerroute scenario", "Begrippenlijst", "ArchiMate-model OKx",
    "Architectuurprincipes", "Leerroute scenario uitwerking", "Informatiemodel OKx", "Applicatiediensten",
    "Logisch gegevensmodel", "Interactieketens", "Architectuurbesluiten", "Uitgangspunten", "Auth-standaard",
    "Interacties", "Operaties", "JSON-schema's", "Applicatiecomponenten", "Koppelvlakdiensten",
    "Interactiepatronen", "Koppelvlakspecificaties", "OEAPI-profielen", "Conformiteitstesten", "Adoptiedocumenten",
]
ROUTE_STEPS = ["Leerroutes en persona's", "Leerroute scenario", "Leerroute scenario uitwerking",
               "Interactieketens", "Koppelvlakspecificaties"]
FAMILIES = ["kwalificatiekader", "onderwijskundig kader instelling", "onderwijsspecificatie", "onderwijsaanbod",
            "onderwijsverbintenis", "onderwijsresultaat", "resultaatstructuur"]
WORKFLOW_STEPS = ["Criteria", "Plan", "Tegenlezing", "Uitwerking", "Review", "Aftekening"]
# De tabel Totalen uit de comment Nulmeting criterium 7 in #613: hoofdgetal, toegestane getallen, maat,
# en of het een vaststelling is. Een telling met een oordeel erin mag alleen met het woord inschatting.
BASELINE_FACTS = [
    ("20", {"20"}, "pull requests", True),
    ("129", {"129"}, "acceptatiecriteria", True),
    ("52", {"52"}, "reviewbevindingen", True),
    ("44", {"44", "34"}, "criteria met een testgeval", False),
    ("62", {"62", "48"}, "criteria met een testgeval of alleen een controlescript", False),
    ("15", {"15", "20"}, "pull requests met minstens een criterium met testgeval", False),
    ("36", {"36", "69"}, "bevindingen die een testgeval had kunnen vangen", False),
]
BASELINE_BRON = "Bron: https://github.com/Npuls-OKx/meta/issues/613#issuecomment-7702805954 | nulmeting"
QUESTION_WORDS = {"wat", "welke", "hoe", "waarom", "wanneer", "wie", "waar"}
# Uiterlijk dinsdag 15 december 2026 23:59 in Europe/Amsterdam; in december geldt CET (UTC+1).
DEADLINE = datetime.datetime(2026, 12, 15, 23, 59, 59, tzinfo=datetime.timezone(datetime.timedelta(hours=1)))

NUMBER = re.compile(r"(?<![\w.,])\d+(?:[.,]\d+)*(?!\w)")
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


# ---------------------------------------------------------------- tekst


def norm(text):
    """Witruimte samengevoegd en entiteiten omgezet."""
    return " ".join(html.unescape(text).split())


def fold(text):
    """Voor een vergelijking met de export: ligaturen en typografische tekens naar hun gewone vorm.

    De omzetting via de pdf maakt van `fi` de ligatuur `\ufb01` en Slidev maakt van `...` het
    beletselteken; NFKC zet beide terug, de typografische aanhalingstekens volgen hier.
    """
    text = unicodedata.normalize("NFKC", norm(text))
    for curly, straight in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"')):
        text = text.replace(curly, straight)
    return text


def clean(text):
    """Als zichtbare tekst: markdown-tekens eruit, witruimte samengevoegd."""
    return norm(re.sub(r"[#*`|]", " ", text))


def visible(raw):
    return norm(tel_woorden.zichtbare_tekst(raw))


def words(text):
    return [w for w in text.split() if any(c.isalnum() for c in w)]


def numbers(text):
    return set(NUMBER.findall(text))


def has_word(word, text):
    return re.search(r"(?<!\w)" + re.escape(word) + r"(?!\w)", text, re.IGNORECASE) is not None


def split_deck(text):
    """(deckkop, slides) volgens de splitsing van tel() in tel-woorden.py."""
    frontmatter, body = "", text
    if text.startswith("---"):
        parts = text.split("\n---\n", 1)
        frontmatter, body = (parts[0], parts[1]) if len(parts) == 2 else (parts[0], "")
    return frontmatter, body.split("\n---\n")


def slide_count(path):
    return len(split_deck(Path(path).read_text(encoding="utf-8"))[1])


# ---------------------------------------------------------------- HTML-boom


class Node:
    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []
        self.parent = None

    @property
    def classes(self):
        return (self.attrs.get("class") or "").split()

    def iter(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.iter()

    def text(self):
        parts = []
        for child in self.children:
            parts.append(child.text() if isinstance(child, Node) else child)
        return clean(" ".join(parts))

    def first_text(self):
        for child in self.children:
            found = child.first_text() if isinstance(child, Node) else clean(child)
            if found:
                return found
        return ""

    def contains(self, other):
        return any(n is other for n in self.iter())


class _TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", [])
        self.stack = [self.root]

    def _add(self, tag, attrs):
        node = Node(tag, attrs)
        node.parent = self.stack[-1]
        self.stack[-1].children.append(node)
        return node

    def handle_starttag(self, tag, attrs):
        node = self._add(tag, attrs)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self._add(tag, attrs)

    def handle_endtag(self, tag):
        if any(n.tag == tag for n in self.stack[1:]):
            while self.stack[-1].tag != tag:
                self.stack.pop()
            self.stack.pop()

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def tree(raw):
    """De HTML-boom van een slide, zonder notities, code, style en script."""
    source = re.sub(r"<!--.*?-->", " ", raw, flags=re.S)
    source = re.sub(r"```.*?```", " ", source, flags=re.S)
    source = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", source, flags=re.S)
    builder = _TreeBuilder()
    builder.feed(source)
    builder.close()
    return builder.root


def with_class(root, cls):
    return [n for n in root.iter() if cls in n.classes]


# ---------------------------------------------------------------- deck en notitie


class Slide:
    def __init__(self, number, raw):
        self.number = number
        self.raw = raw
        lines = [line.strip() for line in raw.splitlines() if line.strip()]
        marker = re.match(r"^<!-- (\d+)\. ([A-Z ]+?) -->$", lines[0]) if lines else None
        self.marker = (int(marker.group(1)), marker.group(2)) if marker else None
        comments = re.findall(r"<!--(.*?)-->", raw, flags=re.S)
        self.note = comments[-1] if len(comments) >= 2 else None
        self.visible = visible(raw)
        self.root = tree(raw)

    def headings(self):
        body = re.sub(r"<!--.*?-->", " ", self.raw, flags=re.S)
        body = re.sub(r"```.*?```", " ", body, flags=re.S)
        return [clean(line[2:]) for line in body.splitlines() if line.startswith("# ")]

    def heading(self):
        if self.number == 1:
            h1 = [n for n in self.root.iter() if n.tag == "h1"]
            return h1[0].text() if h1 else ""
        found = self.headings()
        return found[0] if found else ""

    def parts(self):
        return parse_note(self.note or "")

    def mermaid(self):
        return re.findall(r"```mermaid[^\n]*\n(.*?)```", self.raw, flags=re.S)


class Deck:
    def __init__(self, text):
        self.text = text
        self.frontmatter, raw_slides = split_deck(text)
        self.slides = [Slide(i, raw) for i, raw in enumerate(raw_slides, 1)]

    def by_label(self, label):
        for slide in self.slides:
            if slide.marker and slide.marker[1] == label:
                return slide
        raise AssertionError(f"geen slide met de markering {label}")


def parse_note(note):
    """De delen van een sprekersnotitie volgens FE-6; ontbrekende delen blijven leeg."""
    lines = [line.strip() for line in note.splitlines() if line.strip()]
    parts = {"lines": lines, "kernzin": None, "sleutelwoorden": [], "pitch": [], "inhoud": [], "bron": [],
             "herkomst": None}
    section = None
    for line in lines:
        if line.startswith("Kernzin:"):
            parts["kernzin"] = line[len("Kernzin:"):].strip()
        elif line.startswith("Sleutelwoorden:"):
            parts["sleutelwoorden"] = [w.strip() for w in line[len("Sleutelwoorden:"):].split(",") if w.strip()]
        elif line == "### Pitch":
            section = "pitch"
        elif line == "### Inhoud":
            section = "inhoud"
        elif line.startswith("Bron:"):
            section = None
            parts["bron"].append(line)
        elif line.startswith("Herkomst:"):
            section = None
            parts["herkomst"] = line
        elif section:
            parts[section].append(line)
    return parts


def note_problems(note):
    """FE-6: opbouw van de notitie, elk element op een eigen regel en in de vaste volgorde."""
    if note is None:
        return ["geen sprekersnotitie: de slide heeft naast de markering geen tweede commentaar"]
    lines = [line.strip() for line in note.splitlines() if line.strip()]
    problems = []
    for head in ("### Pitch", "### Inhoud"):
        if lines.count(head) != 1:
            problems.append(f"kop {head} staat {lines.count(head)} keer in de notitie")
    for prefix in ("Kernzin:", "Sleutelwoorden:", "Herkomst:"):
        count = sum(1 for line in lines if line.startswith(prefix))
        if count != 1:
            problems.append(f"regel {prefix} staat {count} keer in de notitie")
    if problems:
        return problems
    if not lines[0].startswith("Kernzin:"):
        problems.append("de eerste regel is geen Kernzin:")
    if len(lines) < 2 or not lines[1].startswith("Sleutelwoorden:"):
        problems.append("de tweede regel is geen Sleutelwoorden:")
    if len(lines) < 3 or lines[2] != "### Pitch":
        problems.append("de derde regel is geen ### Pitch")
    pitch, inhoud = lines.index("### Pitch"), lines.index("### Inhoud")
    if inhoud - pitch < 2:
        problems.append("onder ### Pitch staat geen tekst voor ### Inhoud")
    tail = next((i for i in range(inhoud + 1, len(lines))
                 if lines[i].startswith("Bron:") or lines[i].startswith("Herkomst:")), len(lines))
    if tail - inhoud < 2:
        problems.append("onder ### Inhoud staat geen tekst")
    if not lines[-1].startswith("Herkomst:"):
        problems.append("de laatste regel is geen Herkomst:")
    for line in lines[tail:-1]:
        if not line.startswith("Bron:"):
            problems.append(f"tussen Inhoud en Herkomst staat een regel die geen Bron: is: {line}")
    return problems


def git_tracked(rel):
    result = subprocess.run(["git", "ls-files", "--", rel], cwd=WORTEL, capture_output=True, text=True, timeout=30)
    return result.returncode == 0 and bool(result.stdout.strip())


def bron_problems(line):
    """FE-9: de vorm van een regel Bron: en of de verwijzing bestaat."""
    match = re.match(r"^Bron: (?P<ref>[^|]+?)(?: \| (?P<topic>.+))?$", line)
    if not match:
        return [f"regel heeft niet de vorm `Bron: <verwijzing>` of `Bron: <verwijzing> | <onderwerp>`: {line}"]
    ref = match.group("ref").strip()
    if ref.startswith("http://") or ref.startswith("https://"):
        if not ref.startswith("https://github.com/Npuls-OKx/"):
            return [f"URL begint niet met https://github.com/Npuls-OKx/: {ref}"]
        return []
    deck = re.match(r"^(presentaties/src/[^,]+\.md), slide (\d+)$", ref)
    path = deck.group(1) if deck else ref
    if path.startswith("/") or ".." in Path(path).parts:
        return [f"verwijzing is geen pad vanaf de wortel van meta: {ref}"]
    if not git_tracked(path):
        return [f"pad staat niet in de commit: {path}"]
    if deck and not 1 <= int(deck.group(2)) <= slide_count(WORTEL / path):
        return [f"slide {deck.group(2)} bestaat niet in {path}"]
    return []


def topic_of(line):
    match = re.match(r"^Bron: [^|]+? \| (.+)$", line)
    return match.group(1).strip() if match else None


# ---------------------------------------------------------------- mermaid


NODE_DEF = re.compile(
    r"(?<![\w])([A-Za-z0-9_]+)\s*(\(\[|\[\[|\[\(|\(\(|\{\{|\[/|\[\\|\[|\(|\{|>)\s*(.*?)\s*"
    r"(\]\)|\]\]|\)\]|\)\)|\}\}|/\]|\\\]|\]|\)|\})")


def node_label(raw_label):
    label = raw_label.strip().strip('"').strip("'")
    label = re.split(r"<br\s*/?>", label)[0]
    return clean(re.sub(r"<[^>]+>", " ", label))


def parse_flowchart(block):
    """(kopregel, subgraphs, knopen): een subgraph als (label, diepte), een knoop als (label, pad van subgraphs)."""
    lines = [line.strip() for line in block.splitlines() if line.strip() and not line.strip().startswith("%%")]
    header = lines[0] if lines else ""
    subgraphs, nodes, stack = [], [], []
    for line in lines[1:]:
        if line.startswith("subgraph "):
            rest = line[len("subgraph "):].strip()
            match = re.match(r"^\S+?\s*\[\s*(.*?)\s*\]$", rest)
            label = node_label(match.group(1)) if match else node_label(rest)
            stack.append(label)
            subgraphs.append((label, len(stack)))
            continue
        if line == "end":
            if stack:
                stack.pop()
            continue
        if re.match(r"^(style|classDef|class|linkStyle|click|direction)\b", line):
            continue
        for match in NODE_DEF.finditer(line):
            nodes.append((node_label(match.group(3)), tuple(stack)))
    return header, subgraphs, nodes


def lagen_problems(block):
    """FE-19: vier subgraphs in vaste volgorde; elk product precies een keer, in precies een subgraph."""
    header, subgraphs, nodes = parse_flowchart(block)
    problems = []
    if header != "flowchart TB":
        problems.append(f"het blok begint niet met flowchart TB maar met {header!r}")
    if [label for label, _ in subgraphs] != LAYERS or any(depth != 1 for _, depth in subgraphs):
        problems.append(f"subgraphs zijn {[label for label, _ in subgraphs]}, verwacht precies {LAYERS}, niet genest")
    for product in PRODUCTS:
        found = [path for label, path in nodes if label == product]
        if len(found) != 1:
            problems.append(f"{product} staat {len(found)} keer als knooplabel in het blok")
        elif len(found[0]) != 1 or found[0][0] not in LAYERS:
            problems.append(f"{product} staat niet in precies een van de vier subgraphs")
    for label, path in nodes:
        if label not in PRODUCTS and (len(path) != 1 or path[0] not in ("Sector", "Implementatie")):
            problems.append(f"extra knoop {label} staat buiten Sector en Implementatie")
    return problems


def layer_of(block, product):
    _, _, nodes = parse_flowchart(block)
    for label, path in nodes:
        if label == product and len(path) == 1:
            return path[0]
    return None


# ---------------------------------------------------------------- export


def pdf_page_count(data):
    """Pagina's in een pdf: elk object `/Type /Page`, ook in gecomprimeerde objectstromen."""
    chunks = [data]
    for match in re.finditer(rb"stream\r?\n", data):
        end = data.find(b"endstream", match.end())
        if end < 0:
            continue
        try:
            chunks.append(zlib.decompressobj().decompress(data[match.end():end]))
        except zlib.error:
            pass
    return len(re.findall(rb"/Type\s*/Page(?![A-Za-z])", b"\n".join(chunks)))


def pptx_slide_texts(data_or_path):
    """Per slidenummer de tekst uit de `<a:t>`-elementen, in twee samenvoegingen.

    Eerst de runs per alinea zonder spatie en de alinea's met een spatie, daarna alle runs met een
    spatie. Een kop telt als hij in een van beide staat.
    """
    texts = {}
    with zipfile.ZipFile(data_or_path) as archive:
        for name in archive.namelist():
            match = re.match(r"^ppt/slides/slide(\d+)\.xml$", name)
            if not match:
                continue
            xml = archive.read(name).decode("utf-8")
            runs_of = lambda part: [html.unescape(t) for t in re.findall(r"<a:t(?:\s[^>]*)?>(.*?)</a:t>", part, re.S)]
            paragraphs = ["".join(runs_of(p)) for p in re.findall(r"<a:p\b.*?</a:p>", xml, re.S)]
            texts[int(match.group(1))] = (fold(" ".join(paragraphs)), fold(" ".join(runs_of(xml))))
    return texts


def git_out(*args):
    result = subprocess.run(["git", *args], cwd=WORTEL, capture_output=True, text=True, timeout=30)
    return result.stdout.strip() if result.returncode == 0 else ""


def last_commit(rel):
    """De laatste commit die het pad raakt, of een lege tekst."""
    return git_out("log", "-1", "--format=%H", "--", rel)


def adding_commit_time(rel):
    """De auteursdatum (epoch) van de commit die het pad het laatst toevoegde, of None.

    De auteursdatum blijft gelijk bij een rebase of een cherry-pick; de committerdatum verschuift dan.
    """
    out = git_out("log", "--diff-filter=A", "--format=%at", "--", rel).splitlines()
    return int(out[0]) if out and out[0].isdigit() else None


def is_ancestor(older, newer):
    result = subprocess.run(["git", "merge-base", "--is-ancestor", older, newer], cwd=WORTEL,
                            capture_output=True, text=True, timeout=30)
    return result.returncode == 0


# ---------------------------------------------------------------- overige controles


def besluit_problems(raw):
    """FE-30: het besluitblok op VRAAG."""
    root = tree(raw)
    blocks = [n for n in root.iter() if n.tag == "dl" and "np-besluit" in n.classes]
    if not blocks:
        return ["geen <dl class=\"np-besluit\">"]
    pairs, term = {}, None
    for child in blocks[0].children:
        if isinstance(child, Node) and child.tag == "dt":
            term = child.text()
        elif isinstance(child, Node) and child.tag == "dd" and term is not None:
            pairs[term] = child
            term = None
    problems = []
    for needed in ("Besluit nodig op", "Door"):
        if needed not in pairs:
            problems.append(f"geen term {needed} met een omschrijving")
    if problems:
        return problems
    items = [n.text() for n in pairs["Besluit nodig op"].iter() if n.tag == "li"]
    if not items:
        text = pairs["Besluit nodig op"].text()
        items = [p.strip() for p in re.split(r"(?:^|\s)\d+[.)]\s+", text) if p.strip()]
    if len(items) != 2:
        return [f"onder Besluit nodig op staan {len(items)} genummerde vragen, verwacht twee"]
    for i, question in enumerate(items, 1):
        if not question.endswith("?"):
            problems.append(f"vraag {i} eindigt niet op een vraagteken")
        first = re.findall(r"\w+", question.lower())[:1]
        if first and first[0] in QUESTION_WORDS:
            problems.append(f"vraag {i} begint met het vraagwoord {first[0]}")
    if not (has_word("verbinder", items[0]) and has_word("middenlaag", items[0])):
        problems.append("de eerste vraag noemt niet verbinder en middenlaag")
    if not has_word("opschalen", items[1]):
        problems.append("de tweede vraag noemt opschalen niet")
    if "senior architecten" not in pairs["Door"].text().lower():
        problems.append("onder Door staat geen senior architecten")
    return problems


def indent_of(node):
    style = node.attrs.get("style") or ""
    total = 0.0
    for value, unit in re.findall(r"(?:margin|padding)-left\s*:\s*([\d.]+)\s*(px|rem|em)?", style):
        total += float(value) * (16 if unit in ("rem", "em") else 1)
    return total


def trap_rows(root):
    """Per laag de kleinste elementen met een np-num en het woord van de laag, in documentvolgorde."""
    rows = {}
    for layer in ("sector", "domein", "solution", "implementatie"):
        candidates = [n for n in root.iter() if n is not root and has_word(layer, n.text())
                      and any("np-num" in d.classes for d in n.iter() if d is not n)]
        minimal = [n for n in candidates if not any(o is not n and n.contains(o) for o in candidates)]
        rows[layer] = minimal[0] if minimal else None
    return rows


def pipeline_steps(root):
    """De np-step en np-arrow in de eerste np-pipeline met stappen, in documentvolgorde."""
    for pipeline in with_class(root, "np-pipeline"):
        sequence, inside_step = [], []
        for node in pipeline.iter():
            if any(step.contains(node) for step in inside_step):
                continue
            if "np-step" in node.classes:
                sequence.append(("step", node))
                inside_step.append(node)
            elif "np-arrow" in node.classes:
                sequence.append(("arrow", node))
        if any(kind == "step" for kind, _ in sequence):
            return sequence
    return []


def manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def short_hash(path):
    """Zoals hash_van() in platen-inventariseren.py: de eerste zestien tekens van sha256."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]


def plate_problems(entry):
    """Een gebruikte plaat: de kopie en, bij een bron in meta, de bron hebben de hash uit het manifest.

    Alles wordt gelezen in de commit die getoetst wordt; een bron in Npuls-OKx/Public telt via de kopie,
    die gelijk moet zijn aan de hash die het manifest van die bron vastlegde.
    """
    name, expected = entry.get("kopie"), entry.get("hash")
    if not expected:
        return [f"{entry.get('naam')}: manifestregel zonder hash"]
    problems = []
    copy = PUBLIC / "platen" / name
    if not copy.is_file():
        problems.append(f"{name}: kopie ontbreekt onder presentaties/src/public/platen/")
    elif short_hash(copy) != expected:
        problems.append(f"{name}: kopie wijkt af van de hash {expected} in platen.json")
    if entry.get("bron") == "Npuls-OKx/meta":
        source = WORTEL / entry.get("pad", "")
        if not source.is_file():
            problems.append(f"{entry.get('naam')}: bron {entry.get('pad')} ontbreekt in meta")
        elif short_hash(source) != expected:
            problems.append(f"{entry.get('naam')}: bron wijkt af van de hash {expected} in platen.json")
    return problems


def fact_for(parent_text):
    """Het feit met de meest specifieke maat (de langste) die in de tekst van het ouderelement staat."""
    text = parent_text.lower()
    found = [fact for fact in BASELINE_FACTS if fact[2] in text]
    return max(found, key=lambda fact: len(fact[2])) if found else None


def big_number_problems(root):
    """FE-27: elk np-big-number koppelt zijn getallen aan precies de meest specifieke maat ernaast."""
    bigs = with_class(root, "np-big-number")
    if not bigs:
        return ["geen np-big-number"]
    problems, established = [], False
    for big in bigs:
        shown = numbers(big.text())
        parent = big.parent.text() if big.parent is not None else ""
        fact = fact_for(parent)
        if fact is None:
            problems.append(f"{big.text()}: geen maat uit de nulmeting naast het getal")
            continue
        main, allowed, measure, is_established = fact
        if main not in shown or not shown <= allowed:
            problems.append(f"{big.text()}: getal hoort niet bij de maat {measure}")
            continue
        if not is_established and not has_word("inschatting", parent):
            problems.append(f"{big.text()}: {measure} is een telling met oordeel en staat zonder inschatting")
        established = established or is_established
    if not problems and not established:
        problems.append("geen enkel getoond feit is een vaststelling")
    return problems


# ---------------------------------------------------------------- testbasis


class DeckTestCase(unittest.TestCase):
    _deck = None

    def deck(self):
        self.assertTrue(DECK_PATH.is_file(), f"het deck ontbreekt: {DECK_REL}")
        if DeckTestCase._deck is None:
            DeckTestCase._deck = Deck(DECK_PATH.read_text(encoding="utf-8"))
        return DeckTestCase._deck

    def slide(self, label):
        return self.deck().by_label(label)

    def labelled_slides(self):
        deck = self.deck()
        self.assertEqual(LABELS, [s.marker[1] if s.marker else None for s in deck.slides],
                         "de markeringen van de slides wijken af van FE-2")
        return deck.slides


# ---------------------------------------------------------------- opbouw


class StructureTests(DeckTestCase):
    def test_given_deck_when_split_like_tel_then_eight_slides_without_inner_rule_or_layout(self):
        """TE-1: het deck splitst in acht slides, zonder regel --- en zonder layoutkop binnen een slide."""
        # given
        deck = self.deck()
        # when
        inner_rules = [s.number for s in deck.slides if re.search(r"(?m)^---\s*$", s.raw)]
        layouts = [s.number for s in deck.slides if re.search(r"(?m)^layout\s*:", s.raw)]
        # then
        self.assertEqual(8, len(deck.slides))
        self.assertEqual([], inner_rules, "slides met een losse regel ---")
        self.assertEqual([], layouts, "slides met een eigen kop met layout")

    def test_given_deck_when_frontmatter_read_then_keys_of_source_decks_present(self):
        """TE-2: de deckkop heeft de sleutels theme, title, info, author, colorSchema, transition, mdc en fonts."""
        # given
        deck = self.deck()
        # when
        keys = set(re.findall(r"(?m)^([A-Za-z]+)\s*:", deck.frontmatter))
        # then
        self.assertTrue(deck.text.startswith("---"), "het deck begint niet met een deckkop")
        self.assertEqual([], [k for k in FRONTMATTER_KEYS if k not in keys])

    def test_given_slides_when_markers_read_then_numbers_and_labels_in_fixed_order(self):
        """TE-3: de eerste niet-lege regel van slide n is `<!-- n. LABEL -->` met de labels in vaste volgorde."""
        # given
        deck = self.deck()
        # when
        markers = [s.marker for s in deck.slides]
        # then
        self.assertEqual(list(enumerate(LABELS, 1)), markers)

    def test_given_title_slide_when_read_then_background_h1_kernzin_and_meta_line(self):
        """TE-4: TITEL heeft de Npuls-achtergrond, een h1, direct daaronder de kernzin en een regel met publiek, pijler en datum."""
        # given
        slide = self.slide("TITEL")
        kernzin = slide.parts()["kernzin"] or ""
        # when
        title = slide.heading()
        after_title = slide.visible.split(title, 1)[1].strip() if title and title in slide.visible else ""
        meta_lines = [line for line in slide.raw.splitlines()
                      if all(w in visible(line) for w in ("senior architecten", "Leren Zonder Drempels",
                                                          "16 december 2026"))]
        # then
        self.assertTrue(re.search(r'class="[^"]*\bnp-bg\b[^"]*"[^>]*url\(/npuls/powerpoint_slides/Slide1\.PNG\)',
                                  slide.raw), "geen np-bg met Slide1.PNG")
        self.assertTrue(title, "geen <h1> met tekst")
        self.assertTrue(kernzin and after_title.startswith(norm(kernzin)), "de kernzin staat niet direct onder de titel")
        self.assertTrue(meta_lines, "geen regel met senior architecten, Leren Zonder Drempels en 16 december 2026")

    def test_given_slides_two_to_eight_when_headings_counted_then_one_unique_heading_each(self):
        """TE-5: slides 2 tot en met 8 hebben elk precies een regel die begint met `# `, en de koppen zijn uniek."""
        # given
        slides = self.labelled_slides()[1:]
        # when
        counts = {s.number: len(s.headings()) for s in slides}
        headings = [s.heading() for s in slides]
        # then
        self.assertEqual({n: 1 for n in range(2, 9)}, counts)
        self.assertEqual(len(headings), len(set(headings)), "koppen zijn niet uniek")

    def test_given_toc_when_read_then_five_content_headings_in_order_with_np_num(self):
        """TE-6: INHOUDSOPGAVE noemt de koppen van slides 4 tot en met 8 in volgorde, genummerd 1 tot en met 5 in np-num, en geen andere slidekop."""
        # given
        slides = self.labelled_slides()
        toc = slides[1]
        expected = [s.heading() for s in slides[3:]]
        # when
        own_heading = toc.heading()
        text = toc.visible.replace(own_heading, " ", 1)
        positions = [text.find(h) for h in expected]
        nums = [n.text() for n in with_class(toc.root, "np-num")]
        # then
        self.assertNotIn(-1, positions, f"niet elke kop staat letterlijk in de inhoudsopgave: {expected}")
        self.assertEqual(sorted(positions), positions, "de koppen staan niet in de volgorde van het deck")
        self.assertEqual(["1", "2", "3", "4", "5"], nums)
        for other in (slides[0].heading(), slides[2].heading()):
            self.assertNotIn(other, text, f"een andere slidekop staat in de inhoudsopgave: {other}")


# ---------------------------------------------------------------- notities


class NoteTests(DeckTestCase):
    def test_given_each_slide_when_note_parsed_then_fixed_structure(self):
        """TE-7: elke slide heeft een notitie als laatste commentaar met Kernzin, Sleutelwoorden, Pitch, Inhoud, Bron en Herkomst in vaste volgorde."""
        # given
        slides = self.labelled_slides()
        # when
        problems = {s.number: note_problems(s.note) for s in slides}
        # then
        self.assertEqual({}, {n: p for n, p in problems.items() if p})

    def test_given_note_without_inhoud_when_checked_then_problem_reported(self):
        """TE-7: een notitie zonder kop Inhoud levert een melding op."""
        # given
        note = "\nKernzin: Een zin.\nSleutelwoorden: a, b, c\n### Pitch\nTekst.\nHerkomst: nieuw, een eigen reden hier\n"
        # when
        problems = note_problems(note)
        # then
        self.assertTrue(any("### Inhoud" in p for p in problems))

    def test_given_note_with_bron_after_herkomst_when_checked_then_problem_reported(self):
        """TE-7: een notitie die niet op Herkomst eindigt levert een melding op."""
        # given
        note = ("Kernzin: Een zin.\nSleutelwoorden: a, b, c\n### Pitch\nTekst.\n### Inhoud\nMeer.\n"
                "Herkomst: nieuw, een eigen reden hier\nBron: AGENTS.md\n")
        # when
        problems = note_problems(note)
        # then
        self.assertIn("de laatste regel is geen Herkomst:", problems)

    def test_given_pitch_when_read_then_short_spoken_text_without_issue_path_or_url(self):
        """TE-8: Pitch telt per slide hooguit honderd woorden en bevat geen issuenummer, bestandspad of URL."""
        # given
        slides = self.labelled_slides()
        problems = []
        for s in slides:
            pitch = " ".join(s.parts()["pitch"])
            # when
            if not pitch:
                problems.append(f"slide {s.number}: geen Pitch")
            if len(words(pitch)) > 100:
                problems.append(f"slide {s.number}: Pitch telt {len(words(pitch))} woorden")
            if re.search(r"#\d", pitch):
                problems.append(f"slide {s.number}: issuenummer in Pitch")
            if re.search(r"https?://|www\.", pitch):
                problems.append(f"slide {s.number}: URL in Pitch")
            if re.search(r"[\w.-]+/[\w./-]+|\b[\w-]+\.(md|json|py|svg|png|jpg|pdf|pptx|yaml|yml)\b", pitch):
                problems.append(f"slide {s.number}: bestandspad in Pitch")
        # then
        self.assertEqual([], problems)

    def test_given_numbers_on_slide_when_compared_with_inhoud_then_each_explained_with_source(self):
        """TE-9: elk getal in de zichtbare tekst, behalve in np-num, staat ook in Inhoud, en de notitie heeft dan een regel Bron:."""
        # given
        slides = self.labelled_slides()
        problems = []
        for s in slides:
            without_num = re.sub(r'<(\w+)\b[^>]*\bclass="[^"]*\bnp-num\b[^"]*"[^>]*>.*?</\1>', " ", s.raw, flags=re.S)
            # when
            shown = numbers(visible(without_num))
            parts = s.parts()
            missing = shown - numbers(" ".join(parts["inhoud"]))
            # then
            if missing:
                problems.append(f"slide {s.number}: getallen niet in Inhoud: {sorted(missing)}")
            if shown and not parts["bron"]:
                problems.append(f"slide {s.number}: getallen zonder regel Bron:")
        self.assertEqual([], problems)

    def test_given_bron_lines_when_checked_then_form_and_reference_valid(self):
        """TE-10: elke regel Bron: heeft de vaste vorm, met een pad in de commit, een bestaande slide of een URL van Npuls-OKx, en een zichtbaar onderwerp."""
        # given
        slides = self.labelled_slides()
        problems = []
        for s in slides:
            for line in s.parts()["bron"]:
                # when
                problems += [f"slide {s.number}: {p}" for p in bron_problems(line)]
                topic = topic_of(line)
                if topic and topic.lower() not in s.visible.lower():
                    problems.append(f"slide {s.number}: onderwerp {topic} staat niet zichtbaar op de slide")
        # then
        self.assertEqual([], problems)

    def test_given_external_url_when_bron_checked_then_problem_reported(self):
        """TE-10: een URL buiten github.com/Npuls-OKx is geen geldige bron."""
        # given
        line = "Bron: https://example.org/stuk | iets"
        # when
        problems = bron_problems(line)
        # then
        self.assertEqual(1, len(problems))

    def test_given_missing_path_or_slide_when_bron_checked_then_problem_reported(self):
        """TE-10: een pad dat niet in de commit staat, of een slide voorbij het eind van een deck, levert een melding op."""
        # given
        missing = "Bron: presentaties/src/bestaat_niet_620.md"
        too_far = f"Bron: presentaties/src/{SOURCE_DECKS[1]}, slide {slide_count(WORTEL / 'presentaties/src' / SOURCE_DECKS[1]) + 1}"
        # when
        found = bron_problems(missing) + bron_problems(too_far)
        # then
        self.assertEqual(2, len(found))

    def test_given_herkomst_lines_when_checked_then_source_slide_or_reason_and_all_three_decks_used(self):
        """TE-11: Herkomst noemt een bronslide uit de drie decks binnen hun aantal slides, of nieuw met een reden van drie woorden; elk deck komt voor."""
        # given
        slides = self.labelled_slides()
        problems, used = [], set()
        for s in slides:
            line = s.parts()["herkomst"] or ""
            # when
            new = re.match(r"^Herkomst: nieuw, (.+)$", line)
            if new:
                if len(words(new.group(1))) < 3:
                    problems.append(f"slide {s.number}: reden korter dan drie woorden")
                continue
            body = line[len("Herkomst: "):] if line.startswith("Herkomst: ") else ""
            for item in body.split("; ") if body else [""]:
                match = re.match(r"^(\S+\.md), slide (\d+)$", item)
                if not match or match.group(1) not in SOURCE_DECKS:
                    problems.append(f"slide {s.number}: herkomst buiten de vorm of de drie decks: {item!r}")
                    continue
                if not 1 <= int(match.group(2)) <= slide_count(WORTEL / "presentaties/src" / match.group(1)):
                    problems.append(f"slide {s.number}: slide {match.group(2)} bestaat niet in {match.group(1)}")
                used.add(match.group(1))
        # then
        self.assertEqual([], problems)
        self.assertEqual(set(SOURCE_DECKS), used, "niet elk van de drie decks komt voor als herkomst")


# ---------------------------------------------------------------- kernzin, sleutelwoorden, drager


class CarrierTests(DeckTestCase):
    def test_given_kernzin_when_compared_with_slide_then_short_and_literally_visible(self):
        """TE-12: de kernzin telt hooguit vijftien woorden, staat letterlijk in de zichtbare tekst en op slides 2 tot en met 8 in np-bottomline."""
        # given
        slides = self.labelled_slides()
        problems = []
        for s in slides:
            kernzin = norm(s.parts()["kernzin"] or "")
            # when
            if not kernzin or len(words(kernzin)) > 15:
                problems.append(f"slide {s.number}: kernzin ontbreekt of telt meer dan vijftien woorden")
            if kernzin not in s.visible:
                problems.append(f"slide {s.number}: kernzin staat niet letterlijk op de slide")
            if s.number > 1 and not any(kernzin in n.text() for n in with_class(s.root, "np-bottomline")):
                problems.append(f"slide {s.number}: kernzin staat niet in een np-bottomline")
        # then
        self.assertEqual([], problems)

    def test_given_sleutelwoorden_when_compared_with_slide_then_three_to_five_all_visible(self):
        """TE-13: Sleutelwoorden noemt drie tot en met vijf woorden, elk zichtbaar op de slide of als knooplabel in een mermaid-blok."""
        # given
        slides = self.labelled_slides()
        problems = []
        for s in slides:
            keywords = s.parts()["sleutelwoorden"]
            labels = " ".join(label for block in s.mermaid() for label, _ in parse_flowchart(block)[1])
            labels += " " + " ".join(label for block in s.mermaid() for label, _ in parse_flowchart(block)[2])
            # when
            if not 3 <= len(keywords) <= 5:
                problems.append(f"slide {s.number}: {len(keywords)} sleutelwoorden")
            for word in keywords:
                if word.lower() not in s.visible.lower() and word.lower() not in labels.lower():
                    problems.append(f"slide {s.number}: sleutelwoord {word} staat niet op de slide")
        # then
        self.assertEqual([], problems)

    def test_given_each_slide_when_searched_for_carrier_then_at_least_one_found(self):
        """TE-14: elke slide heeft een drager: plaat onder /platen/, mermaid, inline svg, np-pipeline of pictogram met een woord ernaast."""
        # given
        slides = self.labelled_slides()
        missing = []
        for s in slides:
            # when
            icons = [n for n in s.root.iter() if re.match(r"^(carbon|mdi)-", n.tag)]
            has_icon = any(n.parent is not None and any(c.isalnum() for c in n.parent.text()) for n in icons)
            found = (any(n.tag == "img" and (n.attrs.get("src") or "").startswith("/platen/") for n in s.root.iter())
                     or bool(s.mermaid()) or any(n.tag == "svg" for n in s.root.iter())
                     or bool(with_class(s.root, "np-pipeline")) or has_icon)
            if not found:
                missing.append(s.number)
        # then
        self.assertEqual([], missing, "slides zonder drager")

    def test_given_asset_references_when_resolved_then_files_exist_and_plates_are_clean(self):
        """TE-15: elke src en url wijst naar een bestand onder public; elke /platen/-naam is een kopie in platen.json waarvan kopie en meta-bron de hash uit het manifest hebben."""
        # given
        text = self.deck().text
        refs = re.findall(r"""src=["'](/[^"']+)["']""", text) + re.findall(r"url\((/[^)]+)\)", text)
        entries = manifest()["platen"]
        # when
        missing = [r for r in refs if not (PUBLIC / r.lstrip("/")).is_file()]
        plates = sorted({r[len("/platen/"):] for r in refs if r.startswith("/platen/")})
        unmanifested = [p for p in plates if not any(e.get("kopie") == p for e in entries)]
        reported = [m for p in plates for e in entries if e.get("kopie") == p for m in plate_problems(e)]
        # then
        self.assertEqual([], missing, "verwijzingen zonder bestand onder presentaties/src/public/")
        self.assertEqual([], unmanifested, "platen zonder regel in presentaties/platen.json")
        self.assertEqual([], reported, "platen die afwijken van hun hash in platen.json")

    def test_given_deck_when_word_counter_runs_then_exit_zero_and_no_em_dash(self):
        """TE-16: tel-woorden.py eindigt met exitcode 0 op het deck, en het deck bevat geen em-dash."""
        # given
        self.deck()
        # when
        result = subprocess.run([sys.executable, str(WORTEL / "presentaties" / "tel-woorden.py"), str(DECK_PATH)],
                                capture_output=True, text=True, timeout=60)
        text = DECK_PATH.read_text(encoding="utf-8")
        # then
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        for dash in ("\u2014", "&mdash;", "&#8212;", "&#x2014;"):
            self.assertNotIn(dash, text)


# ---------------------------------------------------------------- context


class ContextTests(DeckTestCase):
    def test_given_context_when_read_then_question_and_staircase_of_four_layers(self):
        """TE-17: CONTEXT noemt Verbinder Architectuur en de vier lagen als trap: een rij met np-num per laag, in volgorde, met oplopende margin-left of padding-left; de kernzin verbindt."""
        # given
        slide = self.slide("CONTEXT")
        # when
        rows = trap_rows(slide.root)
        order = [r for r in rows.values() if r is not None]
        all_nodes = list(slide.root.iter())
        positions = [next(i for i, n in enumerate(all_nodes) if n is r) for r in order]
        indents = [indent_of(r) for r in order]
        # then
        self.assertIn("Verbinder Architectuur", slide.visible)
        self.assertEqual([], [k for k, r in rows.items() if r is None], "lagen zonder rij met np-num")
        self.assertEqual(sorted(positions), positions, "de lagen staan niet van sector naar implementatie")
        self.assertTrue(all(a < b for a, b in zip(indents, indents[1:])), f"inspringing loopt niet op: {indents}")
        self.assertTrue(re.search(r"\bverbind(en|t)\b", slide.parts()["kernzin"] or "", re.I))

    def test_given_context_when_read_then_middle_layer_labelled_and_risk_named(self):
        """TE-18: in de trap omvat een element met middenlaag de rijen domein en solution en niet sector en implementatie; het risico noemt implementatie en middenlaag; kernzin of sleutelwoord noemt middenlaag."""
        # given
        slide = self.slide("CONTEXT")
        rows = trap_rows(slide.root)
        self.assertNotIn(None, rows.values(), "trap onvolledig")
        # when
        middle = [n for n in slide.root.iter() if has_word("middenlaag", n.text())
                  and n.contains(rows["domein"]) and n.contains(rows["solution"])
                  and not n.contains(rows["sector"]) and not n.contains(rows["implementatie"])]
        risk = [n for n in slide.root.iter() if has_word("middenlaag", n.text()) and has_word("implementatie", n.text())
                and not any(n.contains(r) or r.contains(n) for r in rows.values())]
        parts = slide.parts()
        # then
        self.assertTrue(middle, "geen label middenlaag om domein en solution")
        self.assertTrue(risk, "geen risico in steekwoorden met implementatie en middenlaag buiten de trap")
        self.assertTrue(has_word("middenlaag", parts["kernzin"] or "")
                        or any(has_word("middenlaag", w) for w in parts["sleutelwoorden"]))

    def test_given_deck_when_searched_for_quotes_then_no_citation_mail_or_address(self):
        """TE-19: geen regel met >, geen blockquote, geen tekst tussen aanhalingstekens op CONTEXT of in haar notitie, geen e-mailadres, geen mailbestand in git."""
        # given
        deck = self.deck()
        context = self.slide("CONTEXT")
        prose = re.sub(r"```.*?```", " ", deck.text, flags=re.S)
        # when
        quoted = re.findall(r'"[^"\n]+"|“[^”\n]+”|„[^“”\n]+[“”]|'
                            r"‘[^’\n]+’|(?<!\w)'[^'\n]+'(?!\w)",
                            context.visible + "\n" + (context.note or ""))
        mail_files = subprocess.run(["git", "ls-files", "*.eml", "*.msg"], cwd=WORTEL,
                                    capture_output=True, text=True, timeout=30).stdout.split()
        # then
        self.assertFalse(re.search(r"(?m)^\s*>", prose), "regel die begint met >")
        self.assertNotIn("<blockquote", deck.text.lower())
        self.assertEqual([], quoted, "tekst tussen aanhalingstekens op CONTEXT")
        self.assertFalse(re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", deck.text), "e-mailadres in het deck")
        self.assertEqual([], mail_files, "mailbestand in de repository")


# ---------------------------------------------------------------- lagen en route


SAMPLE_LAGEN = "flowchart TB\n" + "".join(
    f"  subgraph {layer}\n" + "".join(f"    p{i}_{j}[\"{p}\"]\n" for j, p in enumerate(PRODUCTS) if j % 4 == i)
    + "  end\n" for i, layer in enumerate(LAYERS))


class LayerTests(DeckTestCase):
    def lagen_block(self):
        blocks = self.slide("LAGEN").mermaid()
        flowcharts = [b for b in blocks if parse_flowchart(b)[0].startswith("flowchart")]
        self.assertEqual(1, len(flowcharts), "LAGEN heeft niet precies een mermaid-flowchart")
        return flowcharts[0]

    def test_given_lagen_when_mermaid_parsed_then_four_layers_and_each_product_once(self):
        """TE-20: LAGEN heeft een flowchart TB met de subgraphs Sector, Domein, Solution, Implementatie; elk van de 25 producten staat precies een keer in een ervan; een extra knoop alleen in Sector of Implementatie."""
        # given
        block = self.lagen_block()
        # when
        problems = lagen_problems(block)
        # then
        self.assertEqual([], problems)

    def test_given_valid_sample_when_lagen_checked_then_no_problem(self):
        """TE-20: een voorbeeld met elk product in een van de vier lagen levert geen melding op."""
        # given
        block = SAMPLE_LAGEN
        # when
        problems = lagen_problems(block)
        # then
        self.assertEqual([], problems)

    def test_given_duplicate_product_or_fifth_subgraph_when_lagen_checked_then_problems_reported(self):
        """TE-20: een product dat twee keer staat, of een vijfde subgraph, levert een melding op."""
        # given
        duplicate = SAMPLE_LAGEN.replace("  end\n", "    x[\"Backlog\"]\n  end\n", 1)
        fifth = SAMPLE_LAGEN + "  subgraph Extra\n    m[\"MORA\"]\n  end\n"
        # when
        found_duplicate = lagen_problems(duplicate)
        found_fifth = lagen_problems(fifth)
        # then
        self.assertTrue(any("Backlog staat 2 keer" in p for p in found_duplicate))
        self.assertTrue(any("subgraphs zijn" in p for p in found_fifth))

    def test_given_product_breakdown_svg_when_text_joined_then_each_of_the_25_products_named(self):
        """TE-21: elk van de 25 producten uit de vaste productset staat als tekst in product-breakdown-v0.2.0.svg."""
        # given
        svg = BREAKDOWN_SVG.read_text(encoding="utf-8")
        # when
        text = norm(" ".join(re.findall(r"<text[^>]*>(.*?)</text>", svg, flags=re.S)))
        text = re.sub(r"<[^>]+>", " ", text)
        # then
        self.assertEqual([], [p for p in PRODUCTS if p not in norm(text)])

    def test_given_lagen_when_read_then_mora_in_sector_sources_and_layer_numbers(self):
        """TE-22: Sector op LAGEN bevat de knoop MORA; Inhoud noemt laag 4, laag 6 en laag 7; de notitie heeft de bronnen sectorketen, product breakdown en een comment onder #620."""
        # given
        block = self.lagen_block()
        parts = self.slide("LAGEN").parts()
        # when
        mora = [path for label, path in parse_flowchart(block)[2] if label.startswith("MORA")]
        inhoud = " ".join(parts["inhoud"]).lower()
        decision = [line for line in parts["bron"]
                    if line.startswith("Bron: https://github.com/Npuls-OKx/meta/issues/620#issuecomment-")]
        # then
        self.assertIn(("Sector",), mora)
        for layer in ("laag 4", "laag 6", "laag 7"):
            self.assertTrue(has_word(layer, inhoud), f"Inhoud noemt {layer} niet")
        self.assertIn("Bron: project/sectorketen-viewpoint.md", parts["bron"])
        self.assertIn("Bron: architecture/product-breakdown/README.md", parts["bron"])
        self.assertTrue(decision, "geen bron met een comment onder #620")

    def test_given_route_when_pipeline_read_then_five_steps_with_exact_titles_and_layer_labels(self):
        """TE-23: ROUTE heeft een np-pipeline met vijf np-step en een np-arrow tussen elk paar; het eerste strong van stap i is exact de i-de titel; stap 1 draagt Kader met laag 2 in Inhoud, stap 2 tot en met 5 de subgraph van hun product op LAGEN."""
        # given
        slide = self.slide("ROUTE")
        lagen = self.lagen_block()
        # when
        sequence = pipeline_steps(slide.root)
        kinds = [kind for kind, _ in sequence]
        steps = [node for kind, node in sequence if kind == "step"]
        titles = [next((n.text() for n in step.iter() if n.tag == "strong"), "") for step in steps]
        # then
        self.assertEqual(["step"] + ["arrow", "step"] * 4, kinds)
        self.assertEqual(ROUTE_STEPS, titles)
        for i, (title, step) in enumerate(zip(titles, steps), 1):
            labels = [w for w in ["Kader"] + LAYERS if has_word(w, step.text())]
            expected = "Kader" if i == 1 else layer_of(lagen, title)
            self.assertIsNotNone(expected, f"stap {i}: {title} staat niet in een subgraph op LAGEN")
            self.assertEqual([expected], labels, f"stap {i} draagt niet alleen het label {expected}")
        self.assertTrue(has_word("laag 2", " ".join(slide.parts()["inhoud"])), "Inhoud noemt laag 2 niet")
        self.assertIn("Bron: architecture/product-breakdown/README.md", slide.parts()["bron"])

    def test_given_route_and_brede_werking_when_read_then_model_card_outside_pipeline_and_families_in_order(self):
        """TE-24: op ROUTE is het enige element met accent-orange een np-card buiten de np-pipeline, met eerste strong Informatiemodel OKx, herbruikbaar en gebruikt in Leerroute scenario uitwerking; BREDE WERKING noemt de zeven families in volgorde, met de bron van het informatiemodel."""
        # given
        root = self.slide("ROUTE").root
        wide = self.slide("BREDE WERKING")
        # when
        orange = [n for n in root.iter() if "accent-orange" in n.classes]
        pipelines = with_class(root, "np-pipeline")
        card = orange[0] if len(orange) == 1 else None
        position, positions = 0, []
        for family in FAMILIES:
            position = wide.visible.lower().find(family, position)
            positions.append(position)
        # then
        self.assertIsNotNone(card, f"ROUTE heeft {len(orange)} elementen met accent-orange, verwacht een")
        self.assertIn("np-card", card.classes)
        self.assertFalse(any(p.contains(card) for p in pipelines), "de kaart staat in de np-pipeline")
        self.assertEqual("Informatiemodel OKx", next((n.text() for n in card.iter() if n.tag == "strong"), ""))
        self.assertTrue(has_word("herbruikbaar", card.text()))
        self.assertIn("gebruikt in Leerroute scenario uitwerking", card.text())
        self.assertNotIn(-1, positions, "niet elke familie staat in volgorde op BREDE WERKING")
        self.assertIn("Bron: architecture/model/informatiemodel/informatiemodel.md", wide.parts()["bron"])

    def test_given_edge_before_node_when_mermaid_parsed_then_label_read(self):
        """TE-20: een knoop direct na een pijl, zoals a-->b["Backlog"], levert het label Backlog op."""
        # given
        block = 'flowchart TB\n  subgraph Domein\n    a-->b["Backlog"]\n    c --> d[Roadmap]\n  end\n'
        # when
        labels = [label for label, _ in parse_flowchart(block)[2]]
        # then
        self.assertEqual(["Backlog", "Roadmap"], labels)

# ---------------------------------------------------------------- brede werking


class WideTests(DeckTestCase):
    def table_rows(self):
        slide = self.slide("BREDE WERKING")
        tables = [n for n in slide.root.iter() if n.tag == "table"]
        self.assertTrue(tables, "BREDE WERKING heeft geen <table>")
        rows = [n for n in tables[0].iter() if n.tag == "tr"]
        cells = [[c for c in row.children if isinstance(c, Node) and c.tag in ("td", "th")] for row in rows]
        return slide, cells

    def test_given_table_when_read_then_family_columns_initiative_rows_and_checkmarks(self):
        """TE-25: de tabel heeft acht kolommen, de laatste zeven koppen de families; ten minste drie rijen met MORA en Verbinder Architectuur, Afsprakenstelsel leermiddelen en een andere pijler; elke rij een vinkje."""
        # given
        _, cells = self.table_rows()
        # when
        header = [c.text().lower() for c in cells[0]] if cells else []
        body = cells[1:]
        labels = [row[0].text() for row in body if row]
        checks = [sum(1 for c in row[1:] if any(n.tag == "carbon-checkmark" for n in c.iter())) for row in body]
        # then
        self.assertEqual(8, len(header))
        self.assertEqual(FAMILIES, header[1:])
        self.assertEqual([8] * len(body), [len(row) for row in body], "niet elke rij heeft acht cellen")
        self.assertIn("MORA en Verbinder Architectuur", labels)
        self.assertIn("Afsprakenstelsel leermiddelen", labels)
        others = [label for label in labels if label and label not in
                  ("MORA en Verbinder Architectuur", "Afsprakenstelsel leermiddelen", "andere pijlers")]
        self.assertTrue(others, "geen rij met de naam van een andere pijler of voorziening")
        self.assertNotIn(0, checks, "een rij zonder vinkje")

    def test_given_table_rows_when_note_read_then_source_and_families_per_row(self):
        """TE-26: per rij heeft de notitie een regel Bron: met de rij als onderwerp, en een regel in Inhoud met het label en de aangevinkte families."""
        # given
        slide, cells = self.table_rows()
        parts = slide.parts()
        problems = []
        for row in cells[1:]:
            label = row[0].text()
            fits = [FAMILIES[i] for i, c in enumerate(row[1:8]) if any(n.tag == "carbon-checkmark" for n in c.iter())]
            # when
            if not any(topic_of(line) == label for line in parts["bron"]):
                problems.append(f"{label}: geen regel Bron: <verwijzing> | {label}")
            if not any(label.lower() in line.lower() and all(f in line.lower() for f in fits)
                       for line in parts["inhoud"]):
                problems.append(f"{label}: geen regel in Inhoud met de families {fits}")
        # then
        self.assertTrue(cells[1:], "de tabel heeft geen rijen")
        self.assertEqual([], problems)

    def test_given_brede_werking_when_read_then_hypothesis_with_source_591(self):
        """TE-27: BREDE WERKING toont hypothese en de notitie heeft de bron #591 met Afsprakenstelsel leermiddelen."""
        # given
        slide = self.slide("BREDE WERKING")
        # when
        bron = slide.parts()["bron"]
        # then
        self.assertTrue(has_word("hypothese", slide.visible))
        self.assertIn("Bron: https://github.com/Npuls-OKx/meta/issues/591 | Afsprakenstelsel leermiddelen", bron)


# ---------------------------------------------------------------- werkwijze en vraag


class WorkflowTests(DeckTestCase):
    def test_given_werkwijze_when_pipeline_read_then_six_steps_with_two_stops(self):
        """TE-28: WERKWIJZE heeft een np-pipeline met zes np-step in vaste volgorde, akkoord bij Criteria, groen licht bij Tegenlezing, agent, poort, het agentpictogram en de bron van de product-flow."""
        # given
        slide = self.slide("WERKWIJZE")
        # when
        steps = [node.text() for kind, node in pipeline_steps(slide.root) if kind == "step"]
        # then
        self.assertEqual(6, len(steps))
        for name, text in zip(WORKFLOW_STEPS, steps):
            self.assertIn(name.lower(), text.lower())
        self.assertIn("akkoord", steps[0].lower())
        self.assertIn("groen licht", steps[2].lower())
        self.assertIn("agent", slide.visible.lower())
        self.assertIn("poort", slide.visible.lower())
        self.assertIn("<carbon-machine-learning-model", slide.raw)
        self.assertIn("Bron: .agents/skills/okx-product-flow/SKILL.md", slide.parts()["bron"])

    def test_given_big_numbers_when_compared_with_baseline_then_each_bound_to_its_measure(self):
        """TE-29: elk np-big-number op WERKWIJZE bevat het hoofdgetal en alleen getallen van het feit met de meest specifieke maat in zijn ouderelement; een telling met oordeel staat met inschatting; ten minste een feit is een vaststelling; de notitie heeft de bron van de nulmeting."""
        # given
        slide = self.slide("WERKWIJZE")
        # when
        problems = big_number_problems(slide.root)
        # then
        self.assertEqual([], problems)
        self.assertIn(BASELINE_BRON, slide.parts()["bron"])

    def test_given_number_next_to_wrong_measure_when_checked_then_problem_reported(self):
        """TE-29: 20 naast de maat pull requests met minstens een criterium met testgeval is een fout feit."""
        # given
        root = tree('<div><span class="np-big-number">20</span> pull requests met minstens een criterium met testgeval</div>')
        # when
        problems = big_number_problems(root)
        # then
        self.assertEqual(1, len(problems))
        self.assertIn("hoort niet bij de maat", problems[0])

    def test_given_judgement_without_estimate_or_no_established_fact_when_checked_then_problems_reported(self):
        """TE-29: een telling met oordeel zonder inschatting, of alleen inschattingen, levert een melding op."""
        # given
        bare = tree('<div><span class="np-big-number">36 (69%)</span> bevindingen die een testgeval had kunnen vangen</div>')
        only_estimate = tree('<div><span class="np-big-number">44 (34%)</span> criteria met een testgeval, inschatting</div>')
        # when
        found_bare = big_number_problems(bare)
        found_estimate = big_number_problems(only_estimate)
        # then
        self.assertTrue(any("zonder inschatting" in p for p in found_bare))
        self.assertEqual(["geen enkel getoond feit is een vaststelling"], found_estimate)

    def test_given_established_and_estimated_facts_when_checked_then_no_problem(self):
        """TE-29: een vaststelling naast een inschatting met het woord inschatting levert geen melding op."""
        # given
        root = tree('<div><div><span class="np-big-number">129</span> acceptatiecriteria</div>'
                    '<div><span class="np-big-number">44 (34%)</span> criteria met een testgeval, inschatting</div></div>')
        # when
        problems = big_number_problems(root)
        # then
        self.assertEqual([], problems)

    def test_given_werkwijze_when_read_then_baseline_scope_and_follow_up_measurement(self):
        """TE-30: WERKWIJZE noemt nulmeting met twintig pull requests van 11 november tot en met 9 december 2026, en nameting."""
        # given
        text = self.slide("WERKWIJZE").visible.lower()
        # when
        scope = ("20 pull requests" in text or "twintig pull requests" in text)
        # then
        self.assertIn("nulmeting", text)
        self.assertIn("nameting", text)
        self.assertTrue(scope, "omvang van twintig pull requests ontbreekt")
        self.assertIn("11 november", text)
        self.assertIn("9 december 2026", text)

    def test_given_vraag_when_read_then_three_offer_cards_in_order(self):
        """TE-31: VRAAG toont OKx biedt met precies drie np-card, met in de titel informatiemodel, koppelvlakspecificatie en werkwijze, en noemt middenlaag."""
        # given
        slide = self.slide("VRAAG")
        # when
        titles = [n.first_text().lower() for n in with_class(slide.root, "np-card")]
        # then
        self.assertIn("OKx biedt", slide.visible)
        self.assertEqual(3, len(titles))
        for word, title in zip(("informatiemodel", "koppelvlakspecificatie", "werkwijze"), titles):
            self.assertIn(word, title)
        self.assertTrue(has_word("middenlaag", slide.visible))

    def test_given_vraag_when_besluit_read_then_two_closed_questions_for_senior_architects(self):
        """TE-32: VRAAG heeft een np-besluit met twee gesloten vragen onder Besluit nodig op, de eerste over verbinder en middenlaag, de tweede over opschalen, en senior architecten onder Door."""
        # given
        slide = self.slide("VRAAG")
        # when
        problems = besluit_problems(slide.raw)
        # then
        self.assertEqual([], problems)

    def test_given_open_question_when_besluit_checked_then_problem_reported(self):
        """TE-32: een vraag die met een vraagwoord begint, of zonder vraagteken eindigt, levert een melding op."""
        # given
        raw = ('<dl class="np-besluit"><dt>Besluit nodig op</dt><dd><ol>'
               "<li>Welke rol krijgt OKx als verbinder van de middenlaag?</li><li>Het team opschalen</li></ol></dd>"
               "<dt>Door</dt><dd>senior architecten</dd></dl>")
        # when
        problems = besluit_problems(raw)
        # then
        self.assertIn("vraag 1 begint met het vraagwoord welke", problems)
        self.assertIn("vraag 2 eindigt niet op een vraagteken", problems)

    def test_given_deck_when_visible_words_read_then_no_direct_address(self):
        """TE-33: de zichtbare tekst van het deck bevat de woorden u, je en jullie niet."""
        # given
        slides = self.labelled_slides()
        # when
        found = {s.number: sorted({w for w in re.findall(r"\w+", s.visible.lower()) if w in ("u", "je", "jullie")})
                 for s in slides}
        # then
        self.assertEqual({}, {n: w for n, w in found.items() if w})


# ---------------------------------------------------------------- platen en export


class ExportTests(DeckTestCase):
    def test_given_deck_when_plates_counted_then_two_slides_with_plates_and_product_breakdown(self):
        """TE-34: ten minste twee slides tonen een plaat uit platen.json, en LAGEN of ROUTE toont product-breakdown.svg met manifestregel product-breakdown versie 0.2.0."""
        # given
        slides = self.labelled_slides()
        entries = manifest()["platen"]
        kopies = {e.get("kopie") for e in entries if e.get("kopie")}
        # when
        with_plate = [s.number for s in slides
                      if any(n.tag == "img" and (n.attrs.get("src") or "")[len("/platen/"):] in kopies
                             and (n.attrs.get("src") or "").startswith("/platen/") for n in s.root.iter())]
        breakdown = [s.marker[1] for s in slides if s.marker[1] in ("LAGEN", "ROUTE")
                     and any(n.tag == "img" and n.attrs.get("src") == "/platen/product-breakdown.svg"
                             for n in s.root.iter())]
        entry = [e for e in entries if e.get("naam") == "product-breakdown"]
        # then
        self.assertGreaterEqual(len(with_plate), 2)
        self.assertTrue(breakdown, "product-breakdown.svg staat niet op LAGEN of ROUTE")
        self.assertEqual(1, len(entry))
        self.assertEqual(("product-breakdown.svg", "0.2.0"), (entry[0].get("kopie"), entry[0].get("versie")))

    def test_given_export_when_git_checked_then_added_in_time_and_after_source(self):
        """TE-35: pdf en pptx staan in git; de commit die elk toevoegde heeft een auteursdatum uiterlijk 15 december 2026 23:59 (Europe/Amsterdam); de laatste commit op het deck is een voorouder van of gelijk aan de laatste commit op elk exportbestand."""
        # given
        deadline = int(DEADLINE.timestamp())
        source = last_commit(DECK_REL)
        # when
        tracked = {rel: git_tracked(rel) for rel in (EXPORT_PDF_REL, EXPORT_PPTX_REL)}
        added = {rel: adding_commit_time(rel) for rel in tracked}
        latest = {rel: last_commit(rel) for rel in tracked}
        # then
        self.assertEqual({rel: True for rel in tracked}, tracked, "export staat niet in git")
        self.assertTrue(source, "het deck staat niet in een commit")
        for rel in tracked:
            self.assertIsNotNone(added[rel], f"{rel}: geen commit die het bestand toevoegde")
            self.assertLessEqual(added[rel], deadline, f"{rel} is na de leverdatum toegevoegd")
            self.assertTrue(latest[rel] and is_ancestor(source, latest[rel]),
                            f"{rel} is ouder dan de laatste wijziging van het deck")

    def test_given_plate_entry_with_other_hash_when_checked_then_problem_reported(self):
        """TE-15: een kopie die afwijkt van de hash in het manifest levert een melding op."""
        # given
        entry = {"naam": "product-breakdown", "bron": "Npuls-OKx/Public", "pad": "x.svg",
                 "kopie": "product-breakdown.svg", "hash": "0000000000000000"}
        # when
        problems = plate_problems(entry)
        # then
        self.assertEqual(1, len(problems))
        self.assertIn("kopie wijkt af", problems[0])

    def test_given_pdf_when_pages_counted_then_eight(self):
        """TE-36: de gecommitte pdf telt acht pagina's, ook als de pagina's in een gecomprimeerde objectstroom staan."""
        # given
        path = WORTEL / EXPORT_PDF_REL
        self.assertTrue(path.is_file(), f"pdf ontbreekt: {EXPORT_PDF_REL}")
        # when
        pages = pdf_page_count(path.read_bytes())
        # then
        self.assertEqual(8, pages)

    def test_given_compressed_sample_pdf_when_pages_counted_then_pages_inside_stream_found(self):
        """TE-36: de telling vindt pagina's in een gecomprimeerde stroom en telt /Type /Pages niet mee."""
        # given
        hidden = zlib.compress(b"<< /Type /Page >> << /Type /Page >> << /Type /Pages /Count 3 >>")
        data = b"%PDF-1.7\n1 0 obj << /Type /Page >> endobj\n2 0 obj << /Length 9 >>\nstream\n" + hidden + b"\nendstream\n"
        # when
        pages = pdf_page_count(data)
        # then
        self.assertEqual(3, pages)

    def test_given_pptx_when_slides_read_then_eight_slides_with_editable_headings(self):
        """TE-37: de gecommitte pptx heeft acht slides en slide n bevat de kop van slide n uit het deck als tekst in <a:t>, na NFKC-normalisatie."""
        # given
        slides = self.labelled_slides()
        path = WORTEL / EXPORT_PPTX_REL
        self.assertTrue(path.is_file(), f"pptx ontbreekt: {EXPORT_PPTX_REL}")
        # when
        texts = pptx_slide_texts(path)
        missing = [s.number for s in slides
                   if not any(fold(s.heading()) in t for t in texts.get(s.number, ("", "")))]
        # then
        self.assertEqual(list(range(1, 9)), sorted(texts))
        self.assertEqual([], missing, "slides waarvan de kop niet als tekst in de pptx staat")

    def test_given_heading_split_over_runs_when_pptx_read_then_heading_found(self):
        """TE-37: een kop die over meer runs en alinea's verdeeld is, wordt als samengevoegde tekst gevonden."""
        # given
        import io
        buffer = io.BytesIO()
        xml = ('<p:sld><a:p><a:r><a:t>Vier </a:t></a:r><a:r><a:t>la</a:t></a:r><a:r><a:t>gen</a:t></a:r></a:p>'
               "<a:p><a:r><a:t>van OKx &amp; MORA</a:t></a:r></a:p></p:sld>")
        with zipfile.ZipFile(buffer, "w") as archive:
            archive.writestr("ppt/slides/slide1.xml", xml)
        # when
        texts = pptx_slide_texts(io.BytesIO(buffer.getvalue()))
        # then
        self.assertIn("Vier lagen van OKx & MORA", texts[1][0])


if __name__ == "__main__":
    unittest.main()
