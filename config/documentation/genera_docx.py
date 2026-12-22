# -*- coding: utf-8 -*-
"""Generatore dei documenti Word (DOCX) di AEGIS scritti da zero con python-docx.

Produce output/docx/RAD.docx e output/docx/SDD.docx consumando i blocchi di
contenuto definiti in contenuto_rad.py e contenuto_sdd.py.

L'aspetto è definito dal tema TEMA_PARTHENOPE (font Palatino Linotype,
blu e ciano dell'Università Parthenope), usato sia per il RAD sia per il
SDD. Resta disponibile TEMA_ESEMPIO, modellato sul PDF di riferimento.

Principi di robustezza alla modifica in Word:
- solo stili Word veri (Normal, Heading 1-3, Caption, Title), configurati una
  volta qui e riusati su ogni paragrafo;
- nessuna casella di testo, nessun posizionamento assoluto, nessuna tabella di
  layout (anche la copertina usa solo paragrafi con tabulazioni);
- tabelle normali solo per i dati, con righe flussanti, riga di testata
  ripetuta (tblHeader) e bordi solo orizzontali;
- ogni sezione e sottosezione inizia su una pagina nuova (Heading 1 e
  Heading 2 con salto pagina, senza lasciare pagine quasi vuote);
- campo TOC e campo PAGE nativi di Word.
"""

import os
import struct

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

# ------------------------------------------------------------------ costanti
BLU = RGBColor.from_string("1D3053")
CIANO = "00A9CE"
TESTATA = "DBEEF5"
FONDO = "F1F7FA"
GRIGIO_SCURO = RGBColor.from_string("404040")
FONT = "Palatino Linotype"

# Colori del tema "esempio": arancio per titoli e bordi pieni, oro più
# chiaro per le righe tratteggiate. Valori campionati dal PDF di esempio.
ARANCIO = RGBColor.from_string("A36800")
ORO = "DBA70C"
NERO = RGBColor.from_string("000000")

# I temi separano l'aspetto dei documenti. RAD e SDD usano il tema
# Parthenope (blu e ciano, Palatino Linotype, copertina con logo e righe
# ciano, tabelle con bordi orizzontali). TEMA_ESEMPIO è un tema
# alternativo modellato sul PDF di riferimento.
TEMA_PARTHENOPE = {
    "font_testo": "Palatino Linotype",
    "font_titoli": "Palatino Linotype",
    "colore_titoli": BLU,
    "dimensioni_titoli": (20, 14, 12),
    "titoli_centrati": False,
    "titoli_maiuscoli": False,
    "bordo_h1": None,
    "bordo_h2": None,
    "bordo_h3": None,
    "salto_h1": True,
    "salto_h2": True,
    "stile_tabella": "orizzontale",
    "colore_bordi_tabella": CIANO,
    "colore_testata": TESTATA,
    "colore_righe_alternate": FONDO,
    "didascalia_sotto": False,
    "colore_didascalia": GRIGIO_SCURO,
    "copertina": "parthenope",
    "footer": "pagina_centro",
    "toc_livelli": "1-2",
}

TEMA_ESEMPIO = {
    "font_testo": "Aptos",
    "font_titoli": "Aptos Display",
    "colore_titoli": ARANCIO,
    "dimensioni_titoli": (14, 12, 11),
    "titoli_centrati": True,
    "titoli_maiuscoli": True,
    # Bordo inferiore dei titoli: (stile, spessore in ottavi di punto).
    # H3 usa una banda tratteggiata sopra e sotto il titolo.
    "bordo_h1": ("bottom", "single", 12, "A36800"),
    "bordo_h2": ("bottom", "single", 6, "A36800"),
    "bordo_h3": ("banda", "dashed", 6, ORO),
    "salto_h1": False,
    "salto_h2": False,
    "stile_tabella": "griglia",
    "colore_bordi_tabella": "000000",
    "colore_testata": None,
    "colore_righe_alternate": None,
    "didascalia_sotto": True,
    "colore_didascalia": NERO,
    "copertina": "esempio",
    "footer": "logo_pagina",
    "toc_livelli": "1-3",
}

BASE = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
OUT_DIR = os.path.join(BASE, "output", "docx")

LARGHEZZA_UTILE_CM = 16.6   # A4 con margini di 22 mm
LOGO_LARGHEZZA_MAX_CM = LARGHEZZA_UTILE_CM * 0.73
LOGO_ALTEZZA_MAX_CM = 3.2
FIGURA_LARGHEZZA_MAX_CM = 15.5
FIGURA_ALTEZZA_MAX_CM = 16.5


# ------------------------------------------------------------------ utility
def dimensioni_png(path):
    """Legge larghezza e altezza in pixel dall'intestazione di un PNG."""
    with open(path, "rb") as f:
        intestazione = f.read(24)
    larghezza, altezza = struct.unpack(">II", intestazione[16:24])
    return larghezza, altezza


def dimensiona_immagine(path, larghezza_max_cm, altezza_max_cm):
    """Larghezza in cm che fa entrare l'immagine nel rettangolo dato."""
    larghezza_px, altezza_px = dimensioni_png(path)
    rapporto = larghezza_px / altezza_px
    larghezza = larghezza_max_cm
    if larghezza / rapporto > altezza_max_cm:
        larghezza = altezza_max_cm * rapporto
    return larghezza


def imposta_carattere(stile, dimensione=None, grassetto=None, colore=None,
                      fonte=None):
    """Font su uno stile, una volta sola. Il font predefinito è quello
    del tema Parthenope, i temi possono indicarne uno diverso."""
    nome = fonte or FONT
    stile.font.name = nome
    rpr = stile.element.get_or_add_rPr()
    rfonts = rpr.get_or_add_rFonts()
    rfonts.set(qn("w:ascii"), nome)
    rfonts.set(qn("w:hAnsi"), nome)
    if dimensione is not None:
        stile.font.size = Pt(dimensione)
    if grassetto is not None:
        stile.font.bold = grassetto
    if colore is not None:
        stile.font.color.rgb = colore


def oxml(tag, **attributi):
    elemento = OxmlElement(tag)
    for nome, valore in attributi.items():
        elemento.set(qn("w:" + nome), valore)
    return elemento


def bordo_inferiore_ciano(paragrafo, spessore_ottavi):
    """Riga orizzontale ciano come bordo inferiore di un paragrafo vuoto."""
    ppr = paragrafo._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bordo = oxml("w:bottom", val="single", sz=str(spessore_ottavi),
                 space="1", color=CIANO)
    pbdr.append(bordo)
    ppr.append(pbdr)


def bordo_paragrafo(elemento, lati, stile, spessore_ottavi, colore):
    """Applica bordi a un paragrafo o a uno stile. `lati` è una sequenza
    di lati w:top, w:bottom e simili; il valore "banda" applica sopra e
    sotto."""
    if lati == "banda":
        lati = ("top", "bottom")
    sorgente = elemento if hasattr(elemento, "get_or_add_pPr") else elemento._p
    ppr = sorgente.get_or_add_pPr()
    pbdr = ppr.find(qn("w:pBdr"))
    if pbdr is None:
        pbdr = OxmlElement("w:pBdr")
        ppr.append(pbdr)
    for lato in lati:
        pbdr.append(oxml("w:" + lato, val=stile, sz=str(spessore_ottavi),
                         space="4", color=colore))


def bordo_pagina(sezione, colore, spessore_ottavi=12):
    """Cornice attorno all'intera pagina, come sulla copertina di esempio.

    Il bordo è distanziato dal testo (offsetFrom page) per non toccare i
    margini di stampa. L'elemento va subito dopo w:pgMar nell'ordine
    previsto dallo schema di sectPr.
    """
    sectpr = sezione._sectPr
    pg_borders = OxmlElement("w:pgBorders")
    pg_borders.set(qn("w:offsetFrom"), "page")
    for lato in ("top", "left", "bottom", "right"):
        pg_borders.append(oxml("w:" + lato, val="single",
                               sz=str(spessore_ottavi), space="24",
                               color=colore))
    margine = sectpr.find(qn("w:pgMar"))
    if margine is not None:
        margine.addnext(pg_borders)
    else:
        sectpr.append(pg_borders)


def testo_titolo(testo, tema):
    """Trasforma il testo di un titolo secondo il tema (maiuscolo)."""
    if tema["titoli_maiuscoli"]:
        return testo.upper()
    return testo


def sfondo_cella(cella, colore):
    tcpr = cella._tc.get_or_add_tcPr()
    tcpr.append(oxml("w:shd", val="clear", color="auto", fill=colore))


def tabella_senza_bordi(tabella):
    tblpr = tabella._tbl.tblPr
    bordi = OxmlElement("w:tblBorders")
    for lato in ("top", "left", "bottom", "right", "insideH", "insideV"):
        bordi.append(oxml("w:" + lato, val="none", sz="0", space="0",
                          color="auto"))
    tblpr.append(bordi)


def larghezze_colonne(tabella, larghezze_cm):
    """Larghezze fisse per colonna, in modo che Word le rispetti."""
    tabella.autofit = False
    tblpr = tabella._tbl.tblPr
    tblpr.append(oxml("w:tblLayout", type="fixed"))
    totale_dxa = int(sum(larghezze_cm) * 567)
    tblpr.append(oxml("w:tblW", w=str(totale_dxa), type="dxa"))
    griglia = tabella._tbl.tblGrid
    for colonna, larghezza in zip(griglia.findall(qn("w:gridCol")),
                                  larghezze_cm):
        colonna.set(qn("w:w"), str(int(larghezza * 567)))
    for riga in tabella.rows:
        for cella, larghezza in zip(riga.cells, larghezze_cm):
            cella.width = Cm(larghezza)


def margini_celle(tabella, alto=60, basso=60, sinistra=110, destra=110):
    tblpr = tabella._tbl.tblPr
    celle = OxmlElement("w:tblCellMar")
    for nome, valore in (("top", alto), ("left", sinistra),
                         ("bottom", basso), ("right", destra)):
        celle.append(oxml("w:" + nome, w=str(valore), type="dxa"))
    tblpr.append(celle)


def aggiungi_run(paragrafo, testo, grassetto=False, colore=None,
                 dimensione=None):
    """Aggiunge run gestendo il marcatore **grassetto** nel testo."""
    pezzi = testo.split("**")
    for indice, pezzo in enumerate(pezzi):
        if not pezzo:
            continue
        run = paragrafo.add_run(pezzo)
        run.bold = grassetto or (indice % 2 == 1)
        if colore is not None:
            run.font.color.rgb = colore
        if dimensione is not None:
            run.font.size = Pt(dimensione)


def aggiungi_campo(paragrafo, istruzione, segnaposto=""):
    """Inserisce un campo di Word (TOC, PAGE) in un paragrafo."""
    inizio = oxml("w:fldChar", fldCharType="begin", dirty="true")
    istruzione_run = OxmlElement("w:instrText")
    istruzione_run.set(qn("xml:space"), "preserve")
    istruzione_run.text = istruzione
    separatore = oxml("w:fldChar", fldCharType="separate")
    paragrafo._p.append(inizio)
    paragrafo._p.append(istruzione_run)
    paragrafo._p.append(separatore)
    if segnaposto:
        paragrafo.add_run(segnaposto)
    paragrafo._p.append(oxml("w:fldChar", fldCharType="end"))


def attiva_aggiornamento_campi(documento):
    """Chiede a Word di proporre l'aggiornamento dei campi all'apertura."""
    impostazioni = documento.settings.element
    if impostazioni.find(qn("w:updateFields")) is None:
        impostazioni.append(oxml("w:updateFields", val="true"))


# ------------------------------------------------------------------- stili
def configura_stili(documento, tema):
    normali = documento.styles

    normale = normali["Normal"]
    imposta_carattere(normale, dimensione=11, fonte=tema["font_testo"])
    normale.paragraph_format.space_after = Pt(6)
    normale.paragraph_format.space_before = Pt(0)
    normale.paragraph_format.line_spacing = 1.15

    h1, h2, h3 = tema["dimensioni_titoli"]
    allineamento = None
    if tema["titoli_centrati"]:
        allineamento = WD_ALIGN_PARAGRAPH.CENTER

    primo = normali["Heading 1"]
    imposta_carattere(primo, dimensione=h1, grassetto=True,
                      colore=tema["colore_titoli"],
                      fonte=tema["font_titoli"])
    primo.paragraph_format.space_before = Pt(18)
    primo.paragraph_format.space_after = Pt(12)
    primo.paragraph_format.keep_with_next = True
    primo.paragraph_format.keep_together = True
    primo.paragraph_format.page_break_before = tema["salto_h1"]
    if allineamento is not None:
        primo.paragraph_format.alignment = allineamento
    if tema["bordo_h1"]:
        _, stile_bordo, spessore, colore = tema["bordo_h1"]
        bordo_paragrafo(primo.element, ("bottom",), stile_bordo, spessore,
                        colore)

    secondo = normali["Heading 2"]
    imposta_carattere(secondo, dimensione=h2, grassetto=True,
                      colore=tema["colore_titoli"],
                      fonte=tema["font_titoli"])
    secondo.paragraph_format.space_before = Pt(14)
    secondo.paragraph_format.space_after = Pt(12)
    secondo.paragraph_format.keep_with_next = True
    secondo.paragraph_format.keep_together = True
    secondo.paragraph_format.page_break_before = tema["salto_h2"]
    if allineamento is not None:
        secondo.paragraph_format.alignment = allineamento
    if tema["bordo_h2"]:
        _, stile_bordo, spessore, colore = tema["bordo_h2"]
        bordo_paragrafo(secondo.element, ("bottom",), stile_bordo, spessore,
                        colore)

    terzo = normali["Heading 3"]
    imposta_carattere(terzo, dimensione=h3, grassetto=True,
                      colore=tema["colore_titoli"],
                      fonte=tema["font_titoli"])
    terzo.paragraph_format.space_before = Pt(10)
    terzo.paragraph_format.space_after = Pt(12)
    terzo.paragraph_format.keep_with_next = True
    terzo.paragraph_format.keep_together = True
    if allineamento is not None:
        terzo.paragraph_format.alignment = allineamento
    if tema["bordo_h3"]:
        _, stile_bordo, spessore, colore = tema["bordo_h3"]
        bordo_paragrafo(terzo.element, "banda", stile_bordo, spessore, colore)

    didascalia = normali["Caption"]
    imposta_carattere(didascalia, dimensione=9, grassetto=False,
                      colore=tema["colore_didascalia"],
                      fonte=tema["font_testo"])
    didascalia.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    didascalia.paragraph_format.space_before = Pt(4)
    didascalia.paragraph_format.space_after = Pt(10)

    titolo = normali["Title"]
    imposta_carattere(titolo, dimensione=44, grassetto=True,
                      colore=tema["colore_titoli"],
                      fonte=tema["font_titoli"])
    titolo.paragraph_format.space_after = Pt(4)
    bordo_predefinito = titolo.element.find(qn("w:pPr"))
    if bordo_predefinito is not None:
        bordo = bordo_predefinito.find(qn("w:pBdr"))
        if bordo is not None:
            bordo_predefinito.remove(bordo)

    elenco = normali["List Bullet"]
    imposta_carattere(elenco, dimensione=11, fonte=tema["font_testo"])
    elenco.paragraph_format.space_after = Pt(3)


def copertina(documento, sottotitolo, tema):
    """Copertina secondo il tema: Parthenope storica o stile esempio."""
    if tema["copertina"] == "esempio":
        copertina_esempio(documento, sottotitolo)
    else:
        copertina_parthenope(documento, sottotitolo)


def riga_tratteggiata(paragrafo, colore=ORO, spessore_ottavi=6):
    """Riga orizzontale tratteggiata come bordo inferiore di paragrafo."""
    ppr = paragrafo._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bordo = oxml("w:bottom", val="dashed", sz=str(spessore_ottavi),
                 space="1", color=colore)
    pbdr.append(bordo)
    ppr.append(pbdr)


def copertina_esempio(documento, sottotitolo):
    """Copertina nello stile del PDF di esempio.

    Cornice attorno alla pagina, logo centrato in alto, blocco titolo
    centrato, nome del progetto in arancio tra due righe tratteggiate,
    colonne docenti/candidati e anno accademico sopra una linea sottile.
    """
    sezione = documento.sections[0]
    bordo_pagina(sezione, "A36800", 12)

    logo = os.path.join(BASE, "docs", "latex", "figure",
                        "parthenope-blu.png")
    larghezza_logo = dimensiona_immagine(logo, 4.0, 4.0)
    paragrafo_logo = documento.add_paragraph()
    paragrafo_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragrafo_logo.paragraph_format.space_before = Pt(36)
    paragrafo_logo.paragraph_format.space_after = Pt(48)
    paragrafo_logo.add_run().add_picture(logo, width=Cm(larghezza_logo))

    sigla = documento.add_paragraph()
    sigla.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sigla.paragraph_format.space_after = Pt(12)
    aggiungi_run(sigla, "SDD", grassetto=True, dimensione=14)

    titolo_par = documento.add_paragraph()
    titolo_par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    titolo_par.paragraph_format.space_after = Pt(10)
    aggiungi_run(titolo_par, sottotitolo, dimensione=18)

    corso = documento.add_paragraph()
    corso.alignment = WD_ALIGN_PARAGRAPH.CENTER
    corso.paragraph_format.space_after = Pt(36)
    aggiungi_run(corso, "Ingegneria del Software e Interazione Uomo-Macchina",
                 grassetto=True, dimensione=12)

    riga_alta = documento.add_paragraph()
    riga_alta.paragraph_format.space_after = Pt(6)
    riga_tratteggiata(riga_alta)

    progetto = documento.add_paragraph(style="Title")
    progetto.alignment = WD_ALIGN_PARAGRAPH.CENTER
    progetto.paragraph_format.space_before = Pt(6)
    progetto.paragraph_format.space_after = Pt(6)
    aggiungi_run(progetto, "AEGIS", grassetto=True, colore=ARANCIO,
                 dimensione=36)

    riga_bassa = documento.add_paragraph()
    riga_bassa.paragraph_format.space_after = Pt(0)
    riga_tratteggiata(riga_bassa)

    spazio = documento.add_paragraph()
    spazio.paragraph_format.space_after = Pt(110)

    larghezza = LARGHEZZA_UTILE_CM
    colonna_docenti = documento.add_paragraph()
    colonna_docenti.paragraph_format.space_after = Pt(10)
    colonna_docenti.paragraph_format.tab_stops.add_tab_stop(
        Cm(larghezza), WD_TAB_ALIGNMENT.RIGHT)
    aggiungi_run(colonna_docenti, "Docenti:")
    aggiungi_run(colonna_docenti, "\tCandidati:", grassetto=True)

    docente = documento.add_paragraph()
    docente.paragraph_format.space_after = Pt(2)
    docente.paragraph_format.tab_stops.add_tab_stop(
        Cm(larghezza), WD_TAB_ALIGNMENT.RIGHT)
    aggiungi_run(docente, "Prof.ssa: Mariacarla Staffa")
    aggiungi_run(docente, "\tAlessio Attilio — Matricola 0124003283")

    for nome, matricola in (
            ("Michela Rita Brancaccio", "0124003449"),
            ("Andrea Plini", "0124003364")):
        candidato = documento.add_paragraph()
        candidato.paragraph_format.space_after = Pt(2)
        candidato.paragraph_format.tab_stops.add_tab_stop(
            Cm(larghezza), WD_TAB_ALIGNMENT.RIGHT)
        aggiungi_run(candidato, "\t%s — Matricola %s" % (nome, matricola))

    spazio_basso = documento.add_paragraph()
    spazio_basso.paragraph_format.space_after = Pt(90)

    linea = documento.add_paragraph()
    linea.paragraph_format.space_after = Pt(8)
    bordo_paragrafo(linea, ("bottom",), "single", 8, "000000")

    anno = documento.add_paragraph()
    anno.alignment = WD_ALIGN_PARAGRAPH.CENTER
    aggiungi_run(anno, "Anno accademico 2026/2027", dimensione=10)


def paragrafo_elenco_candidati(documento, prima, matricola=None, docente=None):
    """Riga del blocco copertina con tabulazioni, senza tabelle di layout.

    Tabulazioni: destra a 9.2 cm per la matricola, sinistra a 10.4 cm per
    la colonna del docente.
    """
    paragrafo = documento.add_paragraph()
    paragrafo.paragraph_format.space_after = Pt(2)
    paragrafo.paragraph_format.tab_stops.add_tab_stop(
        Cm(9.2), WD_TAB_ALIGNMENT.RIGHT)
    paragrafo.paragraph_format.tab_stops.add_tab_stop(Cm(10.4))
    aggiungi_run(paragrafo, prima, dimensione=9)
    if matricola:
        aggiungi_run(paragrafo, "\tMatricola " + matricola, dimensione=9)
    if docente:
        aggiungi_run(paragrafo, "\t" + docente, dimensione=9)
    return paragrafo


def copertina_parthenope(documento, sottotitolo):
    sezione = documento.sections[0]

    # Logo in alto a sinistra, proporzioni mantenute.
    logo = os.path.join(BASE, "docs", "latex", "figure", "parthenope-blu.png")
    larghezza_logo = dimensiona_immagine(logo, LOGO_LARGHEZZA_MAX_CM,
                                         LOGO_ALTEZZA_MAX_CM)
    paragrafo_logo = documento.add_paragraph()
    paragrafo_logo.paragraph_format.space_after = Pt(24)
    paragrafo_logo.add_run().add_picture(logo, width=Cm(larghezza_logo))

    # Riga orizzontale ciano spessa.
    riga = documento.add_paragraph()
    riga.paragraph_format.space_after = Pt(0)
    bordo_inferiore_ciano(riga, 10)

    # Blocco centrale.
    spazio = documento.add_paragraph()
    spazio.paragraph_format.space_after = Pt(150)

    aegis = documento.add_paragraph(style="Title")
    aegis.paragraph_format.page_break_before = False
    aggiungi_run(aegis, "AEGIS", grassetto=True, colore=BLU)

    sottotitolo_par = documento.add_paragraph()
    sottotitolo_par.paragraph_format.space_before = Pt(6)
    sottotitolo_par.paragraph_format.space_after = Pt(24)
    aggiungi_run(sottotitolo_par, sottotitolo, grassetto=True, colore=BLU,
                 dimensione=24)

    corso = documento.add_paragraph()
    corso.paragraph_format.space_after = Pt(0)
    aggiungi_run(corso, "Ingegneria del Software e Interazione Uomo-Macchina",
                 dimensione=14)

    spazio_basso = documento.add_paragraph()
    spazio_basso.paragraph_format.space_after = Pt(150)

    # Riga orizzontale ciano sottile.
    riga_sottile = documento.add_paragraph()
    riga_sottile.paragraph_format.space_after = Pt(10)
    bordo_inferiore_ciano(riga_sottile, 5)

    # Blocco candidati e docente: solo paragrafi con tabulazioni, nessuna
    # tabella di layout.
    testata = paragrafo_elenco_candidati(documento, "CANDIDATI",
                                         docente="DOCENTE")
    # La testata ha grassetto e blu su entrambe le colonne.
    for run in testata.runs:
        run.font.bold = True
        run.font.color.rgb = BLU
    paragrafo_elenco_candidati(documento, "Alessio Attilio", "0124003283",
                               "Prof.ssa Mariacarla Staffa")
    paragrafo_elenco_candidati(documento, "Michela Rita Brancaccio",
                               "0124003449")
    paragrafo_elenco_candidati(documento, "Andrea Plini", "0124003364")

    anno = documento.add_paragraph()
    anno.paragraph_format.space_before = Pt(12)
    aggiungi_run(anno, "Anno accademico 2026/2027", dimensione=9)


# --------------------------------------------------------------- sommario
def sommario(documento, tema):
    if tema["copertina"] == "esempio":
        # Nel tema esempio il titolo del sommario è una voce semplice in
        # grassetto, non un titolo di capitolo con bordo e colore.
        titolo = documento.add_paragraph()
        titolo.paragraph_format.space_after = Pt(18)
        aggiungi_run(titolo, "SOMMARIO", grassetto=True, dimensione=14)
    else:
        titolo = documento.add_paragraph(style="Heading 1")
        titolo.paragraph_format.page_break_before = False
        aggiungi_run(titolo, "Sommario")

    campo = documento.add_paragraph()
    campo.paragraph_format.space_after = Pt(6)
    aggiungi_campo(campo, ' TOC \\o "%s" \\h \\z \\u ' % tema["toc_livelli"],
                   "Indice non ancora generato: selezionare questo testo "
                   "e premere F9 per aggiornare il sommario.")


# ---------------------------------------------------------------- tabelle
def tabella_contenuto(documento, intestazioni, righe, larghezze_cm, tema):
    """Tabella normale flussante nello stile del tema.

    "orizzontale": bordi ciano solo orizzontali, testata colorata e righe
    alternate (tema Parthenope). "griglia": bordi sottili su tutti i lati,
    senza sfondi, come le tabelle del PDF di esempio.
    """
    tabella = documento.add_table(rows=1 + len(righe), cols=len(intestazioni))
    tabella_senza_bordi(tabella)
    larghezze_colonne(tabella, larghezze_cm)
    margini_celle(tabella)

    tblpr = tabella._tbl.tblPr
    bordi = OxmlElement("w:tblBorders")
    if tema["stile_tabella"] == "griglia":
        lati_con_bordo = ("top", "left", "bottom", "right",
                          "insideH", "insideV")
    else:
        lati_con_bordo = ("top", "bottom", "insideH")
    for lato in ("top", "left", "bottom", "right", "insideH", "insideV"):
        if lato in lati_con_bordo:
            bordi.append(oxml("w:" + lato, val="single", sz="4", space="0",
                              color=tema["colore_bordi_tabella"]))
        else:
            bordi.append(oxml("w:" + lato, val="none", sz="0", space="0",
                              color="auto"))
    tblpr.append(bordi)

    # Riga di testata ripetuta su ogni pagina.
    trpr = tabella.rows[0]._tr.get_or_add_trPr()
    trpr.append(oxml("w:tblHeader", val="true"))
    for cella, testo in zip(tabella.rows[0].cells, intestazioni):
        if tema["colore_testata"]:
            sfondo_cella(cella, tema["colore_testata"])
        paragrafo = cella.paragraphs[0]
        paragrafo.paragraph_format.space_after = Pt(0)
        aggiungi_run(paragrafo, testo, grassetto=True,
                     colore=tema["colore_titoli"]
                     if tema["colore_testata"] else None)

    for indice, riga in enumerate(righe):
        colore = None
        if tema["colore_righe_alternate"] and indice % 2 == 0:
            colore = tema["colore_righe_alternate"]
        for cella, testo in zip(tabella.rows[indice + 1].cells, riga):
            if colore:
                sfondo_cella(cella, colore)
            paragrafo = cella.paragraphs[0]
            paragrafo.paragraph_format.space_after = Pt(0)
            aggiungi_run(paragrafo, testo)
    return tabella


# ------------------------------------------------------------- rendering
def aggiungi_elenco_formattato(paragrafo, voce):
    """Aggiunge la voce di elenco interpretando le parti in **grassetto**."""
    parti = voce.split("**")
    for indice, parte in enumerate(parti):
        if not parte:
            continue
        aggiungi_run(paragrafo, parte, grassetto=(indice % 2 == 1))


def rendi_blocchi(documento, blocchi, tema, sezioni_senza_salto_h2=()):
    precedente = None
    sezione_corrente = ""
    for blocco in blocchi:
        tipo = blocco[0]
        if tipo == "h1":
            sezione_corrente = blocco[1]
            documento.add_paragraph(testo_titolo(blocco[1], tema),
                                    style="Heading 1")
        elif tipo == "h2":
            paragrafo = documento.add_paragraph(
                testo_titolo(blocco[1], tema), style="Heading 2")
            salto_disattivato = (precedente == "h1" or any(
                sezione_corrente.startswith(prefisso)
                for prefisso in sezioni_senza_salto_h2))
            if salto_disattivato:
                # Il titolo di sezione resta con la sua prima sottosezione;
                # le sottosezioni indicate condividono la pagina.
                paragrafo.paragraph_format.page_break_before = False
        elif tipo == "h3":
            documento.add_paragraph(testo_titolo(blocco[1], tema),
                                    style="Heading 3")
        elif tipo == "p":
            paragrafo = documento.add_paragraph(style="Normal")
            aggiungi_run(paragrafo, blocco[1])
        elif tipo == "lead":
            paragrafo = documento.add_paragraph(style="Normal")
            aggiungi_run(paragrafo, blocco[1] + ": ", grassetto=True)
            aggiungi_run(paragrafo, blocco[2])
        elif tipo == "elenco":
            for voce in blocco[1]:
                paragrafo = documento.add_paragraph(style="List Bullet")
                aggiungi_elenco_formattato(paragrafo, voce)
            documento.paragraphs[-1].paragraph_format.space_after = Pt(6)
        elif tipo == "table":
            _, didascalia, intestazioni, righe, larghezze = blocco
            if tema["didascalia_sotto"]:
                tabella_contenuto(documento, intestazioni, righe,
                                  larghezze, tema)
                documento.add_paragraph(didascalia, style="Caption")
            else:
                cap = documento.add_paragraph(didascalia, style="Caption")
                cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap.paragraph_format.keep_with_next = True
                tabella_contenuto(documento, intestazioni, righe,
                                  larghezze, tema)
            documento.add_paragraph(style="Normal")
        elif tipo == "figure":
            _, percorso, didascalia = blocco
            completo = os.path.join(BASE, percorso)
            larghezza = dimensiona_immagine(
                completo, FIGURA_LARGHEZZA_MAX_CM, FIGURA_ALTEZZA_MAX_CM)
            paragrafo = documento.add_paragraph(style="Normal")
            paragrafo.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragrafo.paragraph_format.keep_with_next = True
            paragrafo.paragraph_format.space_before = Pt(10)
            paragrafo.add_run().add_picture(completo, width=Cm(larghezza))
            documento.add_paragraph(didascalia, style="Caption")
        else:
            raise ValueError("Blocco sconosciuto: %r" % (tipo,))
        precedente = tipo


# --------------------------------------------------------------- documento
def footer_logo_pagina(footer):
    """Piè di pagina con logo centrato e numero di pagina a destra."""
    paragrafo = footer.paragraphs[0]
    paragrafo.text = ""
    paragrafo.paragraph_format.tab_stops.add_tab_stop(
        Cm(LARGHEZZA_UTILE_CM / 2), WD_TAB_ALIGNMENT.CENTER)
    paragrafo.paragraph_format.tab_stops.add_tab_stop(
        Cm(LARGHEZZA_UTILE_CM), WD_TAB_ALIGNMENT.RIGHT)
    logo = os.path.join(BASE, "docs", "latex", "figure",
                        "parthenope-blu.png")
    paragrafo.add_run("\t")
    paragrafo.add_run().add_picture(logo, height=Cm(0.9))
    paragrafo.add_run("\t")
    aggiungi_campo(paragrafo, " PAGE ")


def genera(percorso_contenuto, nome_file, sottotitolo, titolo_meta, tema):
    modulo = __import__(percorso_contenuto)
    documento = Document()
    configura_stili(documento, tema)
    copertina(documento, sottotitolo, tema)

    sezione_contenuto = documento.add_section(WD_SECTION.NEW_PAGE)
    sezione_contenuto.footer.is_linked_to_previous = False
    if tema["footer"] == "logo_pagina":
        footer_logo_pagina(sezione_contenuto.footer)
    else:
        piede = sezione_contenuto.footer.paragraphs[0]
        piede.alignment = WD_ALIGN_PARAGRAPH.CENTER
        aggiungi_campo(piede, " PAGE ")

    sommario(documento, tema)
    rendi_blocchi(documento, modulo.BLOCCHI, tema,
                  getattr(modulo, "SEZIONI_SENZA_SALTO_H2", ()))
    attiva_aggiornamento_campi(documento)

    proprieta = documento.core_properties
    proprieta.title = titolo_meta
    proprieta.author = ("Alessio Attilio, Michela Rita Brancaccio, "
                        "Andrea Plini")
    proprieta.language = "it-IT"

    os.makedirs(OUT_DIR, exist_ok=True)
    destinazione = os.path.join(OUT_DIR, nome_file)
    documento.save(destinazione)
    print("Scritto", destinazione)


def main():
    genera("contenuto_rad", "RAD.docx",
           "Documento di Analisi dei Requisiti",
           "AEGIS: Documento di Analisi dei Requisiti (RAD)",
           TEMA_PARTHENOPE)
    genera("contenuto_sdd", "SDD.docx",
           "Documento di Progettazione del Sistema",
           "AEGIS: Documento di Progettazione del Sistema (SDD)",
           TEMA_PARTHENOPE)


if __name__ == "__main__":
    main()
